"""Check a deployed review copy (staging) from the outside.

Usage:
    python -I tools/check_staging.py https://vorschau.example.org                (lock check only)
    python -I tools/check_staging.py https://vorschau.example.org --user anna    (asks for the password)
    python -I tools/check_staging.py https://wach-auf-vorschau.NAME.workers.dev  (Cloudflare Access)
    python -I tools/check_staging.py http://127.0.0.1:8095 --local               (local build)

Checks, in this order:
  1. Without login nothing is readable: the start page, the checklist, robots.txt and a photo
     all answer 401 with a Basic login (All-Inkl) or redirect to *.cloudflareaccess.com
     (Cloudflare Access). A 403 or 404 is NOT proof of a password and fails.
  2. http:// redirects to https:// before any login is asked (skipped for --local).
  With login (--user; or --header-env for a Cloudflare Access service token; or --local):
  3. All 24 pages, pruefen.html and robots.txt load, every page carries noindex, and the
     server sends X-Robots-Tag: noindex.
  4. Internal files are not online (UEBERGABE.md, the ZIP, vorschau/).
  5. Both videos answer a Range request with 206 (needed for Safari/iPhone).
Passwords and tokens never go on the command line: the password is asked for (or read from
the environment variable named by --password-env), header values come from environment variables.
"""
import argparse, base64, getpass, os, sys, urllib.error, urllib.parse, urllib.request

PAGES = [p + f for p in ("", "fr/", "en/")
         for f in ("index.html", "mitglied-werden.html", "impressum.html", "datenschutz.html", "veranstaltungen.html",
                   "veranstaltung-evangelisation-fulda-2027.html", "anmeldung-evangelisation-fulda-2027.html",
                   "veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html")]
LOCK_PROBES = ["", "index.html", "pruefen.html", "robots.txt", "media/hero-poster.jpg"]
INTERNAL = ["UEBERGABE.md", "wach-auf-neues-design.zip", "vorschau/startseite-handy.jpg",
            "public.staging-build", ".staging-build"]
VIDEOS = ["media/hero-fulda-2024.mp4", "media/hero-fulda-2024-hoch.mp4"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)
results = []


def fetch(url, headers=None, follow_same_host=False):
    req = urllib.request.Request(url, headers={"User-Agent": "staging-check", **(headers or {})})
    try:
        with OPENER.open(req, timeout=30) as r:
            return r.status, r.headers, r.read(), url
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location", "") if e.headers else ""
        if follow_same_host and e.code in (301, 302, 303, 307, 308) and loc:
            nxt = urllib.parse.urljoin(url, loc)
            a, b = urllib.parse.urlsplit(url), urllib.parse.urlsplit(nxt)
            if (a.scheme, a.netloc) == (b.scheme, b.netloc):
                return fetch(nxt, headers)  # one hop, e.g. Cloudflare's /page.html -> /page
        return e.code, e.headers, e.read() if e.fp else b"", url
    except urllib.error.URLError as e:
        return None, {}, str(e.reason).encode(), url


def hdr(headers, name):
    return (headers.get(name, "") if headers else "") or ""


def is_locked(status, headers):
    if status == 401 and "basic" in hdr(headers, "WWW-Authenticate").lower():
        return True
    host = urllib.parse.urlsplit(hdr(headers, "Location")).hostname or ""
    return status in (301, 302, 303, 307, 308) and host.endswith(".cloudflareaccess.com")


def report(ok, what, detail="", warn=False):
    tag = "PASS" if ok else ("WARN" if warn else "FAIL")
    results.append(tag)
    print(f"[{tag}] {what}" + (f" - {detail}" if detail else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--user", help="a reviewer login (All-Inkl); the password is asked for")
    ap.add_argument("--password-env", default="STAGING_PASSWORD",
                    help="take the password from this environment variable instead of asking")
    ap.add_argument("--header-env", action="append", default=[], metavar="VAR",
                    help='environment variable holding a header line, e.g. "CF-Access-Client-Secret: ..." (repeatable)')
    ap.add_argument("--local", action="store_true", help="local build without login (skips 1, 2 and 5)")
    a = ap.parse_args()
    base = a.url.rstrip("/") + "/"

    auth = {}
    for var in a.header_env:
        line = os.environ.get(var, "")
        k, sep, v = line.partition(":")
        if not sep:
            sys.exit(f"Environment variable {var} must hold 'Header-Name: value'")
        auth[k.strip()] = v.strip()
    if a.user:
        pw = os.environ.get(a.password_env) or getpass.getpass(f"Passwort für {a.user}: ")
        auth["Authorization"] = "Basic " + base64.b64encode(f"{a.user}:{pw}".encode()).decode()

    if not a.local:
        for probe in LOCK_PROBES:
            status, headers, _, _ = fetch(base + probe)
            loc = hdr(headers, "Location")
            locked = is_locked(status, headers)
            hint = "" if locked else " (403/404 or 200 means: no password protection on this path)"
            report(locked, f"1. without login locked: /{probe}", f"HTTP {status} {loc[:70]}{hint}")
        if base.startswith("https://"):
            status, headers, _, _ = fetch("http://" + base[len("https://"):])
            loc = hdr(headers, "Location")
            report(status in (301, 302, 307, 308) and loc.startswith("https://"),
                   "2. http:// redirects to https:// before the login",
                   f"HTTP {status} {loc[:70]}" + (" - turn on 'SSL erzwingen' in KAS" if status == 401 else ""),
                   warn=status is None)
        else:
            report(False, "2. staging must use https://", base)

    if not (auth or a.local):
        print("\nNo login given: page checks skipped. For All-Inkl add --user; for Cloudflare Access open the site")
        print("in a private browser window instead (you should see the Cloudflare login, then the site after the PIN).")
    else:
        for page in PAGES + ["pruefen.html"]:
            status, headers, body, final = fetch(base + page, auth, follow_same_host=True)
            text = body.decode("utf-8", "replace")
            meta = 'name="robots" content="noindex' in text
            xrt = "noindex" in hdr(headers, "X-Robots-Tag")
            ok = status == 200 and meta and (xrt or a.local)
            report(ok, f"3. {page}", f"HTTP {status}, meta noindex {meta}, header noindex {xrt}")
        status, _, body, _ = fetch(base + "robots.txt", auth)
        report(status == 200 and b"Disallow: /" in body, "3. robots.txt disallows everything", f"HTTP {status}")
        for path in INTERNAL:
            status, _, _, _ = fetch(base + path, auth)
            report(status in (403, 404), f"4. not online: {path}", f"HTTP {status}")
        for v in VIDEOS:
            status, headers, body, _ = fetch(base + v, {**auth, "Range": "bytes=0-1"})
            cr, ctype = hdr(headers, "Content-Range"), hdr(headers, "Content-Type")
            ok = status == 206 and cr.startswith("bytes 0-1/") and len(body) == 2 and ctype.startswith("video/mp4")
            report(ok, f"5. {v} answers Range with 206", f"HTTP {status}, {cr or 'no Content-Range'}, {ctype}",
                   warn=a.local)

    fails = results.count("FAIL")
    print(f"\n{results.count('PASS')} passed, {results.count('WARN')} warnings, {fails} failed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
