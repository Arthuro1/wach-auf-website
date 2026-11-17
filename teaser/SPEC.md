# SPEC – Teaser „Dieselbe Mission. Neues Design.“

GOAL:    The board (Vorstand) sees in under 30 s that the new design keeps the same people and mission
         and presents them far more clearly, and wants to approve it. Nobody shown on either site is
         presented as "worse" or "replaced".
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, MP4. German only. No voiceover.
TIME:    29.4 s x 30 = 882 frames. Music: HeyGen catalog bed (warm piano + strings, light drums from
         the hero on); beat grid filled in once the track is chosen.

LOOK:    The site's own system, nothing invented.
         - Grounds: Morgenlicht #F2F4FA (comparison, end card), Nachtblau #161A44 (phone stage).
         - Ink #15183A, muted #565B84. Accent Gold #F6A805 only on: the new site's own buttons (as
           captured), the cursor click ring, the end-card logo.
         - Display: Archivo 850, font-stretch 112%, tracking -0.02em. Bridge line 76 px; labels 30 px 700.
         - Medium: real screenshots of both sites (2x captures for anything shown at or above 1:1),
           the real Fulda 2024 hero video, the real map SVG states. Browser windows: white, radius 14 px,
           34 px title bar #E9EBF7 with three 10 px dots #D6DBEA, shadow 0 24px 60px rgba(21,24,58,.16).
         - No grain, no vignette, no glow.

OBJECTS: browser window (rounded, title bar, real page inside); the old wach-auf.com (header, Über uns
         with the prayer-circle photo, 90 / 7 / 4 stats); the new site (header, hero with video, sections);
         a mouse pointer 64 px tall, white fill, 3 px ink outline, click = gold ring 0->44 px, 0.35 s;
         a phone (iPhone-like slab, 430x900 px screen, 22 px bezel #0D1030, radius 64 px).

MOTION:  enter = power3.out; camera = power2.inOut; scroll = expo.inOut (with 6 px vertical motion blur
         via 3 stacked ghost copies at 10 % opacity during fast scrolls only); exit = power2.in.
         Scroll moves 0.6-0.8 s. Camera pushes 0.8-1.2 s. Cursor travel 0.45-0.6 s, click causes the
         next change on the same frame. Text lands and holds; it never drifts while being read.

SHOTS:
  S1 0.00-5.20  Vergleich. Morgenlicht. Two equal windows (860x484) side by side, label above each:
                "bisher" / "neu". Both show their own "Über uns" and scroll in sync, slowly, down to the
                facts (old: 90 Mitglieder / 7 Gebetshaus / 4 Regionen; new: 2001 in Magdeburg / seit 2013 /
                rund 90 / 4). "Dieselbe Mission." wipes in under the left window at 1.2 s,
                "Neues Design." under the right at 2.4 s; both hold. 3.9-5.2 the camera pushes into the
                right window until it fills the frame (hand-off: new site at 1:1, same scroll position).
                Sound: warm bed already playing (no silence on the old side), soft whoosh on the push.
  S2 5.20-10.0  Hero. Cursor enters, clicks the "Wach Auf" logo (link to #top) at 5.7 -> page scrolls
                up to the hero (5.7-6.4). Fulda 2024 video plays under the real overlay; motto
                "Stärke die Kirche. Verändere das Land." readable 6.4-10.0, slow push 1.00->1.04.
                Music lifts at 6.4.
  S3 10.0-13.2  Geschichte. Cursor clicks "Unsere Geschichte" in the nav -> scroll down to
                "27. Januar 2001 / Wo alles begann"; holds 0.9 s, then pans down the timeline.
  S4 13.2-15.4  Zeugnisse. Continuous scroll down to "Was Menschen bei uns erleben"; punch-in 1.0->1.12
                toward the three reels.
  S5 15.4-18.6  Zellen. Map with eight cities; cursor clicks the "Fulda" chip -> Fulda turns ember on the
                map and the panel "Besuch in Fulda anfragen" opens (real site state).
  S6 18.6-20.6  Konferenzen. The conference timeline 2026 -> 2019 pans horizontally (real cards).
  S7 20.6-23.0  Mediathek. "Videos zum Anschauen"; cursor clicks "Licht in der Stadt" -> grid swaps to that
                topic (real state).
  S8 23.0-26.4  Mobil & Mitmachen. The page shrinks into a phone on Nachtblau (container morph). Phone shows
                the mobile "Mitglied werden" block; taps FR -> EN -> DE switch the page language.
  S9 26.4-29.4  End card. Morgenlicht. The logo grows out of the phone header to centre (lockup 22 % of
                width), motto "Stärke die Kirche. Verändere das Land." wipes in beside it; hold 2.0 s,
                music fades over the last 1.5 s.

BANNED:  dark void with small floating UI; glow, particles, gradients, glass; cream-paper serif look;
         everything centred; everything fading/sliding up; titles that drift; corner labels, HUDs,
         frame borders; three cards in a row; a title over a dimmed screenshot; logo docked in a corner;
         product UI tilted in 3D.
         This film specifically: the old site's hero slider and its people; any dimming, desaturation,
         blur, crossing-out or "silent = bad" treatment of the old site; sleep/wake metaphors;
         one side growing over / pushing away the other in S1; unverified founder quotes shown large;
         any invented UI state.
QA:      0.0 (thumbnail: both windows, both labels readable); 3.0 (both lines readable, panels equal);
         4.6 (mid-push, no tearing); 7.5 (hero motto, video moving); 11.0 (27. Januar 2001 legible);
         17.0 (Fulda highlighted + panel); 22.0 (filter swapped); 24.5 (FR page in phone);
         28.5 (logo + motto, nothing cut off).
