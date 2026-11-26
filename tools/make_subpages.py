"""Build the German subpages (membership form, legal notice, privacy policy, events overview, event pages and
event registration) from the homepage shell.
Usage: python -I make_subpages.py <site_dir>"""
import re, sys, pathlib, importlib.util

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("policy", HERE / "policy2.py")
policy = importlib.util.module_from_spec(spec); spec.loader.exec_module(policy)

site = pathlib.Path(sys.argv[1])
idx = (site / "index.html").read_text(encoding="utf-8")
HEADER = idx[idx.index('<header class="site-header"'): idx.index("</header>") + len("</header>")]
FOOTER = idx[idx.index('<footer class="site-footer">'): idx.index("</footer>") + len("</footer>")]
HEAD_LINKS = idx[idx.index('  <link rel="icon"'): idx.index('  <!-- Sprachversionen')]
# Video-Player mit Zustimmung: nur auf Seiten mit Videos (ohne ihn öffnet script.js YouTube/Instagram ohne Hinweis)
PLAYER = idx[idx.index('  <!-- Video-Player'): idx.index('</dialog>') + len('</dialog>')]

def shell(block, page):
    block = block.replace('href="#top"', 'href="index.html"')
    block = re.sub(r'href="#', 'href="index.html#', block)
    block = block.replace('class="btn btn--dawn btn--small" href="index.html#mitmachen"', 'class="btn btn--dawn btn--small" href="mitglied-werden.html"')
    block = (block.replace('href="index.html" hreflang="de"', f'href="{page}" hreflang="de"')
                  .replace('href="fr/index.html"', f'href="fr/{page}"')
                  .replace('href="en/index.html"', f'href="en/{page}"'))
    return block

