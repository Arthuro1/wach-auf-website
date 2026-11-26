# Tools for the Wach Auf website design

These scripts generate pages from the German originals in `../wach-auf-redesign/`.
Run them from this folder with Python 3 (and Node for screenshots).

| Script | What it does |
|---|---|
| `make_subpages.py` | Builds the German membership, legal-notice and privacy pages, the events overview `veranstaltungen.html`, the two event pages and the booking step, using the homepage's header and footer (plus the video consent dialog on pages with videos). |
| `policy2.py` | The privacy policy text in German, French and English, side by side. Edit it here. |
| `translations.py` | French and English text for everything else on the pages. |
| `build_languages.py` | Writes the `fr/` and `en/` pages and reports any German text left untranslated. |
| `extract_strings.py` | Lists every visible text on a page (handy when adding new content). |
| `shoot.mjs` | Takes screenshots with headless Chrome (`node shoot.mjs <url> <out-dir> <width> <height> [mobile]`). With the environment variable `FULL=<file>.jpg` it saves the whole page as one image; pages taller than 16 000 px are captured in strips and joined with ffmpeg, which must be on the PATH (Chrome repeats the top of the page beyond 16 384 px). |
| `build_package.py` | Packs the draft into the handover ZIP (`python -I build_package.py ../wach-auf-redesign ../wach-auf-redesign/wach-auf-neues-design.zip`), leaving out ZIPs, hidden and system files, and checks the result. Refresh `vorschau/` and `UEBERGABE.md` first. |
| `build_photos.py` | Crops Stéphane's portrait (from his round profile picture), scales the worship photo and copies the 10 NEW FIRE Essen 2024 photos plus thumbnails from `quellen/` into `media/` (needs ffmpeg; see `quellen/README.md`). |
| `build_hero.py` | Builds the homepage hero video from the two 4K Fulda 2024 originals in `quellen/fulda-2024/`: cuts off the title and end card of each, joins day 2 and day 3 into one silent 49 s loop (1280×720), makes the phone version (720×1280, crop window placed shot by shot) and both poster frames (needs ffmpeg; see `quellen/README.md`). |
| `build_wordpress.py` | Builds the WordPress child theme with the new homepage (`python -I build_wordpress.py ../wach-auf-redesign ../wordpress`) into `../wordpress/build/`. See `../wordpress/README.md`. |
| `build_staging.py` | Builds the password-protected review copy in `../staging/public/` (noindex, review badge, checklist page `pruefen.html`, internal files left out). See `../staging/README.md`. |
| `staging_checklist.py` | The reviewer checklist points (German), grouped by role. Edit them here. |
| `check_staging.py` | Checks a deployed review copy from outside: locked without login, https, noindex, all pages, no internal files, video range requests. |

After changing the German homepage, a translation or the privacy policy, run:

```
python make_subpages.py ../wach-auf-redesign
python build_languages.py ../wach-auf-redesign
```

Screenshots for `../wach-auf-redesign/vorschau/` (serve `wach-auf-redesign` on port 8080 first, e.g. the
`wach-auf-website` entry in `../.claude/launch.json`; use a scratch folder as `<out-dir>` and copy the JPGs over):

```
FULL=startseite-computer.jpg node shoot.mjs http://127.0.0.1:8080/index.html <out-dir> 1280 800
FULL=startseite-handy.jpg node shoot.mjs http://127.0.0.1:8080/index.html <out-dir> 390 844 mobile
FULL=startseite-fr.jpg node shoot.mjs http://127.0.0.1:8080/fr/index.html <out-dir> 1280 800
FULL=startseite-en.jpg node shoot.mjs http://127.0.0.1:8080/en/index.html <out-dir> 1280 800
FULL=mitgliedsantrag.jpg node shoot.mjs http://127.0.0.1:8080/mitglied-werden.html <out-dir> 1280 800
FULL=datenschutz.jpg node shoot.mjs http://127.0.0.1:8080/datenschutz.html <out-dir> 1280 800
FULL=veranstaltungen-computer.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltungen.html <out-dir> 1280 800
FULL=veranstaltungen-handy.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltungen.html <out-dir> 390 844 mobile
FULL=veranstaltung-fulda-2027-computer.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltung-evangelisation-fulda-2027.html <out-dir> 1280 800
FULL=veranstaltung-fulda-2027-handy.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltung-evangelisation-fulda-2027.html <out-dir> 390 844 mobile
FULL=veranstaltung-gelsenkirchen-2026-computer.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html <out-dir> 1280 800
FULL=veranstaltung-gelsenkirchen-2026-handy.jpg node shoot.mjs http://127.0.0.1:8080/veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html <out-dir> 390 844 mobile
```
