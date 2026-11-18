"""Packt den Entwurf als ZIP für die Übergabe an die Website-Betreuung.

    python -I build_package.py ../wach-auf-redesign ../wach-auf-redesign/wach-auf-neues-design.zip

Im ZIP liegt alles aus dem Entwurfsordner unter einem Oberordner (Name der ZIP-Datei ohne .zip). Ausgelassen werden
ZIP-Dateien und ihre Zwischendateien (.zip.tmp), versteckte Dateien und Ordner (Name mit Punkt oder Windows-Attribut
„versteckt“/„System“), Office-Sperrdateien (~$…) und Thumbs.db/desktop.ini. Das Skript baut erst eine Zwischendatei,
prüft sie und ersetzt dann die alte ZIP. Vorher die Vorschaubilder in vorschau/ und UEBERGABE.md auf den Stand bringen.
"""
import hashlib
import os
import stat
import sys
import zipfile
from pathlib import Path

SKIP_NAMES = {"thumbs.db", "desktop.ini"}
HIDDEN = getattr(stat, "FILE_ATTRIBUTE_HIDDEN", 0) | getattr(stat, "FILE_ATTRIBUTE_SYSTEM", 0)


def hidden(path: Path) -> bool:
    if path.name.startswith(".") or path.name.startswith("~$"):
        return True
    return bool(getattr(path.stat(), "st_file_attributes", 0) & HIDDEN)


def files_to_pack(src: Path, skip: set[Path]) -> list[Path]:
    result = []
    for path in sorted(src.rglob("*")):
        rel_parts = path.relative_to(src).parts
        if any(hidden(src.joinpath(*rel_parts[:i + 1])) for i in range(len(rel_parts))):
            continue
        name = path.name.lower()
        if path.is_dir() or path.resolve() in skip or name.endswith((".zip", ".zip.tmp")) or name in SKIP_NAMES:
            continue
        result.append(path)
    return result


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build(src: Path, out: Path, tmp: Path) -> int:
    top = out.stem
    files = files_to_pack(src, {out, tmp})
    entry = {p: f"{top}/{p.relative_to(src).as_posix()}" for p in files}
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            z.write(path, entry[path])

    # Prüfen: lesbar, vollständig, inhaltsgleich mit dem Ordner
    with zipfile.ZipFile(tmp) as z:
        bad = z.testzip()
        complete = z.namelist() == [entry[p] for p in files]
        mismatched = [str(p) for p in files if sha256(z.read(entry[p])) != sha256(p.read_bytes())]
    if bad or not complete or mismatched:
        print(f"FEHLER: ZIP fehlerhaft (defekt: {bad}, vollständig: {complete}, abweichend: {mismatched})")
        return 1

    try:
        os.replace(tmp, out)
    except PermissionError:
        print(f"FEHLER: {out} ist noch geöffnet (z. B. in 7-Zip, im Explorer oder im Mailprogramm). Bitte schließen und neu starten.")
        return 1
    size = out.stat().st_size
    print(f"OK: {out} – {len(files)} Dateien, {size / 1_000_000:.1f} MB (Oberordner {top}/)")
    if size > 15_000_000:
        print("Hinweis: Für viele E-Mail-Postfächer zu groß – besser als Download-Link verschicken.")
    return 0


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    missing = [n for n in ("index.html", "UEBERGABE.md") if not (src / n).is_file()]
    if missing:
        print(f"FEHLER: {src} ist kein Entwurfsordner (es fehlt: {', '.join(missing)}).")
        return 1
    if out.suffix.lower() != ".zip":
        print(f"FEHLER: {out} muss auf .zip enden.")
        return 1
    if not out.parent.is_dir():
        print(f"FEHLER: Den Ordner {out.parent} gibt es nicht.")
        return 1

    tmp = out.with_name(out.name + ".tmp")
    try:
        return build(src, out, tmp)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
