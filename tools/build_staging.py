"""Build the password-protected review copy (staging) of the redesign.

Usage (from the repository root):
    python -I tools/build_staging.py wach-auf-redesign staging/public --host cloudflare
    python -I tools/build_staging.py wach-auf-redesign staging/public --host all-inkl
    python -I tools/build_staging.py wach-auf-redesign staging/public --host cloudflare --placeholder

The source folder is never changed. Everything is built and checked in <out>.tmp first; only a
build that passes all checks replaces the output folder. The output folder gets:
  * every file of the site except internal ones (ZIP, UEBERGABE.md, vorschau/, hidden/system files)
  * in every page: <meta name="robots" content="noindex, nofollow">, method="post" on the
    preview forms, and a small "Vorschau · Prüfliste" badge linking to the review page
  * the PayPal button points to #mitmachen instead of the live membership page, and the two
    czh.de links (the site showed hacked posts) point to #gemeinden until someone checks it
  * robots.txt (Disallow: /) and pruefen.html (review checklist, from staging_checklist.py)
  * --host cloudflare: _headers (X-Robots-Tag, no-cache) from staging/_headers
--placeholder writes only a "not ready yet" page, for the first deploy before access
protection is switched on.
"""
import argparse, datetime, hashlib, html, importlib.util, json, pathlib, posixpath, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
MARKER = ".staging-build"
EXCLUDE_TOP = {"UEBERGABE.md", "vorschau"}
PAGES = ["index.html", "mitglied-werden.html", "impressum.html", "datenschutz.html"]
LANGS = {"": "de", "fr/": "fr", "en/": "en"}
LIVE_MEMBER_LINK = '<a class="btn btn--dawn" href="https://wach-auf.com/mitglied-werden/">'
SKIP_NAMES = {"thumbs.db", "desktop.ini"}
# czh.de showed hacked posts in autumn 2026: switched off in the review copy until someone checks it.
CZH_LINKS = ['<a href="https://czh.de/lerne-wie-du-im-alltag-deinen-glauben-weitergeben-kannst/" target="_blank" rel="noopener">',
             '<a href="https://czh.de/" target="_blank" rel="noopener">']
CZH_TITLE = {
    "de": "Vorschau: Link abgeschaltet, bis geprüft ist, ob czh.de wieder sauber ist.",
    "fr": "Aperçu : lien désactivé jusqu’à ce que czh.de soit vérifié.",
    "en": "Preview: link switched off until czh.de has been checked.",
}

BADGE = {
    "de": ("Vorschau · Prüfliste", "Dies ist die Vorschau, nicht die echte Website. Zur Prüfliste"),
    "fr": ("Aperçu · Liste", "Ceci est un aperçu, pas le vrai site. Vers la liste de contrôle"),
    "en": ("Preview · Checklist", "This is a preview, not the live website. Open the review checklist"),
}
PAYPAL_TITLE = {
    "de": "Vorschau: Der PayPal-Link wird noch eingetragen.",
    "fr": "Aperçu : le lien PayPal sera ajouté plus tard.",
    "en": "Preview: the PayPal link will be added later.",
}
BADGE_CSS = """<style>
.staging-badge{position:fixed;left:max(12px,env(safe-area-inset-left));bottom:max(12px,env(safe-area-inset-bottom));z-index:60;
display:inline-flex;align-items:center;gap:.45em;padding:.5em .9em;border-radius:999px;background:#161a44;color:#fff;
border:2px solid #f6a805;font:600 13px/1.2 "Archivo","Helvetica Neue",Arial,sans-serif;text-decoration:none;
box-shadow:0 4px 14px rgba(13,16,48,.35)}
.staging-badge::before{content:"";width:.6em;height:.6em;border-radius:50%;background:#f6a805}
.staging-badge:hover,.staging-badge:focus-visible{background:#0d1030;outline:2px solid #fff;outline-offset:2px}
@media print{.staging-badge{display:none}}
</style>"""
SECTION_NAMES = {"#top": "Kopfbereich mit Video", "#site-nav": "Menü", "#main": "", "": ""}
PAGE_NAMES = {"index.html": "Startseite", "mitglied-werden.html": "Mitglied werden",
              "impressum.html": "Impressum", "datenschutz.html": "Datenschutz"}


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def die(msg):
    sys.exit(f"build_staging: {msg}")


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def once(text, old, new, what):
    if text.count(old) != 1:
        die(f"expected exactly one {what}, found {text.count(old)}")
    return text.replace(old, new)


