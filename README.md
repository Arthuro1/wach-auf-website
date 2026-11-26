<div align="center">

<img src=".github/readme/hero-desktop.jpg" alt="New wach-auf.com homepage on a computer: the Fulda 2024 conference film behind the motto „Stärke die Kirche. Verändere das Land.“" height="360">
&nbsp;
<img src=".github/readme/hero-phone.jpg" alt="The same homepage on a phone" height="360">

# Wach Auf · new design for wach-auf.com

**Stärke die Kirche. Verändere das Land.**<br>
<sub>Fortifier l’Église. Transformer le pays. · Strengthen the church. Change the nation.</sub>

![Status](https://img.shields.io/badge/status-draft%20in%20review-F6A805?style=flat-square)
![Languages](https://img.shields.io/badge/languages-DE%20%C2%B7%20FR%20%C2%B7%20EN-161A44?style=flat-square)
![Stack](https://img.shields.io/badge/stack-plain%20HTML%20%C2%B7%20CSS%20%C2%B7%20JS-15183A?style=flat-square)
![Tracking](https://img.shields.io/badge/tracking-none-565B84?style=flat-square)

</div>

This is the redesign of the website of **Wach Auf e.V.**, a mission movement of Christians from many nations and
churches that has been praying for Germany since 2001. It's a static prototype of the homepage plus the membership,
legal-notice, privacy and events pages, in German, French and English, with the scripts that build it, a
password-protected review copy for the board and a 30-second teaser video. The live site (WordPress) is unchanged
until the board approves the design.

> [!IMPORTANT]
> **Keep this repository private.** It contains photos whose photographers haven't given permission yet, draft
> legal pages with open placeholders, and internal notes in HTML comments. Don't turn on GitHub Pages: on free
> plans it's always public. Use the [password-protected review copy](staging/README.md) to show the draft to people.

## What's inside

| Folder | What it is |
|---|---|
| [`wach-auf-redesign/`](wach-auf-redesign/) | The draft itself: `index.html`, `mitglied-werden.html`, `impressum.html`, `datenschutz.html`, the four events pages (`veranstaltungen.html` and three `veranstaltung-…`/`anmeldung-…` pages), the same eight pages in [`fr/`](wach-auf-redesign/fr/) and [`en/`](wach-auf-redesign/en/), one `styles.css`, one `script.js` and all media |
| [`tools/`](tools/) | Python scripts that build the subpages, translations, photos, hero film, review copy and handover ZIP |
| [`wordpress/`](wordpress/) | The WordPress child theme of Flatsome with the new German homepage, the Contact Form 7 forms and install steps |
| [`staging/`](staging/) | Config for the review copy: All-Inkl subdomain or Cloudflare Workers + Access |
| [`teaser/`](teaser/) | „Dieselbe Mission. Neues Design.“, a 29.4 s [HyperFrames](https://www.npmjs.com/package/hyperframes) video for the board |

## Run it locally

You need Python 3. From the repository folder:

```bash
python -m http.server 8080 --bind 127.0.0.1 --directory wach-auf-redesign
```

Then open <http://127.0.0.1:8080>. Opening `index.html` by double-click works too, but YouTube embeds then show
error 153. The `wach-auf-website` entry in [`.claude/launch.json`](.claude/launch.json) runs the same server.

## The homepage, top to bottom

| # | Section | Highlights |
|---|---|---|
| 1 | **Hero** | Silent 49 s loop from day 2 and 3 of the Erweckungskonferenz Fulda 2024, its own portrait cut for phones, pause button, stays still with *reduce motion* |
| 2 | **Über uns** | Video „Wer sind wir?“ |
| 3 | **Unsere Geschichte** | From the prayer night on 27 January 2001 in Magdeburg to today, with both founder interviews |
| 4 | **Vision** | Motto, goal, three pillars, theme of the year 2026, Isaiah 6:8 |
| 5 | **Zeugnisse** | Three testimony reels in portrait format |
| 6 | **Erweckungszellen** | Map of Germany with eight cities; each opens a panel to ask for a visit |
| 7 | **Gemeinden** | Five examples of work with local churches, plus the NEW FIRE Essen 2024 photo viewer (arrows, keys, swipe) |
| 8 | **Veranstaltungen** | The next event as a compact card, the latest conference with its video, a small newsletter sign-up and „Alle Veranstaltungen“ (the timeline moved to the events page) |
| 9 | **Mediathek** | 20 YouTube videos in five topics with a filter |
| 10 | **Team · Mitmachen · Kontakt · Instagram** | Leadership team, membership and donations, contact form, six recent Instagram posts |

Where the church examples and the videos come from is documented in
[`UEBERGABE.md`](wach-auf-redesign/UEBERGABE.md#belege).

## Events pages

| Page | What it shows |
|---|---|
| `veranstaltungen.html` | Upcoming events as cards, the latest conference with its video, and the timeline of the conferences 2019–2026 (moved here from the homepage). No month grid: there are only a few events a year |
| `veranstaltung-evangelisation-fulda-2027.html` | **Sample, invented and marked „Beispiel“:** an upcoming event with key facts, a first-party `.ics` file, a plain „Route planen“ link to Google Maps, tickets with steppers and a live total, programme, people and practical info |
| `anmeldung-evangelisation-fulda-2027.html` | **Sample:** the booking step, with names and e-mail per ticket, children, arrival day and payment by Stripe (card, SEPA) or PayPal. Like every form in the draft, it sends nothing |
| `veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html` | A real past event (16–19 April 2026, Kirche 62) with confirmed facts only: „has taken place“, poster, host church, testimony reels, link to the next event |

They are the model for The Events Calendar and Event Tickets in WordPress. The sample pages never go live.

## Design

![Nachtblau](https://img.shields.io/badge/Nachtblau-%23161A44-161A44?style=for-the-badge)
![Gold](https://img.shields.io/badge/Gold%20aus%20dem%20Logo-%23F6A805-F6A805?style=for-the-badge)
![Ember](https://img.shields.io/badge/Ember-%23E8641C-E8641C?style=for-the-badge)
![Morgenlicht](https://img.shields.io/badge/Morgenlicht-%23F2F4FA-F2F4FA?style=for-the-badge)
![Ink](https://img.shields.io/badge/Ink-%2315183A-15183A?style=for-the-badge)
![Mist](https://img.shields.io/badge/Mist-%23565B84-565B84?style=for-the-badge)

The idea is the night sky just before sunrise: deep blue grounds, the gold of the logo for actions, ember for the
active city on the map. Headings are set in **Archivo**, body text in **Source Serif 4**, both served from the
site's own folder (SIL Open Font License, texts in [`media/fonts/`](wach-auf-redesign/media/fonts/)). German speaks
to readers as „du“, French as „vous“. All tokens are at the top of
[`styles.css`](wach-auf-redesign/styles.css).

## Privacy by design

- Nothing goes to Google or Meta when the page loads: fonts, images and the hero film come from the association's
  own server.
- No analytics, advertising or tracking cookies.
- YouTube and Instagram videos load only after a click, with a note that data goes to them first. YouTube plays from
  `youtube-nocookie.com`. „Künftig direkt abspielen“ remembers the choice in the browser only.
- Event pages embed no map: the address is text, and „Route planen“ opens Google Maps in a new tab only when clicked.
  The calendar file comes from the site's own server.
- The privacy policy is new, written in plain language, and covers membership data (religion, Art. 9 GDPR), ticket
  booking (Stripe, PayPal), event photos and the social-media accounts.

## How it's built

```mermaid
flowchart TB
  Q["tools/quellen/<br/>original photos + 4K films"] -->|build_photos.py<br/>build_hero.py| M["media/"]
  DE["index.html<br/>(German original)"] -->|make_subpages.py| SUB["membership, legal notice,<br/>privacy, events pages"]
  T["translations.py<br/>policy2.py"] --> L
  DE --> L["build_languages.py"] --> FREN["fr/ and en/"]
  M & SUB & FREN --> R(["wach-auf-redesign/"])
  R -->|build_staging.py| S["staging/public/<br/>review copy"] -->|check_staging.py| OK{{"locked, noindex,<br/>all pages"}}
  R -->|build_package.py| Z["handover ZIP"]
```

German is the source. After you change the German homepage, a translation or the privacy policy, rebuild the
other pages from the `tools/` folder:

```bash
python make_subpages.py ../wach-auf-redesign
python build_languages.py ../wach-auf-redesign
```

`build_languages.py` also lists any German text left untranslated. The photo and hero scripts need **ffmpeg**, and
the screenshot script `shoot.mjs` needs **Node** and Chrome. All scripts are explained in
[`tools/README.md`](tools/README.md).

## Review copy

Reviewers (board, translators, a lawyer) open a locked copy on their own phone or computer and answer the
checklist `pruefen.html`. „Rückmeldung kopieren“ gives them one summary to send back.

```bash
python -I tools/build_staging.py wach-auf-redesign staging/public --host cloudflare   # or: --host all-inkl
python -I tools/check_staging.py https://<address>
```

Hosting options, the exact order of steps and how to take the copy down are in
[`staging/README.md`](staging/README.md).

## Teaser video

A 29.4-second film for the board, 1920 × 1080, German, no voiceover. It shows the old and the new site side by
side as equals, then takes a tour of the new one using its own interactions (map, timeline, video filter,
language switch on a phone). It's made only from real screenshots and the real hero film.

```bash
cd teaser
npm run dev      # preview in the browser
npm run render   # render the MP4
```

Brief: [`teaser/SPEC.md`](teaser/SPEC.md) · checks and creative calls: [`teaser/REVIEW.md`](teaser/REVIEW.md)

## Road to launch

1. **Look at it**: run it locally or open the review copy.
2. **Fix the live site now**: typos, the consent text in the membership form, the empty „Blogs“ page and the events
   calendar. These don't depend on the new design.
3. **Settle the open points**: board approval, the association's registry details for the legal notice, photo
   permissions, proofreading in French and English, a legal check.
4. **Build it into WordPress** (Flatsome, Contact Form 7, The Events Calendar, Event Tickets), first on a non-public
   test copy.
5. **Check before going live**: forms arrive, nothing loads from Google or Meta, phone and iPhone tested.

The full checklist, in German for the website team, is [`wach-auf-redesign/UEBERGABE.md`](wach-auf-redesign/UEBERGABE.md).

## Credits

- Hero film: highlight videos of the Erweckungskonferenz Fulda 2024 (day 2 and day 3).
- NEW FIRE Essen 2024 photos: Julia Althoff (@julialthoff) and @holgerkayser. Permission still pending, so they stay
  out of anything public.
- Fonts: Archivo and Source Serif 4 under the SIL Open Font License.
- Bible verses in French and English: Louis Segond 1910 and King James Version (public domain).
- Teaser sound effects: Pixabay Content License, see [`teaser/assets/sfx/CREDITS.md`](teaser/assets/sfx/CREDITS.md).
