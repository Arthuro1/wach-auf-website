# WordPress theme „Wach Auf (neues Design)“

A child theme of Flatsome that puts the **new German homepage** into WordPress. Every other page keeps the current
Flatsome look for now. Subpages, events and FR/EN come in later steps.

| Path | What it is |
|---|---|
| `theme/` | Hand-written theme files: `style.css` (theme header plus the CSS from the old `flatsome-child`), `functions.php`, `assets/wordpress.css` |
| `cf7/` | The two Contact Form 7 forms to paste into WordPress (see step 2 below) |
| `build/` | Generated, not in git: `build/wach-auf/` and `build/wach-auf.zip` |

## Build

From the `tools/` folder:

```bash
python -I build_wordpress.py ../wach-auf-redesign ../wordpress
```

`front-page.php` is generated from `wach-auf-redesign/index.html`, so change text there and rebuild, never in the
generated file. The script stops with an error if the draft changes in a way it doesn't expect.

What the build leaves out on purpose (rules from `UEBERGABE.md`):

- **NEW FIRE photos and their block.** Files in a theme folder are public, and the photographers haven't agreed yet.
- **Sample Fulda 2027.** The homepage shows the next real event from The Events Calendar instead. If there's none, it
  shows „Der nächste Termin steht noch nicht fest.“
- **The two czh.de links.** „Christliches Zentrum Hannover“ stays as plain text until their site is clean.
- **HTML comments.** They become PHP comments, so they're not in the page source.
- **Language switch DE | FR | EN.** It comes back once the French and English homepages exist in WordPress.

## Install on the test copy (neu.wach-auf.com)

The person who installs it gets the German step-by-step guide „Anleitung: Neues Design in WordPress installieren“
(a Claude Doc), plus `build/wach-auf.zip`, `cf7/kontakt.txt` and `cf7/newsletter.txt`. In short:

1. **Look first, change nothing.** Upload limit (Medien > Mediendatei hinzufügen), every file of „Flatsome Child“
   (Design > Theme-Datei-Editor), Flatsome > Status > „Overrides“, the four „Scripts“ fields under Flatsome > Advanced,
   „Load Google Fonts from CDN“ and „Enable cookie notice“ in the Customizer, reCAPTCHA/Turnstile under
   Formulare > Integration. Anything that isn't empty or off needs a look before activating: code in the old child
   theme goes into `theme/functions.php`, and a reCAPTCHA or Turnstile handle into `$keep` in
   `wach_auf_front_page_assets_only()`.
2. **Back up** the text from Flatsome > Advanced > „Backup and Import“ while „Flatsome Child“ is active.
3. **Create the two forms.** Under Formulare > Kontaktformulare, open #387 (contact) and #388 (newsletter), click
   „Duplizieren“, name the copies exactly **`Kontakt (neues Design)`** and **`Newsletter (neues Design)`** (the theme
   finds them by title; with two forms of one title, the older one wins), and replace the text in the „Formular“ tab
   (not Flatsome's „Presets“ tab, which opens first). The mail settings carry over.
4. **Upload** `build/wach-auf.zip` under Design > Themes > Theme hinzufügen > Theme hochladen, then **Live-Vorschau**.
   If the file is too big, the message is either about `upload_max_filesize` or just „Der Link, dem du gefolgt bist,
   ist abgelaufen.“; then copy the folder by FTP instead.
5. **Activate.** On first activation the theme copies the Customizer settings of „Flatsome Child“ once.
   To undo, activate „Flatsome Child“ again. If wp-admin itself shows a critical error, rename
   `wp-content/themes/wach-auf/functions.php` by FTP (not the folder), then activate „Flatsome Child“.

Raise `Version` in `theme/style.css` for every build you hand over.

## Check after activating

- [ ] Homepage on a computer and a phone, including the menu button, the map, the video player and the photo-free
      „Gemeinden“ section.
- [ ] Page source (Ctrl+U): no `fonts.googleapis`, `fonts.gstatic`, `kirki-inline-styles` or `custom-css`.
      Dev tools > Network: nothing from Google, YouTube, Instagram or Facebook until you click a video.
- [ ] Contact form and newsletter: a test message arrives. „Einladung schicken“ and „Besuch in … anfragen“ fill in the
      subject. The newsletter field and button share one row.
- [ ] The next event card (TEC `ends_after` now, so a running event counts) shows the right date, title and place.
      „Zu den Tickets“ goes to `<event>#tribe-tickets__tickets-form`.
- [ ] Logged in: the header sits below the admin bar.
- [ ] Other pages (Über uns, Events, Mitglied werden) look as before.

## Not in this step yet

- Membership, legal notice, privacy and events pages in the new design. The footer links go to the existing
  `/mitglied-werden/` and `/datenschutzerklaerung/`. `/impressum/` doesn't exist yet, so that link shows a 404.
- Events Calendar and ticket templates, French and English, the real PayPal link.