def marker_of(folder):
    # The marker sits next to the folder so it is never uploaded with it.
    return folder.parent / (folder.name + MARKER)


def claim(folder):
    """Create the folder, or empty it if this script made it earlier."""
    if folder.exists():
        if not marker_of(folder).exists():
            die(f"{folder} exists and was not made by this script - refusing to delete it")
        # Empty it rather than delete it: on Windows a folder that a preview server is
        # serving cannot be removed, but its contents can.
        for child in folder.iterdir():
            shutil.rmtree(child) if child.is_dir() and not child.is_symlink() else child.unlink()
    folder.mkdir(parents=True, exist_ok=True)
    marker_of(folder).write_text("generated by tools/build_staging.py\n", encoding="utf-8")


def publish(tmp, out):
    """Replace the contents of out with a fully checked build from tmp."""
    claim(out)
    for child in tmp.iterdir():
        shutil.move(str(child), str(out / child.name))
    tmp.rmdir()
    marker_of(tmp).unlink()


def stamp(site):
    def git(*args):
        r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else ""
    commit = git("rev-parse", "--short", "HEAD") or "ohne Git"
    rel = site.resolve().relative_to(REPO).as_posix() if site.resolve().is_relative_to(REPO) else str(site)
    # The review page also depends on the checklist and on this script.
    dirty = bool(git("status", "--porcelain", "--", rel, "tools/staging_checklist.py", "tools/build_staging.py"))
    today = datetime.date.today()
    return f"{today.day}. {today.month}. {today.year}", commit + (" + lokale Änderungen" if dirty else "")


def copy_site(site, out):
    for p in sorted(site.rglob("*")):
        rel = p.relative_to(site)
        if (rel.parts[0] in EXCLUDE_TOP or any(part.startswith(".") for part in rel.parts)
                or p.name.lower() in SKIP_NAMES or p.suffix.lower() == ".zip"):
            continue
        if p.is_file():
            dest = out / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)


def transform_page(text, prefix, lang, page):
    label, title = BADGE[lang]
    text = once(text, '<meta charset="utf-8">',
                '<meta charset="utf-8">\n  <meta name="robots" content="noindex, nofollow">', "charset meta")
    text = once(text, "</head>", BADGE_CSS + "\n</head>", "</head>")
    badge = (f'  <a class="staging-badge" href="{"../" if prefix else ""}pruefen.html" '
             f'title="{html.escape(title)}">{html.escape(label)}</a>\n')
    text = once(text, "</body>", badge + "</body>", "</body>")
    if page == "index.html":
        text = once(text, LIVE_MEMBER_LINK,
                    f'<a class="btn btn--dawn" href="#mitmachen" title="{html.escape(PAYPAL_TITLE[lang])}">',
                    "PayPal button linking to the live site")
        for link in CZH_LINKS:
            text = once(text, link, f'<a href="#gemeinden" title="{html.escape(CZH_TITLE[lang])}">', f"link {link}")
    n = len(re.findall(r"<form\b[^>]*\bdata-preview-form\b[^>]*>", text))
    text = re.sub(r"<form\b(?![^>]*\bmethod=)([^>]*\bdata-preview-form\b)", r'<form method="post"\1', text)
    if "\r\n" in text:  # keep the page's CRLF line endings for the inserted lines too
        text = text.replace("\r\n", "\n").replace("\n", "\r\n")
    return text, n


def ids_of(text):
    return set(re.findall(r'\bid="([^"]+)"', text))


def section_name(page_text, anchor):
    if anchor in SECTION_NAMES:
        return SECTION_NAMES[anchor]
    i = page_text.find(f'id="{anchor[1:]}"')
    m = re.search(r"<h[1-4][^>]*>(.*?)</h[1-4]>", page_text[max(0, page_text.rfind("<", 0, i)):], re.S)
    return " ".join(re.sub(r"<[^>]+>", "", m.group(1)).split()) if m else ""


def link_label(page, page_text, anchor):
    prefix, base = (page.split("/", 1) if "/" in page else ("", page))
    name = PAGE_NAMES[base] + (f" ({prefix.upper()})" if prefix else "")
    sec = section_name(page_text, anchor)
    return f"{name} · {sec}" if sec else name


VERDICTS = {"ok": "✓ passt", "issue": "✗ Problem/Frage"}


