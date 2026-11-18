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
| `build_staging.py` | Builds the password-protected review copy in `../staging/public/` (noindex, review badge, checklist page `pruefen.html`, internal files left out). See `../staging/README.md`. |
| `staging_checklist.py` | The reviewer checklist points (German), grouped by role. Edit them here. |
| `check_staging.py` | Checks a deployed review copy from outside: locked without login, https, noindex, all pages, no internal files, video range requests. |

After changing the German homepage, a translation or the privacy policy, run:

```
python make_subpages.py ../wach-auf-redesign
python build_languages.py ../wach-auf-redesign
```
