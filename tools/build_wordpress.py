"""Baut das WordPress-Theme „Wach Auf (neues Design)“, ein Child-Theme von Flatsome, aus dem Entwurf.

    python -I build_wordpress.py ../wach-auf-redesign ../wordpress

Nimmt die handgeschriebenen Dateien aus ../wordpress/theme/ (style.css, functions.php, assets/wordpress.css), erzeugt
front-page.php aus der deutschen Startseite index.html und kopiert styles.css, script.js und die Medien der Startseite
dazu. Ergebnis: ../wordpress/build/wach-auf/ und ../wordpress/build/wach-auf.zip (Design > Themes > Theme hochladen).

Bewusst nicht im Theme (Regeln aus UEBERGABE.md):
- die NEW-FIRE-Fotos und ihr Block: Dateien im Theme-Ordner sind öffentlich abrufbar, die Erlaubnis fehlt noch
- das Beispiel Fulda 2027: statt der Karte zeigt WordPress den nächsten Termin aus The Events Calendar
- die zwei Links auf czh.de, bis die Website des CZH wieder sauber ist (der Name bleibt als Text)
- die HTML-Kommentare: Sie werden zu PHP-Kommentaren und stehen nicht im Quelltext der Seite
- die Sprachwahl DE | FR | EN, bis es die französische und englische Startseite in WordPress gibt
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

SLUG = "wach-auf"

# Seiten des Entwurfs -> Adressen in WordPress (wie auf wach-auf.com; /impressum/ gibt es dort noch nicht)
PAGES = {
    "veranstaltungen.html": "/events/",
    "mitglied-werden.html": "/mitglied-werden/",
    "datenschutz.html": "/datenschutzerklaerung/",
    "impressum.html": "/impressum/",
}

HEAD = """<?php
/**
 * Startseite. ERZEUGT von tools/build_wordpress.py aus wach-auf-redesign/index.html: dort ändern, nicht hier.
 */

defined( 'ABSPATH' ) || exit;

$m = esc_url( get_theme_file_uri( 'assets/media' ) );
$u = esc_url( wp_get_upload_dir()['baseurl'] );
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
  <meta charset="<?php bloginfo( 'charset' ); ?>">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{description}">
  <link rel="preload" href="<?php echo $m; ?>/{preload}" as="font" type="font/woff2" crossorigin>
  <?php wach_auf_head(); ?>
