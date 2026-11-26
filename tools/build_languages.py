"""Build fr/ and en/ versions of all pages from the German originals.
Usage: python -I build_languages.py <site_dir>"""
import re, sys, pathlib, importlib.util
from html.parser import HTMLParser
from collections import Counter

HERE = pathlib.Path(__file__).parent
def load(name):
    s = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
tr, policy = load("translations"), load("policy2")

site = pathlib.Path(sys.argv[1])
PAGES = ["index.html", "mitglied-werden.html", "impressum.html", "datenschutz.html", "veranstaltungen.html",
         "veranstaltung-evangelisation-fulda-2027.html", "anmeldung-evangelisation-fulda-2027.html",
         "veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html"]
ATTR = r'(\b(?:alt|aria-label|title|placeholder|data-title|content|data-region)=")'
LANGS = ["fr", "en"]
NAMES = {"fr": "Français", "en": "English"}

def flex(s):
    return r"\s+".join(re.escape(w) for w in s.split())

class Texts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False); self.out = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ("script", "style"): self.skip -= 1
    def handle_data(self, data):
        t = " ".join(data.split())
        if t and not self.skip: self.out.append(t)

frag_used, t_used = Counter(), Counter()
for page in PAGES:
    src = (site / page).read_text(encoding="utf-8")
    for idx, lang in enumerate(LANGS):
        h = src
        if page == "datenschutz.html":
            a, b = h.index("<!--POLICY-START-->"), h.index("<!--POLICY-END-->")
            h = h[:a] + "<!--POLICY-START-->\n" + policy.render(lang) + "\n" + h[b:]
        for frag in tr.FRAGMENTS:
            if frag[0] in h:
                frag_used[frag[0]] += 1
                h = h.replace(frag[0], frag[idx + 1])
        for de in sorted(tr.T, key=len, reverse=True):
            target = tr.T[de][idx]
            h, n1 = re.compile(r"(>\s*)" + flex(de) + r"(\s*<)").subn(lambda m: m.group(1) + target + m.group(2), h)
            h, n2 = re.compile(ATTR + re.escape(de) + '(")').subn(lambda m: m.group(1) + target + m.group(2), h)
            t_used[de] += n1 + n2

        h = h.replace('<html lang="de">', f'<html lang="{lang}">', 1)
        h = h.replace('href="styles.css"', 'href="../styles.css"').replace('src="script.js"', 'src="../script.js"')
        h = re.sub(r'(\b(?:src|poster|srcset|href)=")media/', r'\1../media/', h)
        h = (h.replace(f'href="{page}" hreflang="de"', f'href="../{page}" hreflang="de"')
              .replace(f'href="fr/{page}"', f'href="../fr/{page}"')
              .replace(f'href="en/{page}"', f'href="../en/{page}"'))
        h = h.replace(' aria-current="page" title="Deutsch"', ' title="Deutsch"')
        h = h.replace(f'title="{NAMES[lang]}"', f'aria-current="page" title="{NAMES[lang]}"')

        if lang == "fr":
            # Französische Typografie: schmales geschütztes Leerzeichen vor : ; ? ! und in « »
            body_start = h.index("<body")
            head_part, body_part = h[:body_start], h[body_start:]
            # auch wenn danach ein Satzzeichen oder Anführungszeichen folgt, z. B. « … ».
            body_part = re.sub(r"""(?<=\S) ([:;?!»])(?=[\s<.,;)"'])""", " \\1", body_part)
            body_part = body_part.replace("« ", "« ")
            h = head_part + body_part

        out = site / lang / page
        out.parent.mkdir(exist_ok=True)
        out.write_text(h, encoding="utf-8")

        p = Texts(); p.feed(h)
        german = [s for s in p.out if (s in tr.T and tr.T[s][idx] != s)]
        hint = [s for s in p.out if s not in tr.T and s not in tr.SAME
                and re.search(r"\b(und|der|die|das|ist|wir|mit|für|auf|von|ein|eine|nicht|werden)\b", s)]
        print(f"{lang}/{page}: German strings left: {german or 'none'}; suspicious: {hint[:5] or 'none'}")

unused_f = [f[0][:50] for f in tr.FRAGMENTS if not frag_used[f[0]]]
unused_t = [k for k in tr.T if not t_used[k]]
print("unused fragments:", unused_f or "none")
print("unused translations:", unused_t or "none")