def item_extras(what, rest):
    """Optional 5th element of a checklist item: {"source": text, "links": [(label, url)],
    "answers": [(name, date, verdict, note)], "settled": True}. Unknown keys or malformed values stop the build."""
    if len(rest) > 1:
        die(f"checklist item has too many fields: {what[:60]}")
    extra = rest[0] if rest else {}
    if not isinstance(extra, dict) or set(extra) - {"source", "links", "answers", "settled"}:
        die(f"checklist item extras must be a dict with source/links/answers/settled: {what[:60]}")
    if not isinstance(extra.get("source", ""), str):
        die(f"checklist source must be text: {what[:60]}")
    for label, url in extra.get("links", []):
        if not url.startswith("https://") or not label:
            die(f"checklist source link must be https and have a label: {url}")
    for name, date, verdict, note in extra.get("answers", []):
        if verdict not in VERDICTS or not name or not date:
            die(f"checklist answer needs name, date and ok/issue: {what[:60]}")
    if extra.get("settled") and not any(v == "ok" for _, _, v, _ in extra.get("answers", [])):
        die(f"a settled checklist item needs an ok answer saying who settled it: {what[:60]}")
    return extra


def build_review_page(out, checklist, when, version):
    texts = {}
    parts, nav, total, settled_total = [], [], 0, 0
    for role in checklist.ROLES:
        rows = []
        for i, (page, anchor, what, blocks, *rest) in enumerate(role["items"], 1):
            extra = item_extras(what, rest)
            # Settled items stay in staging_checklist.py as the record of who settled them,
            # but are left off the review page so reviewers only see what is still open.
            if extra.get("settled"):
                settled_total += 1
                continue
            if page not in texts:
                if not (out / page).exists():
                    die(f"checklist page {page} does not exist")
                texts[page] = read(out / page)
            if anchor and anchor[1:] not in ids_of(texts[page]):
                die(f"checklist anchor {page}{anchor} does not exist")
            # ID from the content: saved ticks follow the item when the list is reordered,
            # and a reworded item starts unticked again. Links and answers are not part of it.
            iid = f"{role['id']}-" + hashlib.sha1(f"{page}{anchor}{what}".encode()).hexdigest()[:8]
            total += 1
            flag = '<span class="flag">vor dem Livegang klären</span>' if blocks else ""
            sources = "".join(f'<a class="src" href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(label)} ↗</a>'
                              for label, url in extra.get("links", []))
            source = f'\n        <p class="source">{html.escape(extra["source"])}</p>' if extra.get("source") else ""
            answers = "".join(
                f'<p class="answer answer--{verdict}">Rückmeldung von {html.escape(name)} ({html.escape(date)}): {VERDICTS[verdict]}'
                + (f" – {html.escape(note)}" if note else "") + "</p>"
                for name, date, verdict, note in extra.get("answers", []))
            rows.append(f"""
      <li class="item" id="{iid}" data-item="{iid}">
        <p class="what" id="{iid}-what">{html.escape(what)}</p>{source}
        <p class="meta"><a class="go" href="{page}{anchor}" data-go="{iid}">{html.escape(link_label(page, texts[page], anchor))} →</a>{sources}{flag}</p>{answers}
        <div class="state" role="group" aria-labelledby="{iid}-what">
          <button type="button" data-set="ok" aria-pressed="false">✓ Passt</button>
          <button type="button" data-set="issue" aria-pressed="false">✗ Problem / Frage</button>
          <button type="button" data-set="" class="reset" hidden>zurücksetzen</button>
        </div>
        <label class="note" hidden><span>Anmerkung</span><textarea rows="2" data-note aria-describedby="{iid}-what"></textarea></label>
      </li>""")
        if not rows:  # every point of this role is settled
            continue
        nav.append(f'<a href="#{role["id"]}">{html.escape(role["title"].split(":")[0])} <span data-count="{role["id"]}"></span></a>')
        parts.append(f"""
    <section class="role" id="{role['id']}" data-role="{role['id']}" data-title="{html.escape(role['title'])}">
      <h2>{html.escape(role['title'])}</h2>
      <p class="intro">{html.escape(role['intro'])}</p>
      <ol>{''.join(rows)}
      </ol>
    </section>""")
    tr = "".join(f"""
      <div class="tr" lang="{lang}"><h3>{html.escape(t)}</h3><p>{html.escape(body)} <a href="{link}">{link} →</a></p></div>"""
                 for lang, (t, body, link) in checklist.TRANSLATOR_NOTE.items())
    count = (f"{total} offene{'r' if total == 1 else ''} Prüfpunkt{'' if total == 1 else 'e'}"
             + (f" ({settled_total} geklärte{'r' if settled_total == 1 else ''} nicht mehr aufgeführt)" if settled_total else ""))
    page = TEMPLATE.format(when=html.escape(when), version=html.escape(version), nav="\n      ".join(nav),
                           roles="".join(parts), translators=tr, count=count,
                           when_js=json.dumps(when), version_js=json.dumps(version))
    write(out / "pruefen.html", page)
    return total, settled_total