</head>
<body <?php body_class(); ?>>"""

FOOT = """  <?php wp_footer(); ?>
</body>
</html>
"""


def replace(pattern: str, repl, text: str, expected: int | None = 1) -> str:
    """Ersetzt und prüft die Zahl der Treffer (None: mindestens einer), damit Änderungen am Entwurf auffallen."""
    new, n = re.subn(pattern, repl, text, flags=re.S)
    if (expected is None and n == 0) or (expected is not None and n != expected):
        raise SystemExit(f"FEHLER: {n} Treffer für {pattern!r} in index.html (erwartet: {expected or 'mindestens 1'}).")
    return new


def page_link(match: re.Match) -> str:
    page = match.group(1)
    if page not in PAGES:
        raise SystemExit(f"FEHLER: Für {page} ist keine WordPress-Adresse eingetragen (PAGES in build_wordpress.py).")
    return f"href=\"<?php echo esc_url( home_url( '{PAGES[page]}' ) ); ?>\""


def php_comment(match: re.Match) -> str:
    text = match.group(1)
    if "*/" in text:
        raise SystemExit(f"FEHLER: Kommentar enthält */ und lässt sich nicht in PHP umwandeln: {text[:80]!r}")
    return f"<?php /*{text}*/ ?>"


def front_page(html: str) -> str:
    head, rest = html.split("<body>", 1)
    body = rest.split("</body>", 1)[0]
    if "<?" in body:
        raise SystemExit("FEHLER: index.html enthält „<?“, das würde PHP-Code.")
    description = re.search(r'<meta name="description" content="([^"]*)">', head).group(1)
    preload = re.search(r'<link rel="preload" href="media/([^"]+)"', head).group(1)

    body = replace(r'\s*<nav class="lang-switch".*?</nav>', "", body)
    body = replace(r'\s*<!-- NEW FIRE ESSEN 2024.*?<article class="newfire".*?</article>', "", body)
    body = replace(r'<!-- BEISPIEL \(erfunden\).*?-->\s*<article class="event-card">.*?</article>',
                   "<?php wach_auf_next_event(); ?>", body)
    body = replace(r'<form class="inline-form" data-preview-form>.*?</form>',
                   "<?php wach_auf_form( 'Newsletter (neues Design)' ); ?>", body)
    body = replace(r'<form class="contact__form" data-preview-form>.*?</form>',
                   "<?php wach_auf_form( 'Kontakt (neues Design)' ); ?>", body)
    body = replace(r'\s*<div class="partner__links"><a href="https://czh\.de/[^"]*"[^>]*>[^<]*</a></div>', "", body)
    body = replace(r'<a href="https://czh\.de/"[^>]*>([^<]*)</a>', r"\1", body)
    body = replace(r'\s*<script src="script\.js"></script>', "", body)
    body = replace(r'href="([a-z0-9-]+\.html)"', page_link, body, None)
    body = replace(r'(src|href|poster)="media/([^"]+)"', r'\1="<?php echo $m; ?>/\2"', body, None)
    body = replace(r'https://wach-auf\.com/wp-content/uploads/', "<?php echo $u; ?>/", body, None)
    body = replace(r'"https://wach-auf\.com/mitglied-werden/"', "\"<?php echo esc_url( home_url( '/mitglied-werden/' ) ); ?>\"", body)
    body = replace(r"<!--(.*?)-->", php_comment, body, None)

    leftovers = {
        "Pfad zu media/": r'="media/',
        "Link auf eine .html-Seite": r'href="[^"]*\.html',
        "Adresse wach-auf.com": r"https?://(www\.)?wach-auf\.com",
        "czh.de": r"czh\.de",
        "NEW FIRE": r"newfire|NEW FIRE",
        "Beispiel Fulda 2027": r"fulda-2027|sample-tag",
        "Vorschau-Formular": r"data-preview-form",
        "HTML-Kommentar": r"<!--",
    }
    found = [name for name, pattern in leftovers.items() if re.search(pattern, body)]
    if found:
        raise SystemExit(f"FEHLER: In front-page.php steht noch: {', '.join(found)}.")
    return HEAD.format(description=description, preload=preload) + body.rstrip() + "\n" + FOOT


def build(src: Path, out: Path) -> int:
    theme = out / "build" / SLUG
    if theme.exists():
        shutil.rmtree(theme)
    shutil.copytree(out / "theme", theme)

    php = front_page((src / "index.html").read_text(encoding="utf-8"))
    (theme / "front-page.php").write_text(php, encoding="utf-8", newline="\n")

    assets = theme / "assets"
    shutil.copy2(src / "styles.css", assets / "styles.css")
    shutil.copy2(src / "script.js", assets / "script.js")
    shutil.copytree(src / "media" / "fonts", assets / "media" / "fonts")
    # Medien aus front-page.php und die, die script.js selbst einsetzt (Standbild hero-poster-hoch.jpg fürs Handy)
    used = set(re.findall(r'<\?php echo \$m; \?>/([^"]+)"', php))
    used |= set(re.findall(r"[\w-]+\.(?:jpg|png|webp|mp4)", (src / "script.js").read_text(encoding="utf-8")))
    for name in sorted(n for n in used if not n.startswith("fonts/")):
        source = src / "media" / name
        if not source.is_file():
            print(f"FEHLER: media/{name} fehlt im Entwurf.")
            return 1
        shutil.copy2(source, assets / "media" / name)

    zip_path = out / "build" / f"{SLUG}.zip"
    files = sorted(p for p in theme.rglob("*") if p.is_file())
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            z.write(path, f"{SLUG}/{path.relative_to(theme).as_posix()}")
    with zipfile.ZipFile(zip_path) as z:
        if z.testzip() or len(z.namelist()) != len(files):
            print(f"FEHLER: {zip_path} ist fehlerhaft.")
            return 1
    print(f"OK: {theme} und {zip_path} – {len(files)} Dateien, {zip_path.stat().st_size / 1_000_000:.1f} MB")
    return 0


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    missing = [n for n in ("index.html", "styles.css", "script.js", "media/fonts") if not (src / n).exists()]
    if missing:
        print(f"FEHLER: {src} ist kein Entwurfsordner (es fehlt: {', '.join(missing)}).")
        return 1
    if not (out / "theme" / "functions.php").is_file():
        print(f"FEHLER: In {out} fehlt theme/functions.php.")
        return 1
    return build(src, out)


if __name__ == "__main__":
    sys.exit(main())
