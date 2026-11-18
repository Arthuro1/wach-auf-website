# Tools for the Wach Auf website design

These scripts generate pages from the German originals in `../wach-auf-redesign/`.
Run them from this folder with Python 3 (and Node for screenshots).

| Script | What it does |
|---|---|
| `make_subpages.py` | Builds the German membership, legal-notice and privacy pages using the homepage's header and footer. |
| `policy2.py` | The privacy policy text in German, French and English, side by side. Edit it here. |
| `translations.py` | French and English text for everything else on the pages. |
| `build_languages.py` | Writes the `fr/` and `en/` pages and reports any German text left untranslated. |
| `extract_strings.py` | Lists every visible text on a page (handy when adding new content). |
| `shoot.mjs` | Takes screenshots with headless Chrome (`node shoot.mjs <url> <out-dir> <width> <height> [mobile]`). |
| `build_photos.py` | Crops Stéphane's portrait (from his round profile picture), scales the worship photo and copies the 10 NEW FIRE Essen 2024 photos plus thumbnails from `quellen/` into `media/` (needs ffmpeg; see `quellen/README.md`). |

After changing the German homepage, a translation or the privacy policy, run:

```
python make_subpages.py ../wach-auf-redesign
python build_languages.py ../wach-auf-redesign
```