def check_refs(out):
    """Every local link, image, font and anchor must exist - with exact upper/lower case,
    because the web servers are case-sensitive even though Windows is not."""
    files = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
    dirs = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_dir()}
    id_cache, problems = {}, []
    for p in sorted(out.rglob("*")):
        if p.suffix not in (".html", ".css"):
            continue
        rel = p.relative_to(out).as_posix()
        base = posixpath.dirname(rel)
        text = read(p)
        refs = []
        if p.suffix == ".html":
            refs += re.findall(r'\b(?:src|href|poster)="([^"]*)"', text)
            for s in re.findall(r'\bsrcset="([^"]*)"', text):
                refs += [c.strip().split()[0] for c in s.split(",") if c.strip()]
            styles = " ".join(re.findall(r"<style\b[^>]*>(.*?)</style>", text, re.S)
                              + re.findall(r'\bstyle="([^"]*)"', text))
        else:
            styles = text
        refs += [u.strip().strip("'\"") for u in re.findall(r"url\(([^)]*)\)", styles)]
        for ref in map(html.unescape, refs):
            if not ref or re.match(r"^(?:[a-z][a-z0-9+.-]*:|//)", ref, re.I):
                continue
            target, _, frag = ref.split("?")[0].partition("#")
            if not target:
                if frag and p.suffix == ".html" and frag not in ids_of(text):
                    problems.append(f"{rel}: missing anchor {ref}")
                continue
            path = posixpath.normpath(posixpath.join(base, target))
            if path == ".." or path.startswith("../"):
                problems.append(f"{rel}: {ref} points outside the site")
                continue
            if path in dirs or path == ".":
                path = posixpath.normpath(posixpath.join(path, "index.html"))
            if path not in files:
                problems.append(f"{rel}: missing {ref} (names must match exactly, including upper/lower case)")
            elif frag and path.endswith(".html"):
                if path not in id_cache:
                    id_cache[path] = ids_of(read(out / path))
                if frag not in id_cache[path]:
                    problems.append(f"{rel}: missing anchor {ref}")
    return problems


