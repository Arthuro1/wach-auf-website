# REVIEW – Teaser „Dieselbe Mission. Neues Design.“ (29.4 s, 1920×1080, 30 fps)

## Creative calls
- Audience: the board (Vorstand). German only, no voiceover, real screenshots only (live wach-auf.com + the draft in `../wach-auf-redesign`).
- Storyline: before/after as **two equal side-by-side windows** ("bisher" / "neu"), both on their own "Über uns" with the shared prayer-circle
  photo and the same facts, line "Dieselbe Mission. Neues Design.". Chosen by the person after the "Aufwachen" idea was dropped because the old
  and new pages show different people and a sweep-away could read as an insult. The old hero slider (with its people) is never shown; the old
  site is not dimmed, greyed or muted.
- Not built: A "Aufwachen" (sleep/wake sweep), C "Ein Satz" (motto word by word) – see `STORYLINES.md`.
- The tour uses the site's own interactions as causes: logo → top, nav "Unsere Geschichte", city chip "Fulda", timeline arrows, video filter
  "Licht in der Stadt", language switch on the phone. Every state shown was captured from the real page in that state (`tools/grab.mjs`).
- End card: logo + motto only, as asked.

## Measured
- `hyperframes check`: lint, runtime, layout, motion, contrast, craft, audio all ok (no `line_unread`, `dead_stretch`, `first_frame_empty`).
- Snapshots looked at: every shot in SPEC.md QA, the scroll motion blur (6.2 s, 13.55 s), hero video playing (8.2 vs 9.6 s),
  the desktop→finale seam (22.8–23.2 s: identical frames), the review sheets incl. phone width.
- Sound: bundled Pixabay-licensed effects only (clicks, whooshes, one pop), placed on visible actions. **No music bed yet** – the HeyGen CLI is
  not installed.
- Render `renders/wach-auf-teaser-neues-design.mp4` (approved from the Studio preview): 29.4 s, 1920×1080, 30 fps, 882 frames, H.264 + AAC,
  18.5 MB. Measured, not heard: onsets at 5.89 / 10.14 / 16.64 / 19.64 s… match the clicks; true peak −9.6 dBTP, no clipping;
  integrated −30.1 LUFS (sparse effects only, silent between them – a music bed would bring it to the −16 to −14 LUFS range).

## Weakest shots / with more time
- Konferenzen (18.5–20.6 s): the timeline arrows page by one card per click; the "previous" arrow keeps its disabled look because it comes from
  the static plate. A capture of the arrow in its enabled state would fix it.
- Geschichte (11.5–13.0 s): a slow pan over a still screenshot; could gain a drawn timeline progress line.
- Phone width: the opening windows are small on a phone screen – fine for a board presentation, not for social.

## Warnings kept on purpose
- `nested_media_start_basis_ambiguous` on `#d-hero-vid`: its `data-start="5.4"` is intentionally local to the desktop scene.

## To add music later
Install the HeyGen CLI, `heygen auth login --oauth` (free allowance; never an API key), then add an `<audio id="music">` in `index.html`
(warm piano + strings, lifting at 6.6 s when the hero appears; 0.4 s fade-in, 1.5 s fade-out) and re-render.
