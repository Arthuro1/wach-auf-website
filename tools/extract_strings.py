"""List every translatable string in an HTML file. Usage: python -I extract_strings.py <index.html> [out.json]"""
import sys, json
from html.parser import HTMLParser

ATTRS = {"alt", "aria-label", "title", "placeholder", "data-title", "content", "data-region"}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        d = dict(attrs)
        if tag == "meta" and d.get("name") != "description":
            return
        for k, v in attrs:
            if k in ATTRS and v and v.strip():
                self.out.append(("attr:" + k, v))
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1
    def handle_data(self, data):
        if self.skip:
            return
        t = " ".join(data.split())
        if t:
            self.out.append(("text", t))

p = P()
p.feed(open(sys.argv[1], encoding="utf-8").read())
seen, rows = set(), []
for kind, s in p.out:
    if s not in seen:
        seen.add(s)
        rows.append(s)
print(len(rows), "unique strings")
if len(sys.argv) > 2:
    json.dump(rows, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
else:
    for r in rows:
        print(r)