PAGES = {
    "mitglied-werden.html": ("Mitglied werden – Wach Auf e.V.", "Werde Mitglied bei Wach Auf e.V. – der Antrag dauert nur ein paar Minuten.", "mitglied-werden", """
    <section class="page-head">
      <div class="container">
        <h1>Mitglied werden</h1>
        <p class="page-head__lead">Als Mitglied trägst du Wach Auf mit: im Gebet, mit deinen Gaben und mit deinem Beitrag. Fülle den Antrag aus, dann melden wir uns per E-Mail bei dir.</p>
      </div>
    </section>
    <section class="section section--sky">
      <div class="container form-page">
        <div class="form-page__aside">
          <h2>Was Mitglieder tun</h2>
          <ul class="join__list">
            <li><strong>Beten</strong> in einer Erweckungszelle oder dort, wo du lebst.</li>
            <li><strong>Mitmachen</strong> mit deinen Gaben bei Einsätzen und Veranstaltungen.</li>
            <li><strong>Mittragen</strong>, damit die Arbeit in allen vier Regionen weitergeht.</li>
          </ul>
          <p>Fragen zur Mitgliedschaft? Schreib uns an <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>
        </div>
        <!-- Felder wie im bisherigen Contact-Form-7-Formular (gleiche name-Attribute) -->
        <form class="member-form" data-preview-form>
          <fieldset>
            <legend>Persönliche Angaben</legend>
            <div class="fields">
              <div class="field"><label for="m-firstname">Vorname *</label><input id="m-firstname" name="your-firstname" autocomplete="given-name" required></div>
              <div class="field"><label for="m-lastname">Nachname *</label><input id="m-lastname" name="your-lastname" autocomplete="family-name" required></div>
              <div class="field"><label for="m-email">E-Mail-Adresse *</label><input id="m-email" name="your-email" type="email" autocomplete="email" required></div>
              <div class="field"><label for="m-birthday">Geburtstag (Tag und Monat)</label><input id="m-birthday" name="text-547-birthday" placeholder="TT.MM." inputmode="numeric"></div>
            </div>
          </fieldset>
          <fieldset>
            <legend>Anschrift</legend>
            <div class="fields">
              <div class="field field--wide"><label for="m-street">Straße und Hausnummer *</label><input id="m-street" name="text-611-adresse" autocomplete="street-address" required></div>
              <div class="field"><label for="m-zip">PLZ</label><input id="m-zip" name="text-613-adresse-plz" autocomplete="postal-code"></div>
              <div class="field"><label for="m-city">Ort *</label><input id="m-city" name="text-612-adresse-ort" autocomplete="address-level2" required></div>
              <div class="field"><label for="m-state">Bundesland oder Region *</label><input id="m-state" name="text-236-adresse-staat" autocomplete="address-level1" required></div>
              <div class="field"><label for="m-country">Land *</label><input id="m-country" name="text-235-adresse-land" autocomplete="country-name" required></div>
            </div>
          </fieldset>
          <label class="check"><input type="checkbox" name="acceptance-381" required><span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und stimme ihr zu. *</span></label>
          <label class="check"><input type="checkbox" name="acceptance-927"><span>Ich bin einverstanden, dass Wach Auf e.V. mich per E-Mail kontaktiert.</span></label>
          <div class="form-actions">
            <button class="btn btn--ink" type="submit">Antrag absenden</button>
            <p class="form-note" role="status" data-form-status></p>
          </div>
          <p class="required-hint">* Pflichtfeld</p>
        </form>
      </div>
    </section>
"""),
    "impressum.html": ("Impressum – Wach Auf e.V.", "Impressum von Wach Auf e.V.", "impressum", """
    <section class="page-head">
      <div class="container">
        <h1>Impressum</h1>
        <p class="page-head__lead">Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
      </div>
    </section>
    <section class="section section--paper">
      <!-- ENTWURF: gelb markierte Angaben vom Vorstand ergänzen bzw. bestätigen lassen -->
      <div class="container legal">
        <p class="notice">Entwurf: Gelb markierte Angaben fehlen noch oder müssen vom Vorstand bestätigt werden.</p>
        <h2>Anbieter</h2>
        <p>Wach Auf e.V.<br><mark class="todo">Prieskamp 1<br>31275 Lehrte</mark><br>Deutschland</p>
        <h2>Vertreten durch</h2>
        <p>Den Vorstand: Cedric Poutong (1. Vorsitzender) und Leonel Ketcha (2. Vorsitzender).</p>
        <p><mark class="todo">Vertretungsberechtigung laut Satzung prüfen.</mark></p>
        <h2>Kontakt</h2>
        <p>E-Mail: <a href="mailto:info@wach-auf.com">info@wach-auf.com</a></p>
        <h2>Registereintrag</h2>
        <p>Eingetragen im Vereinsregister.<br>Registergericht: <mark class="todo">[Amtsgericht eintragen]</mark><br>Registernummer: <mark class="todo">[VR-Nummer eintragen]</mark></p>
        <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
        <p><mark class="todo">Cedric Poutong, Prieskamp 1, 31275 Lehrte</mark></p>
      </div>
    </section>
"""),
    "datenschutz.html": ("Datenschutzerklärung – Wach Auf e.V.", "Datenschutzerklärung von Wach Auf e.V.", "datenschutzerklaerung", """
    <section class="page-head">
      <div class="container">
        <h1>Datenschutzerklärung</h1>
        <p class="page-head__lead">Wie Wach Auf e.V. mit deinen Daten umgeht.</p>
      </div>
    </section>
    <section class="section section--paper">
      <!-- Neue Datenschutzerklärung (Stand November 2026). Gelb markierte Stellen vom Vorstand bestätigen lassen. -->
      <div class="container legal">
<!--POLICY-START-->
""" + policy.render("de") + """
<!--POLICY-END-->
      </div>
    </section>
"""),
    "veranstaltungen.html": ("Veranstaltungen – Wach Auf e.V.", "Konferenzen, Retraiten und Gebetsabende von Wach Auf e.V.: die nächsten Termine und ein Rückblick auf unsere Konferenzen.", "events", """
    <section class="page-head">
      <div class="container">
        <h1>Veranstaltungen</h1>
        <p class="page-head__lead">Konferenzen, Retraiten und Gebetsabende – hier findest du, was als Nächstes ansteht und was zuletzt war.</p>
      </div>
    </section>

    <!-- NÄCHSTE TERMINE: in WordPress die kommenden Veranstaltungen aus The Events Calendar, je eine Karte.
         Keine Monatsansicht: Wach Auf hat nur wenige Termine im Jahr. -->
    <section class="section section--paper" aria-labelledby="next-title">
      <div class="container">
        <div class="section-head">
          <h2 id="next-title">Nächste Termine</h2>
        </div>
        <!-- BEISPIEL (erfunden), siehe veranstaltung-evangelisation-fulda-2027.html -->
        <article class="event-card event-card--media">
          <div class="event-card__media">
            <img src="media/lobpreis-gemeinsam.jpg" alt="" loading="lazy" width="1600" height="1066">
          </div>
          <div>
            <p class="event-card__when"><span>8.–11. Juli 2027</span><span class="sample-tag">Beispiel</span></p>
            <h3>Evangelisation, Fulda</h3>
            <p class="event-card__theme">„Hier bin ich – sende mich!“</p>
            <p class="event-card__place">Gloria International Ministries, Fulda</p>
            <div class="event-card__actions">
              <a class="btn btn--dawn btn--small" href="veranstaltung-evangelisation-fulda-2027.html#tickets">Zu den Tickets</a>
              <a href="veranstaltung-evangelisation-fulda-2027.html">Programm und Infos</a>
            </div>
          </div>
        </article>
        <!-- LEERE LISTE: Nur wenn The Events Calendar keine kommende Veranstaltung liefert, statt der Karten diesen
             Hinweis zeigen – sonst nie. Aussehen auf hellem Grund ist in styles.css vorbereitet.
        <div class="empty">
          <p class="empty__title">Der nächste Termin steht noch nicht fest.</p>
          <p>Trag dich in den Newsletter ein, dann erfährst du als Erstes davon.</p>
          <form class="inline-form" data-preview-form>
            <label class="sr-only" for="nl-email">E-Mail-Adresse</label>
            <input id="nl-email" type="email" name="email" placeholder="deine@email.de" autocomplete="email" required>
            <button class="btn btn--dawn" type="submit">Newsletter abonnieren</button>
            <p class="form-note" role="status" data-form-status></p>
          </form>
        </div>
        -->
      </div>
    </section>

    <!-- VERGANGENE VERANSTALTUNGEN: die letzte Konferenz mit Aufnahme und die Zeitleiste (von der Startseite hierher
         verschoben, Einträge unverändert; April 2026 verlinkt jetzt seine eigene Seite). -->
    <section class="section section--night" aria-labelledby="past-title">
      <div class="container">
        <div class="section-head">
          <h2 id="past-title">Vergangene Veranstaltungen</h2>
          <p>Die letzte Konferenz zum Nachschauen und ein Rückblick bis 2019.</p>
        </div>

        <article class="latest">
          <button class="video-card video-card--dark" type="button" data-video="youtube:-Od40RTJHvI" data-title="Plenum 1 mit Marco – Gebetskonferenz 2026">
            <span class="video-card__thumb">
              <img src="media/yt--Od40RTJHvI.jpg" alt="" loading="lazy" width="1280" height="720">
              <span class="video-card__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
              <span class="video-card__time">1:02:35</span>
            </span>
            <span class="sr-only">Plenum 1 ansehen</span>
          </button>
          <div class="latest__text">
            <p class="latest__when">Zuletzt: 1.–4. Oktober 2026, Gelsenkirchen</p>
            <h3>Gebetskonferenz „Gebet als Vorbereitung für die Mission“</h3>
            <p>Verpasst? Das erste Plenum mit Marco kannst du hier in voller Länge ansehen.</p>
          </div>
        </article>

        <div class="timeline">
          <div class="timeline__head">
            <h3>Rückblick auf unsere Konferenzen</h3>
            <div class="timeline__nav">
              <button class="round-btn" type="button" aria-label="Zurück" data-tl-prev hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
              <button class="round-btn" type="button" aria-label="Weiter" data-tl-next hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
            </div>
          </div>
          <ol class="timeline__list" data-tl-list>
            <li class="tl">
              <p class="tl__date">Oktober 2026</p>
              <div class="tl__card">
                <img src="media/insta-gelsenkirchen-herbst-2026.jpg" alt="" loading="lazy" width="1080" height="1080">
                <h4>Gebetskonferenz, Gelsenkirchen</h4>
                <p>„Gebet als Vorbereitung für die Mission“</p>
                <button class="tl__link" type="button" data-video="youtube:-Od40RTJHvI" data-title="Plenum 1 mit Marco – Gebetskonferenz 2026">Plenum 1 ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">2026</p>
              <div class="tl__card">
                <img src="media/insta-bonn-2026.jpg" alt="" loading="lazy" width="848" height="1131">
                <h4>Regionale Retraite NRW, Bonn</h4>
                <p>„<span lang="fr">Que ta lumière brille et soit vue de tous</span>“</p>
                <a class="tl__link" href="https://www.instagram.com/p/DYe3MOJIyAN/" target="_blank" rel="noopener">Beitrag auf Instagram</a>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">April 2026</p>
              <div class="tl__card">
                <img src="media/insta-termin-april-2026.jpg" alt="" loading="lazy" width="933" height="1161">
                <h4>Erweckungskonferenz, Gelsenkirchen</h4>
                <p>16.–19. April in der Kirche 62</p>
                <a class="tl__link" href="veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html">Mehr zur Konferenz</a>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">Juni 2025</p>
              <div class="tl__card">
                <img src="media/konferenz-2025-nrw.jpg" alt="" loading="lazy" width="640" height="636">
                <h4>Regionale Retraite NRW, Gelsenkirchen</h4>
                <p>„<span lang="fr">L’équilibre dans le service</span>“</p>
                <button class="tl__link" type="button" data-video="instagram:DK_fSJsIZjz" data-title="Regionalkonferenz NRW 2025 – Highlights">Highlights ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">2025</p>
              <div class="tl__card">
                <img src="media/yt-ErOewM3Jh-0.jpg" alt="" loading="lazy" width="1280" height="720">
                <h4>Erweckungskonferenz, Fulda</h4>
                <p>„Feurig für sein Werk“</p>
                <button class="tl__link" type="button" data-video="youtube:ErOewM3Jh-0" data-title="Einladung: Feurig für sein Werk – Fulda 2025">Einladungsvideo ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">Oktober 2024</p>
              <div class="tl__card">
                <img src="media/konferenz-2024-fulda.jpg" alt="" loading="lazy" width="960" height="542">
                <h4>Erweckungskonferenz, Fulda</h4>
                <p>„Sein Volk wird zusammengeführt“</p>
                <button class="tl__link" type="button" data-video="instagram:DBHhS9Tul10" data-title="Erweckungskonferenz Fulda 2024 – Tag 3">Tag 3 ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">November 2023</p>
              <div class="tl__card">
                <img src="media/yt-faMLyx-jafA.jpg" alt="" loading="lazy" width="1280" height="720">
                <h4>Erweckungskonferenz, Gelsenkirchen</h4>
                <p>„On Fire“</p>
                <button class="tl__link" type="button" data-video="youtube:faMLyx-jafA" data-title="On Fire – Gelsenkirchen 2023">Trailer ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">2023</p>
              <div class="tl__card">
                <img src="media/yt-tZNzoA2GzwQ.jpg" alt="" loading="lazy" width="1280" height="720">
                <h4>Erweckungskonferenz, Fulda</h4>
                <p>„Wonach Gott sucht“, Teil 2</p>
                <button class="tl__link" type="button" data-video="youtube:tZNzoA2GzwQ" data-title="Wonach Gott sucht, Teil 2 – Rückblick">Rückblick ansehen</button>
              </div>
            </li>
            <li class="tl">
              <p class="tl__date">2019</p>
              <div class="tl__card">
                <img src="media/yt-RTTmNHuP-LI.jpg" alt="" loading="lazy" width="1280" height="720">
                <h4>Erweckungskonferenz, Fulda</h4>
                <p>„Was hast du da in deiner Hand?“</p>
                <button class="tl__link" type="button" data-video="youtube:RTTmNHuP-LI" data-title="Erweckungskonferenz Fulda 2019 – Rückblick">Rückblick ansehen</button>
              </div>
            </li>
          </ol>
        </div>
      </div>
    </section>
"""),
    "veranstaltung-evangelisation-fulda-2027.html": ("Evangelisation Fulda 2027 (Beispiel) – Wach Auf e.V.", "Beispielseite: Evangelisation Fulda 2027 vom 8. bis 11. Juli 2027 – Programm, Mitwirkende, Tickets und Anmeldung.", "events/evangelisation-fulda-2027", """
    <!-- BEISPIEL – ERFUNDENE VERANSTALTUNG. Sie zeigt, wie eine kommende Veranstaltung aussieht; nicht nach WordPress
         übernehmen. Abgeleitet vom Testeintrag „Wach auf – Evangelisation summer 2026“ auf neu.wach-auf.com.
         Vom Websiteverantwortlichen vorgegeben: Ort (Gloria International Ministries, Dieselstraße 12 A, 36041 Fulda),
         Beispieltermin 8.–11. Juli 2027, Preise (Normalpreis 45,00 €, ermäßigt 35,00 €), das Leitungsteam von der
         Startseite als Mitwirkende, Sprachen Deutsch und Französisch mit Übersetzung, Kinder von 8 bis 14 Jahren.
         Erfunden: Thema, Beginn und Ende, Programm, wer was übernimmt, Beschreibung und die Hinweise unter „Gut zu wissen“.
         Bewusst ohne Telefonnummer des Veranstaltungsorts. „Route planen“ ist ein normaler Link: Google Maps lädt erst
         nach dem Klick, in einem neuen Tab. Die Kalenderdatei liegt auf dem eigenen Server (media/…ics). -->
    <section class="page-head">
      <div class="container">
        <a class="back-link" href="veranstaltungen.html"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>Alle Veranstaltungen</a>
        <div class="page-head__title">
          <h1>Evangelisation Fulda 2027</h1>
          <span class="sample-tag">Beispiel</span>
        </div>
        <p class="page-head__lead">8.–11.&nbsp;Juli&nbsp;2027 · Gloria International Ministries, Fulda</p>
        <dl class="facts">
          <div><dt>Beginn</dt><dd>Donnerstag, 17:30&nbsp;Uhr</dd></div>
          <div><dt>Ende</dt><dd>Sonntag, gegen 13:30&nbsp;Uhr</dd></div>
          <div><dt>Adresse</dt><dd>Dieselstraße 12&nbsp;A, 36041&nbsp;Fulda</dd></div>
          <div><dt>Sprachen</dt><dd>Deutsch und Französisch, mit Übersetzung</dd></div>
        </dl>
        <!-- Nur am Handy und Tablet: dort stehen die Tickets erst unter dem Kopfband -->
        <a class="btn btn--dawn event-tickets-link" href="#tickets">Zu den Tickets</a>
        <div class="event-actions">
          <a href="media/evangelisation-fulda-2027.ics" download>In den Kalender (.ics-Datei)</a>
          <a href="https://www.google.com/maps/dir/?api=1&amp;destination=Dieselstra%C3%9Fe+12A%2C+36041+Fulda" target="_blank" rel="noopener noreferrer">Route planen (Google Maps)</a>
        </div>
      </div>
    </section>

    <section class="section section--paper section--snug">
      <div class="container event-main">
        <!-- Tickets: Event Tickets / Tickets Commerce. Ohne JavaScript bleiben die Zahlenfelder; „Weiter zur Anmeldung“
             öffnet die Anmeldung mit der Anzahl in der Adresse (?normal=…&ermaessigt=…). -->
        <div class="join__panel join__panel--dawn tickets" id="tickets">
          <h2>Tickets</h2>
          <p>Der Preis gilt pro Person für alle vier Tage.</p>
          <form action="anmeldung-evangelisation-fulda-2027.html" method="get" data-tickets>
            <fieldset>
              <legend class="sr-only">Anzahl der Tickets</legend>
              <div class="ticket">
                <label for="t-normal"><span>Normalpreis</span> <span class="ticket__price">45,00 €</span></label>
                <div class="stepper">
                  <button class="stepper__btn" type="button" aria-label="Normalpreis: ein Ticket weniger" data-step="-1" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg></button>
                  <input id="t-normal" type="number" name="normal" value="1" min="0" max="10" step="1" inputmode="numeric" data-price="45">
                  <button class="stepper__btn" type="button" aria-label="Normalpreis: ein Ticket mehr" data-step="1" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5v14"/></svg></button>
                </div>
              </div>
              <div class="ticket">
                <div>
                  <label for="t-reduced"><span>Ermäßigt</span> <span class="ticket__price">35,00 €</span></label>
                  <p class="ticket__note" id="t-reduced-note">für Schüler, Studierende und Azubis</p>
                </div>
                <div class="stepper">
                  <button class="stepper__btn" type="button" aria-label="Ermäßigt: ein Ticket weniger" data-step="-1" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg></button>
                  <input id="t-reduced" type="number" name="ermaessigt" value="0" min="0" max="10" step="1" inputmode="numeric" data-price="35" aria-describedby="t-reduced-note">
                  <button class="stepper__btn" type="button" aria-label="Ermäßigt: ein Ticket mehr" data-step="1" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5v14"/></svg></button>
                </div>
              </div>
            </fieldset>
            <p class="tickets__total" aria-live="polite" data-ticket-total hidden></p>
            <button class="btn btn--ink" type="submit">Weiter zur Anmeldung</button>
            <p class="form-note" role="status" data-ticket-status></p>
          </form>
        </div>

        <div class="event-about">
          <p class="partner__kind">Thema</p>
          <h2>„Hier bin ich – sende mich!“</h2>
          <p>Vier Tage lang tragen wir das Evangelium gemeinsam auf die Straßen von Fulda. Vormittags rüsten uns Bibelarbeiten und Workshops für Gespräche über den Glauben aus, nachmittags sind wir in kleinen Teams in der Innenstadt unterwegs, und abends feiern wir Gottesdienst mit Lobpreis und Predigt.</p>
          <p>Du brauchst keine Erfahrung im Evangelisieren. Komm, wie du bist – allein, mit Freunden oder mit deiner ganzen Gemeinde. Christen aus vielen Nationen und Gemeinden sind dabei.</p>
          <figure>
            <img src="media/lobpreis-gemeinsam.jpg" alt="Lobpreisteam auf einer Bühne, auf der Leinwand der deutsche Liedtext „Alle Ehre, König Jesus“" loading="lazy" width="1600" height="1066">
            <figcaption>Lobpreis auf Deutsch – mit Christen aus vielen Nationen.</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="section section--sky" aria-labelledby="programme-title">
      <div class="container">
        <div class="section-head">
          <h2 id="programme-title">Programm</h2>
        </div>
        <ol class="info-grid">
          <li class="info-card">
            <h3>Donnerstag, 8. Juli</h3>
            <ol class="programme">
              <li><time datetime="2027-07-08T17:30">17:30</time><span>Ankommen und Abendessen</span></li>
              <li><time datetime="2027-07-08T19:00">19:00</time><span>Eröffnungsabend mit Lobpreis und Predigt<span class="programme__who">Cedric Poutong</span></span></li>
            </ol>
          </li>
          <li class="info-card">
            <h3>Freitag, 9. Juli</h3>
            <ol class="programme">
              <li><time datetime="2027-07-09T09:30">9:30</time><span>Gebet und Bibelarbeit<span class="programme__who">Stéphane Tchangang</span></span></li>
              <li><time datetime="2027-07-09T11:00">11:00</time><span>Workshop: Vom Glauben erzählen<span class="programme__who">Thierry Wouanang Yota</span></span></li>
              <li><time datetime="2027-07-09T14:30">14:30</time><span>In Teams unterwegs in der Innenstadt<span class="programme__who">Leitung: Cedric Poutong</span></span></li>
              <li><time datetime="2027-07-09T19:30">19:30</time><span>Abendgottesdienst<span class="programme__who">Leonel Ketcha</span></span></li>
            </ol>
          </li>
          <li class="info-card">
            <h3>Samstag, 10. Juli</h3>
            <ol class="programme">
              <li><time datetime="2027-07-10T09:30">9:30</time><span>Gebet und Bibelarbeit<span class="programme__who">Stéphane Tchangang</span></span></li>
              <li><time datetime="2027-07-10T11:00">11:00</time><span>Workshop: Für die eigene Stadt beten<span class="programme__who">Ulrich Quentin Tchoudji</span></span></li>
              <li><time datetime="2027-07-10T14:30">14:30</time><span>Einsatz in der Innenstadt mit Liedern, Pantomime und Gesprächen</span></li>
              <li><time datetime="2027-07-10T19:30">19:30</time><span>Lobpreisabend mit Zeugnissen<span class="programme__who">Lobpreisteam von Wach Auf</span></span></li>
            </ol>
          </li>
          <li class="info-card">
            <h3>Sonntag, 11. Juli</h3>
            <ol class="programme">
              <li><time datetime="2027-07-11T10:00">10:00</time><span>Abschluss&shy;gottesdienst mit Sendung<span class="programme__who">Stéphane Tchangang</span></span></li>
              <li><time datetime="2027-07-11T12:30">12:30</time><span>Mittagessen und Abschied</span></li>
            </ol>
          </li>
        </ol>
      </div>
    </section>

    <!-- Mitwirkende: das Leitungsteam mit den Fotos von der Startseite (Wahl des Websiteverantwortlichen);
         welche Programmpunkte sie übernehmen, ist erfunden. -->
    <section class="section section--paper" aria-labelledby="people-title">
      <div class="container">
        <div class="section-head">
          <h2 id="people-title">Mit dabei</h2>
          <p>Predigten, Bibelarbeiten und Workshops gestaltet das Leitungsteam von Wach Auf, die Musik unser Lobpreisteam.</p>
        </div>
        <ul class="team team--six">
          <li class="person">
            <div class="person__photo"><img src="https://wach-auf.com/wp-content/uploads/2025/12/Cedric-760x1009-1.jpg" alt="Porträt von Cedric Poutong" loading="lazy" width="760" height="1009"></div>
            <h3>Cedric Poutong</h3>
            <p class="person__role">1. Vorsitzender</p>
          </li>
          <li class="person">
            <div class="person__photo"><img src="https://wach-auf.com/wp-content/uploads/2025/12/Lionel-760x760-1.jpg" alt="Porträt von Leonel Ketcha" loading="lazy" width="760" height="760"></div>
            <h3>Leonel Ketcha</h3>
            <p class="person__role">2. Vorsitzender</p>
          </li>
          <li class="person">
            <div class="person__photo"><img src="https://wach-auf.com/wp-content/uploads/2025/12/Thierry-760x916-1.jpg" alt="Porträt von Thierry Wouanang Yota" loading="lazy" width="760" height="916"></div>
            <h3>Thierry Wouanang Yota</h3>
            <p class="person__role">Schriftführer</p>
          </li>
          <li class="person">
            <div class="person__photo"><img src="https://wach-auf.com/wp-content/uploads/2025/12/Ulrich-760x633-1.jpg" alt="Porträt von Ulrich Quentin Tchoudji" loading="lazy" width="760" height="633"></div>
            <h3>Ulrich Quentin Tchoudji</h3>
            <p class="person__role">Schatzmeister</p>
          </li>
          <li class="person">
            <div class="person__photo"><img src="media/team-stephane.jpg" alt="Porträt von Stéphane Tchangang" loading="lazy" width="480" height="600"></div>
            <h3>Stéphane Tchangang</h3>
            <p class="person__role">Berater für interkulturelle Fragen</p>
          </li>
          <li class="person">
            <div class="person__photo person__photo--icon"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M18 35V11l22-5v24"/><circle cx="13" cy="35" r="5"/><circle cx="35" cy="30" r="5"/></svg></div>
            <h3>Lobpreisteam von Wach Auf</h3>
            <p class="person__role">Lobpreis an allen Abenden</p>
          </li>
        </ul>
      </div>
    </section>

    <section class="section section--sky" aria-labelledby="info-title">
      <div class="container">
        <div class="section-head">
          <h2 id="info-title">Gut zu wissen</h2>
        </div>
        <ul class="info-grid">
          <li class="info-card">
            <h3>Anreise</h3>
            <p>Mit der Bahn bis Fulda, vom Bahnhof weiter mit Bus oder Taxi. Mit dem Auto: Parkplätze gibt es am Gebäude.</p>
          </li>
          <li class="info-card">
            <h3>Übernachtung</h3>
            <p>Die Übernachtung ist nicht im Ticket enthalten. Suchst du einen Schlafplatz bei Geschwistern aus der Region? Schreib uns an <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>
          </li>
          <li class="info-card">
            <h3>Verpflegung</h3>
            <p>Mittag- und Abendessen von Donnerstagabend bis Sonntagmittag sind im Ticket enthalten.</p>
          </li>
          <li class="info-card">
            <h3>Kinder von 8 bis 14 Jahren</h3>
            <p>Während der Bibelarbeiten und Gottesdienste gibt es ein eigenes Kinderprogramm. Kinder sind kostenlos dabei; gib bei der Anmeldung an, wie viele mitkommen. Jüngere Kinder bleiben bei ihren Eltern.</p>
          </li>
        </ul>
      </div>
    </section>
"""),
    "anmeldung-evangelisation-fulda-2027.html": ("Anmeldung: Evangelisation Fulda 2027 (Beispiel) – Wach Auf e.V.", "Beispielseite: Anmeldung zur Evangelisation Fulda 2027.", "anmeldung", """
    <!-- BEISPIEL – Anmeldung zur erfundenen Evangelisation Fulda 2027 (siehe veranstaltung-evangelisation-fulda-2027.html).
         In WordPress übernehmen Event Tickets Plus (Name und E-Mail je Ticket, Zusatzfelder) und Tickets Commerce
         (Kasse mit Stripe und PayPal) diesen Schritt. Die Anzahl kommt aus der Adresse (?normal=…&ermaessigt=…,
         ganze Zahlen 0–10); ohne JavaScript gilt 1 Ticket zum Normalpreis. Das Formular schickt im Entwurf nichts ab. -->
    <section class="page-head">
      <div class="container">
        <a class="back-link" href="veranstaltung-evangelisation-fulda-2027.html"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>Zurück zur Veranstaltung</a>
        <div class="page-head__title">
          <h1>Anmeldung</h1>
          <span class="sample-tag">Beispiel</span>
        </div>
        <p class="page-head__lead">Evangelisation Fulda 2027 · 8.–11.&nbsp;Juli&nbsp;2027</p>
      </div>
    </section>

    <section class="section section--sky section--snug">
      <div class="container form-page">
        <div class="form-page__aside">
          <div class="summary">
            <h2>Deine Auswahl</h2>
            <p class="summary__event"><span>Evangelisation, Fulda</span><span class="sample-tag">Beispiel</span></p>
            <p class="summary__when">8.–11. Juli 2027 · Gloria International Ministries</p>
            <dl class="summary__list">
              <div data-summary-row="normal" data-price="45"><dt>Normalpreis</dt><dd><span data-summary-qty>1</span> × 45,00 €</dd></div>
              <div data-summary-row="ermaessigt" data-price="35" hidden><dt>Ermäßigt</dt><dd><span data-summary-qty>0</span> × 35,00 €</dd></div>
            </dl>
            <p class="summary__total"><span>Summe</span> <span data-summary-total>45,00 €</span></p>
            <a class="text-link" href="veranstaltung-evangelisation-fulda-2027.html#tickets" data-change-qty>Anzahl ändern</a>
          </div>
        </div>
        <form class="member-form" method="post" data-preview-form>
          <input type="hidden" name="normal" value="1" data-booking-qty="normal">
          <input type="hidden" name="ermaessigt" value="0" data-booking-qty="ermaessigt">
          <div data-attendees>
            <fieldset data-attendee>
              <legend>Ticket 1 · Normalpreis</legend>
              <div class="fields">
                <div class="field"><label for="b-1-firstname">Vorname *</label><input id="b-1-firstname" name="ticket-1-firstname" autocomplete="given-name" required></div>
                <div class="field"><label for="b-1-lastname">Nachname *</label><input id="b-1-lastname" name="ticket-1-lastname" autocomplete="family-name" required></div>
                <div class="field field--wide"><label for="b-1-email">E-Mail-Adresse *</label><input id="b-1-email" name="ticket-1-email" type="email" autocomplete="email" required></div>
              </div>
            </fieldset>
          </div>
          <!-- In Event Tickets Plus sind Zusatzfelder pro Ticket angelegt; hier einmal pro Anmeldung. Beim Einbau entscheiden. -->
          <fieldset>
            <legend>Kinder und Anreise</legend>
            <div class="fields">
              <div class="field field--wide">
                <label for="b-children">Wie viele Kinder (8–14 Jahre) kommen mit?</label>
                <input id="b-children" name="children" type="number" value="0" min="0" max="10" step="1" inputmode="numeric" aria-describedby="b-children-hint">
                <p class="field__hint" id="b-children-hint">Kinder sind kostenlos dabei.</p>
              </div>
              <div class="field field--wide">
                <label for="b-arrival">Ab wann bist du dabei?</label>
                <select id="b-arrival" name="arrival">
                  <option>Donnerstag, 8. Juli 2027</option>
                  <option>Freitag, 9. Juli 2027</option>
                  <option>Samstag, 10. Juli 2027</option>
                </select>
              </div>
            </div>
          </fieldset>
          <fieldset>
            <legend>Bezahlung *</legend>
            <div class="pay-options">
              <label class="pay-option"><input type="radio" name="payment" value="stripe" required><span>Karte oder SEPA-Lastschrift (über Stripe)</span></label>
              <label class="pay-option"><input type="radio" name="payment" value="paypal" required><span>PayPal</span></label>
            </div>
            <p class="field__hint">Deine Zahlungsdaten gibst du im nächsten Schritt bei Stripe oder PayPal ein.</p>
          </fieldset>
          <label class="check"><input type="checkbox" name="acceptance-privacy" required><span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und stimme ihr zu. *</span></label>
          <div class="form-actions">
            <p class="booking-total">Zu zahlen: <span data-booking-total>45,00 €</span></p>
            <!-- Knopftext nach § 312j BGB („zahlungspflichtig …“); vom Juristen bestätigen lassen -->
            <button class="btn btn--ink" type="submit">Zahlungspflichtig buchen</button>
            <p class="form-note" role="status" data-form-status></p>
          </div>
          <p class="required-hint">* Pflichtfeld</p>
        </form>
      </div>
    </section>
"""),
    "veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html": ("Erweckungskonferenz Gelsenkirchen 2026 – Wach Auf e.V.", "Rückblick auf die Erweckungskonferenz von Wach Auf vom 16. bis 19. April 2026 in der Kirche 62 in Gelsenkirchen.", "events/erweckungskonferenz-gelsenkirchen-2026", """
    <!-- ECHTE VERANSTALTUNG, nur belegte Angaben: kein Programm, keine Referenten, keine Preise, keine Zitate.
         Datum, Art und Ort: Instagram @wach_auf_e.v, Beitrag „Save the date“ (instagram.com/p/DUBxO7BCCE8/, Plakat
         media/insta-termin-april-2026.jpg: Erweckungskonferenz, 16.–19. April 2026, Wanner Str. 153, 45888 Gelsenkirchen)
         und Ankündigung „Kirche 62 in Gelsenkirchen öffnet uns ihre Tür vom 16. bis zum 19. April 2026“.
         Gastgeberin Kirche 62: Karte unter index.html#gemeinden, Belege in UEBERGABE.md.
         Beschreibung: Text aus dem Veranstaltungseintrag auf der Testkopie neu.wach-auf.com, vom Websiteverantwortlichen
         vorgegeben; Grammatik korrigiert („Wir sind dazu berufen“, „näherzubringen“), letzter Satz in der Vergangenheit.
         Stimmen danach: die Reels von Joel und Vulon (April 2026) wie auf der Startseite unter #zeugnisse. -->
    <section class="page-head">
      <div class="container">
        <a class="back-link" href="veranstaltungen.html"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>Alle Veranstaltungen</a>
        <h1>Erweckungs&shy;konferenz Gelsenkirchen 2026</h1>
        <p class="page-head__lead">16.–19.&nbsp;April&nbsp;2026 · Kirche 62, Gelsenkirchen</p>
        <p class="event-status">Diese Veranstaltung hat stattgefunden.</p>
        <dl class="facts">
          <div><dt>Adresse</dt><dd>Wanner Str. 153, 45888&nbsp;Gelsenkirchen</dd></div>
          <div><dt>Veranstalter</dt><dd>Wach Auf e.V.</dd></div>
        </dl>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="about-title">
      <div class="container event-past">
        <div class="event-about">
          <h2 id="about-title">Worum es ging</h2>
          <p>Der Herr Jesus hat uns die Frohe Botschaft anvertraut. Es ist uns ein Vorrecht, sie an die Menschen um uns herum weiterzugeben. Wir sind dazu berufen, unseren Angehörigen, Kollegen, Freunden, Nachbarn und allen Menschen die Frohe Botschaft des Lebens näherzubringen.</p>
          <p>Vom 16. bis zum 19. April 2026 haben wir uns mit der Frage auseinandergesetzt, wie wir im Alltag das Evangelium erfolgreich weitergeben können.</p>
          <div class="partner">
            <p class="partner__kind">Gastgeberin</p>
            <h3>Kirche 62, Gelsenkirchen</h3>
            <p>Die evangelische Freikirche im Mülheimer Verband hat uns für diese Konferenz ihre Türen geöffnet – und im Oktober 2026 noch einmal für die Gebetskonferenz.</p>
            <div class="partner__links">
              <a href="https://kirche62.de/" target="_blank" rel="noopener">kirche62.de</a>
              <a href="index.html#gemeinden">Gemeinsam mit Gemeinden vor Ort</a>
            </div>
          </div>
        </div>
        <figure class="event-poster">
          <img src="media/insta-termin-april-2026.jpg" alt="Plakat „Unsere nächste Konferenz“: Erweckungskonferenz, Save the Date, 16.–19. April 2026, Wanner Str. 153, 45888 Gelsenkirchen, mehr Infos unter info@wach-auf.com. Im Bild gehen zwei Menschen mit Rucksäcken auf ein leuchtendes Kreuz zu; davor liegen eine Bibel, ein Handy mit Stadtplan und ein Megafon." loading="lazy" width="933" height="1161">
        </figure>
      </div>
    </section>

    <section class="section section--sky" aria-labelledby="after-title">
      <div class="container stories">
        <div class="stories__text">
          <h2 id="after-title">Stimmen danach</h2>
          <p>Nach der Konferenz haben Geschwister erzählt, was Gott in ihrem Leben bewegt hat.</p>
          <a class="text-link" href="https://www.instagram.com/wach_auf_e.v/" target="_blank" rel="noopener">Mehr Stimmen auf Instagram</a>
        </div>
        <ul class="stories__list stories__list--pair">
          <li>
            <button class="story" type="button" data-video="instagram:DXr79CViNjw" data-title="Joel erzählt von seiner Erfahrung">
              <img src="media/zeugnis-joel.jpg" alt="" loading="lazy" width="640" height="1136">
              <span class="story__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
              <span class="story__text"><strong>Joel</strong> erzählt von seiner Erfahrung<small>April 2026</small></span>
            </button>
          </li>
          <li>
            <button class="story" type="button" data-video="instagram:DXmucLMCIJv" data-title="Vulon, eine Woche nach der Erweckungskonferenz">
              <img src="media/zeugnis-vulon.jpg" alt="" loading="lazy" width="640" height="1136">
              <span class="story__play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
              <span class="story__text"><strong>Vulon</strong>, eine Woche nach der Erweckungskonferenz<small>April 2026</small></span>
            </button>
          </li>
        </ul>
      </div>
    </section>

    <section class="section section--night" aria-labelledby="next-title">
      <div class="container">
        <div class="section-head">
          <h2 id="next-title">Sei beim nächsten Mal dabei</h2>
        </div>
        <div class="events">
          <!-- BEISPIEL (erfunden), siehe veranstaltung-evangelisation-fulda-2027.html -->
          <article class="event-card">
            <p class="event-card__when"><span>Als Nächstes: 8.–11. Juli 2027</span><span class="sample-tag">Beispiel</span></p>
            <h3>Evangelisation, Fulda</h3>
            <p class="event-card__theme">„Hier bin ich – sende mich!“</p>
            <p class="event-card__place">Gloria International Ministries, Fulda</p>
            <div class="event-card__actions">
              <a class="btn btn--dawn btn--small" href="veranstaltung-evangelisation-fulda-2027.html#tickets">Zu den Tickets</a>
              <a href="veranstaltung-evangelisation-fulda-2027.html">Programm und Infos</a>
            </div>
          </article>
          <div class="signup">
            <p class="signup__title">Keine Veranstaltung verpassen</p>
            <p>Trag dich in den Newsletter ein, dann erfährst du als Erstes von neuen Terminen.</p>
            <form class="inline-form" data-preview-form>
              <label class="sr-only" for="nl-email">E-Mail-Adresse</label>
              <input id="nl-email" type="email" name="email" placeholder="deine@email.de" autocomplete="email" required>
              <button class="btn btn--dawn" type="submit">Newsletter abonnieren</button>
              <p class="form-note" role="status" data-form-status></p>
            </form>
          </div>
        </div>
      </div>
    </section>
"""),
}

for page, (title, desc, slug, main) in PAGES.items():
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="https://wach-auf.com/{"" if l == "de" else l + "/"}{slug}/">' for l in ("de", "fr", "en"))
    html = f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
{HEAD_LINKS}  <!-- Sprachversionen (Adressen für die spätere WordPress-Seite) -->
{alts}
</head>
<body>
  <a class="skip-link" href="#main">Zum Inhalt springen</a>

  {shell(HEADER, page)}

  <main id="main">{main}  </main>

  {shell(FOOTER, page)}
{chr(10) + PLAYER + chr(10) if 'data-video=' in main else ''}
  <script src="script.js"></script>
</body>
</html>
"""
    (site / page).write_text(html, encoding="utf-8")
    print("written", page)