def verify(out, placeholder):
    problems = []
    hidden = [p.relative_to(out).as_posix() for p in out.rglob("*")
              if any(part.startswith(".") for part in p.relative_to(out).parts) or p.name.lower() in SKIP_NAMES]
    if hidden:
        problems.append(f"hidden or system files in output: {hidden}")
    leaks = [x for x in ("UEBERGABE.md", "vorschau", "wach-auf-neues-design.zip") if (out / x).exists()]
    if leaks:
        problems.append(f"internal files in output: {leaks}")
    pages = {p.relative_to(out).as_posix(): read(p) for p in out.rglob("*.html")}
    unindexed = [r for r, t in pages.items() if 'name="robots" content="noindex' not in t]
    if unindexed:
        problems.append(f"pages without noindex: {unindexed}")
    if not placeholder:
        live = [r for r, t in pages.items()
                if LIVE_MEMBER_LINK in t or re.search(r'<a\b[^>]*\bhref="https?://(?:www\.)?czh\.de', t)]
        if live:
            problems.append(f"links to the live membership page or czh.de left in: {live}")
        problems += check_refs(out)
    if problems:
        die("checks failed - the output folder was left as it was:\n  " + "\n  ".join(problems))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site")
    ap.add_argument("out")
    ap.add_argument("--host", choices=["cloudflare", "all-inkl"], required=True)
    ap.add_argument("--placeholder", action="store_true")
    a = ap.parse_args()
    site, out = pathlib.Path(a.site), pathlib.Path(a.out)
    if not (site / "index.html").exists():
        die(f"{site} has no index.html")
    s, o = site.resolve(), out.resolve()
    if o == s or s in o.parents or o in s.parents:
        die("the output folder and the site folder must not contain each other")
    if o == REPO or o in REPO.parents:
        die("the output folder must not be the repository folder or above it")
    if out.exists() and not marker_of(out).exists():
        die(f"{out} exists and was not made by this script - refusing to delete it")

    # Build and check in a temporary folder first: if anything fails, the output folder
    # keeps the last good build and nothing half-finished can be uploaded.
    tmp = out.parent / (out.name + ".tmp")
    claim(tmp)
    when, version = stamp(site)
    write(tmp / "robots.txt", "User-agent: *\nDisallow: /\n")
    if a.host == "cloudflare":
        shutil.copy2(REPO / "staging" / "_headers", tmp / "_headers")
    forms = total = settled = 0
    if a.placeholder:
        write(tmp / "index.html", PLACEHOLDER)
    else:
        copy_site(site, tmp)
        for prefix, lang in LANGS.items():
            for page in PAGES:
                p = tmp / prefix / page
                text, n = transform_page(read(p), prefix, lang, page)
                forms += n
                write(p, text)
        total, settled = build_review_page(tmp, load("staging_checklist"), when, version)
    verify(tmp, a.placeholder)
    publish(tmp, out)

    if a.placeholder:
        print(f"Placeholder written to {out}. Deploy it, switch on access protection, then build without --placeholder.")
        return
    files = [p for p in out.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    print(f"Staging build OK: {len(files)} files, {size / 1e6:.1f} MB in {out}")
    print(f"  version {version}, {when}; {forms} preview forms; review page with {total} open check{'' if total == 1 else 's'}"
          + (f" ({settled} settled left out)" if settled else ""))
    if a.host == "all-inkl":
        print("  All-Inkl: append staging/all-inkl/htaccess-ergaenzung.txt to the .htaccess that the")
        print("  KAS 'Verzeichnisschutz' created - never upload an .htaccess over it.")


PLACEHOLDER = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Vorschau</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f2f4fa;color:#15183a;font:18px/1.5 Georgia,serif}</style>
</head><body><p>Die Vorschau wird gerade eingerichtet.</p></body></html>
"""

TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex, nofollow">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Vorschau prüfen – Wach Auf</title>
  <link rel="icon" href="https://wach-auf.com/wp-content/uploads/2025/12/cropped-favicon-16x16-1-32x32.png">
  <style>
    @font-face{{font-family:"Archivo";font-weight:400 900;font-display:swap;src:url(media/fonts/archivo-normal-latin.woff2) format("woff2")}}
    @font-face{{font-family:"Source Serif 4";font-weight:400 700;font-display:swap;src:url(media/fonts/source-serif-4-normal-latin.woff2) format("woff2")}}
    :root{{--night:#161a44;--night-deep:#0d1030;--dawn:#f6a805;--sky:#f2f4fa;--paper:#fff;--ink:#15183a;--mist:#565b84;--line:#d6dbea;
      --ok:#1d7a46;--issue:#b4361a;--display:"Archivo","Helvetica Neue",Arial,sans-serif;--text:"Source Serif 4",Georgia,serif}}
    *,*::before,*::after{{box-sizing:border-box}}
    [hidden]{{display:none!important}}
    html{{scroll-behavior:smooth;scroll-padding-top:16px}}
    body{{margin:0;background:var(--sky);color:var(--ink);font:17px/1.55 var(--text)}}
    a{{color:var(--night)}}
    .wrap{{max-width:860px;margin:0 auto;padding:0 16px}}
    header{{background:var(--night);color:#fff;padding:36px 0 28px}}
    header h1{{font:800 clamp(28px,6vw,40px)/1.1 var(--display);margin:0 0 8px}}
    header p{{margin:0;color:#e9ebf7}}
    .stamp{{margin-top:12px;font:500 14px/1.4 var(--display);color:#aeb3d6}}
    .start{{display:inline-block;margin-top:18px;padding:.7em 1.2em;border-radius:999px;background:var(--dawn);color:var(--night);
      font:700 16px/1 var(--display);text-decoration:none}}
    .notes{{background:var(--paper);border:1px solid var(--line);border-left:6px solid var(--dawn);border-radius:14px;padding:18px 20px;margin:28px 0}}
    .notes h2{{font:700 19px/1.2 var(--display);margin:0 0 8px}}
    .notes ul{{margin:0;padding-left:1.2em}} .notes li{{margin:.35em 0}}
    nav.roles{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}}
    nav.roles a{{padding:.45em .9em;border-radius:999px;background:var(--paper);border:1px solid var(--line);
      font:600 14px/1.2 var(--display);text-decoration:none}}
    nav.roles span{{color:var(--mist);font-weight:500}}
    .role{{margin:36px 0}}
    .role h2{{font:800 24px/1.2 var(--display);margin:0 0 4px}}
    .intro{{margin:0 0 14px;color:var(--mist)}}
    ol{{list-style:none;margin:0;padding:0;display:grid;gap:12px;counter-reset:n}}
    .item{{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:16px 18px;counter-increment:n}}
    .what::before{{content:counter(n) ". ";font:700 15px/1 var(--display);color:var(--mist)}}
    .item.is-ok{{border-color:var(--ok);box-shadow:inset 4px 0 0 var(--ok)}}
    .item.is-issue{{border-color:var(--issue);box-shadow:inset 4px 0 0 var(--issue)}}
    .item.is-last{{outline:3px solid var(--dawn);outline-offset:2px}}
    .what{{margin:0 0 8px}}
    .meta{{margin:0 0 12px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font:500 14px/1.3 var(--display)}}
    .go{{font-weight:700}}
    .flag{{padding:.2em .6em;border-radius:6px;background:#fff1cc;color:#6b4a00}}
    .src{{font-weight:600}}
    .source{{margin:0 0 10px;padding:.55em .8em;border-left:3px solid var(--line);background:var(--sky);border-radius:0 8px 8px 0;
      font-size:15px;line-height:1.5;color:var(--ink)}}
    .answer{{margin:0 0 12px;padding:.45em .7em;border-radius:8px;font:500 14px/1.4 var(--display)}}
    .answer--ok{{background:#eef7f1;color:#14532d}}
    .answer--issue{{background:#fbeeea;color:#7a2410}}
    .state{{display:flex;flex-wrap:wrap;gap:8px}}
    .state button,.actions button{{font:600 15px/1 var(--display);padding:.6em 1em;border-radius:10px;border:1.5px solid var(--line);
      background:var(--sky);color:var(--ink);cursor:pointer;min-height:44px}}
    .state button[data-set="ok"][aria-pressed="true"]{{background:var(--ok);border-color:var(--ok);color:#fff}}
    .state button[data-set="issue"][aria-pressed="true"]{{background:var(--issue);border-color:var(--issue);color:#fff}}
    .state .reset{{background:none;border-color:transparent;color:var(--mist);text-decoration:underline}}
    button:focus-visible,a:focus-visible,textarea:focus-visible,input:focus-visible{{outline:3px solid var(--dawn);outline-offset:2px}}
    .note{{display:grid;gap:4px;margin-top:12px;font:600 14px/1.2 var(--display)}}
    textarea,input{{width:100%;font:16px/1.4 var(--text);padding:.55em .7em;border:1.5px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}}
    .tr{{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:12px 0}}
    .tr h3{{font:700 18px/1.2 var(--display);margin:0 0 6px}} .tr p{{margin:0}}
    .send{{background:var(--night);color:#fff;border-radius:18px;padding:22px 20px;margin:40px 0 56px}}
    .send h2{{font:800 22px/1.2 var(--display);margin:0 0 8px}} .send p{{color:#e9ebf7;margin:0 0 12px}}
    .send label{{display:grid;gap:4px;font:600 14px/1.2 var(--display);margin-bottom:12px}}
    .actions{{display:flex;flex-wrap:wrap;gap:10px}}
    .actions .primary{{background:var(--dawn);border-color:var(--dawn);color:var(--night)}}
    .send output{{display:block;margin-top:10px;font:600 14px/1.3 var(--display);color:var(--dawn)}}
    #summary{{margin-top:12px;min-height:9em}}
    footer{{color:var(--mist);font:14px/1.4 var(--display);padding-bottom:40px}}
  </style>
</head>
<body>
  <header>
    <div class="wrap">
      <h1>Vorschau prüfen</h1>
      <p>Das ist der Entwurf der neuen Website von Wach Auf e.V. – noch nicht öffentlich. Hier steht, was vor dem Livegang geprüft werden muss.</p>
      <p class="stamp">Stand: {when} · Version {version} · {count}</p>
      <a class="start" href="index.html">Zur Vorschau der Startseite →</a>
    </div>
  </header>
  <main class="wrap">
    <section class="notes" aria-labelledby="notes-h">
      <h2 id="notes-h">Bitte beachten</h2>
      <ul>
        <li><strong>Vertraulich:</strong> Link und Zugangsdaten bitte nicht weitergeben und keine Bildschirmfotos öffentlich teilen – einige Fotos sind noch nicht freigegeben.</li>
        <li><strong>Echte Angaben:</strong> IBAN und E-Mail-Adressen auf der Seite sind echt. Bitte keine Test-Überweisungen und keine Test-Mails an diese Adressen.</li>
        <li><strong>Formulare</strong> verschicken in der Vorschau nichts. Der Knopf „Mit PayPal spenden“ hat noch kein Ziel, und die zwei Links auf czh.de sind abgeschaltet.</li>
        <li>Unten links auf jeder Seite führt der Knopf <strong>„Vorschau · Prüfliste“</strong> hierher zurück.</li>
        <li>Logo, Gebetsfoto und vier Porträts werden von der heutigen Website wach-auf.com geladen.</li>
        <li>„Künftig direkt abspielen“ bei Videos wird im Browser gespeichert. Um den Hinweis wieder zu sehen: Website-Daten dieser Seite im Browser löschen.</li>
        <li><strong>Schon beantwortet:</strong> Was schon geklärt ist, steht nicht mehr auf der Liste. Bei manchen Punkten steht eine Rückmeldung, die schon eingegangen ist. Sie bleiben offen, weil noch etwas fehlt – oder, bei „Darstellung und Bedienung“, weil jedes Gerät zählt: bitte selbst ausprobieren.</li>
        <li><strong>So gibst du Rückmeldung:</strong> Punkte, die dich betreffen, öffnen, „Passt“ oder „Problem / Frage“ wählen und eine Anmerkung schreiben. Ganz unten „Rückmeldung kopieren“ und an die Person schicken, die dir den Link gegeben hat. Bei Darstellungsfehlern bitte Gerät, Browser und ein Bildschirmfoto dazu. Deine Häkchen bleiben in diesem Browser gespeichert.</li>
      </ul>
    </section>
    <nav class="roles" aria-label="Bereiche">
      {nav}
      <a href="#senden">Rückmeldung senden</a>
    </nav>
    {roles}
    <section class="role" aria-labelledby="tr-h">
      <h2 id="tr-h">Für Übersetzer / Pour les relecteurs / For proofreaders</h2>{translators}
    </section>
    <section class="send" id="senden" aria-labelledby="send-h">
      <h2 id="send-h">Rückmeldung senden</h2>
      <p>Fasst alle Punkte mit „Passt“, „Problem / Frage“ und deinen Anmerkungen zusammen.</p>
      <label>Dein Name<input type="text" id="who" autocomplete="name"></label>
      <div class="actions">
        <button type="button" class="primary" id="copy">Rückmeldung kopieren</button>
        <button type="button" id="clear">Alles zurücksetzen</button>
      </div>
      <output id="copied" aria-live="polite"></output>
      <textarea id="summary" readonly hidden aria-label="Zusammenfassung"></textarea>
    </section>
    <footer>Erzeugt mit tools/build_staging.py · Version {version}</footer>
  </main>
  <script>
  (() => {{
    const KEY = 'wa-review-v1', VERSION = {version_js}, WHEN = {when_js};
    const load = () => {{ try {{ return JSON.parse(localStorage.getItem(KEY)) || {{}}; }} catch (e) {{ return {{}}; }} }};
    const save = () => {{ try {{ localStorage.setItem(KEY, JSON.stringify(state)); }} catch (e) {{}} }};
    let state = load();
    // Change one item: re-read first, so a second open tab of this page does not overwrite it.
    function update(id, change) {{
      state = load();
      const s = Object.assign({{}}, state[id]);
      change(s);
      if (!s.v && !(s.n && s.n.trim())) delete state[id]; else state[id] = s;
      save();
      return s;
    }}
    const items = [...document.querySelectorAll('[data-item]')];
    const repaintAll = () => {{ state = load(); items.forEach(paint); counts(); }};
    window.addEventListener('storage', (e) => {{ if (e.key === KEY) repaintAll(); }});
    window.addEventListener('pageshow', (e) => {{ if (e.persisted) repaintAll(); }});

    function paint(li) {{
      const s = state[li.dataset.item] || {{}};
      li.classList.toggle('is-ok', s.v === 'ok');
      li.classList.toggle('is-issue', s.v === 'issue');
      li.querySelectorAll('[data-set]').forEach(b => {{
        if (b.dataset.set) b.setAttribute('aria-pressed', String(s.v === b.dataset.set));
        else b.hidden = !s.v;
      }});
      const note = li.querySelector('.note');
      note.hidden = !s.v && !s.n;
      const ta = li.querySelector('[data-note]');
      if (document.activeElement !== ta) ta.value = s.n || '';
    }}
    function counts() {{
      document.querySelectorAll('[data-role]').forEach(sec => {{
        const all = sec.querySelectorAll('[data-item]');
        const done = [...all].filter(li => {{ const s = state[li.dataset.item] || {{}}; return s.v || (s.n && s.n.trim()); }}).length;
        const c = document.querySelector('[data-count="' + sec.dataset.role + '"]');
        if (c) c.textContent = done + '/' + all.length;
      }});
    }}
    items.forEach(li => {{
      li.querySelectorAll('[data-set]').forEach(b => b.addEventListener('click', () => {{
        const s = update(li.dataset.item, (x) => {{ x.v = b.dataset.set; }});
        paint(li); counts();
        if (s.v === 'issue') li.querySelector('[data-note]').focus();
      }}));
      li.querySelector('[data-note]').addEventListener('input', e => {{
        update(li.dataset.item, (x) => {{ x.n = e.target.value; }});
        counts();
      }});
      li.querySelector('[data-go]').addEventListener('click', () => {{
        try {{ localStorage.setItem(KEY + '-last', li.dataset.item); }} catch (e) {{}}
      }});
      paint(li);
    }});
    counts();

    let last = null;
    try {{ last = localStorage.getItem(KEY + '-last'); }} catch (e) {{}}
    const lastEl = last && !location.hash && document.getElementById(last);
    if (lastEl) {{ lastEl.classList.add('is-last'); lastEl.scrollIntoView({{block: 'center'}}); }}

    const who = document.getElementById('who');
    try {{ who.value = localStorage.getItem(KEY + '-who') || ''; }} catch (e) {{}}
    who.addEventListener('input', () => {{ try {{ localStorage.setItem(KEY + '-who', who.value); }} catch (e) {{}} }});

    function summary() {{
      state = load();
      const lines = ['Rückmeldung zur Vorschau (Version ' + VERSION + ', Stand ' + WHEN + ')'];
      if (who.value.trim()) lines.push('Von: ' + who.value.trim());
      let open = 0;
      document.querySelectorAll('[data-role]').forEach(sec => {{
        const rows = [];
        sec.querySelectorAll('[data-item]').forEach((li, i) => {{
          const s = state[li.dataset.item] || {{}};
          if (!s.v && !s.n) {{ open++; return; }}
          const mark = s.v === 'ok' ? '✓ passt' : s.v === 'issue' ? '✗ Problem/Frage' : '• Anmerkung';
          rows.push((i + 1) + '. ' + mark + ' – ' + li.querySelector('.what').textContent.trim());
          rows.push('   Seite: ' + li.querySelector('[data-go]').textContent.replace(' →', ''));
          if (s.n && s.n.trim()) rows.push('   Anmerkung: ' + s.n.trim());
        }});
        if (rows.length) lines.push('', '== ' + sec.dataset.title + ' ==', ...rows);
      }});
      lines.push('', 'Nicht bearbeitet: ' + open + ' von ' + items.length + ' Punkten.');
      return lines.join('\\n');
    }}
    const out = document.getElementById('copied'), box = document.getElementById('summary');
    document.getElementById('copy').addEventListener('click', async () => {{
      const text = summary();
      box.value = text; box.hidden = false;
      try {{ await navigator.clipboard.writeText(text); out.textContent = 'Kopiert – jetzt in eine E-Mail oder Nachricht einfügen.'; }}
      catch (e) {{ box.focus(); box.select(); out.textContent = 'Text unten markiert – bitte selbst kopieren (Strg+C bzw. lange tippen).'; }}
    }});
    document.getElementById('clear').addEventListener('click', () => {{
      if (!confirm('Alle Häkchen und Anmerkungen in diesem Browser löschen?')) return;
      state = {{}}; save(); items.forEach(paint); counts(); box.hidden = true; out.textContent = '';
    }});
  }})();
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
