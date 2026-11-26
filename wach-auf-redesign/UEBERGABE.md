# Neues Design für wach-auf.com – Übergabe an die Website-Betreuung

**Stand:** 26. 11. 2026 · **Fragen** an Arthur. Er hat den Entwurf erstellt und pflegt ihn bis zum Livegang.

Dieser Ordner enthält den **Entwurf** der neuen Startseite von Wach Auf e.V. und neue Seiten für Mitgliedsantrag,
Impressum, Datenschutzerklärung und Veranstaltungen (Übersicht, je eine Seite pro Veranstaltung, Anmeldung) – auf
Deutsch, Französisch (`fr/`) und Englisch (`en/`). Er ist ein statischer Prototyp (HTML, CSS, JavaScript) und noch
nicht in WordPress eingebaut. Die Live-Seite ist unverändert.

Bei Arthur liegen außerdem der Arbeitsordner `tools/` (Skripte, Originalfotos) und die passwortgeschützte
Online-Vorschau mit der Prüfliste `pruefen.html`. Beides gehört nicht zum Paket.

Schritt 1 und 2 gehen sofort. Mit Schritt 4 erst beginnen, wenn der Vorstand das Design freigegeben hat. Online geht die
neue Seite erst, wenn die Punkte aus Schritt 3 geklärt sind.

## Bitte nicht

- Die **NEW-FIRE-Fotos** (`media/newfire-2024-…`) nicht in die WordPress-Mediathek laden: Dateien dort sind sofort
  öffentlich abrufbar, und die Erlaubnis der Fotografen fehlt noch. Deshalb auch diesen Ordner, die ZIP-Datei und
  `vorschau/` nur intern weitergeben.
- **Impressum und Datenschutzerklärung** nicht mit gelben Markierungen oder Entwurfshinweisen veröffentlichen.
- Die **HTML-Kommentare** (`<!-- … -->`) nicht nach WordPress übernehmen: Sie enthalten interne Notizen und wären im
  Seitenquelltext für alle lesbar.
- Die **Formulare** nicht 1:1 übernehmen: Im Entwurf schicken sie nichts ab.
- Das **Beispiel Fulda 2027** nicht nach WordPress übernehmen: `veranstaltung-evangelisation-fulda-2027.html`,
  `anmeldung-evangelisation-fulda-2027.html`, die Karten mit dem Etikett „Beispiel“ und
  `media/evangelisation-fulda-2027.ics`. Termin, Programm und Hinweise sind erfunden; die Seiten zeigen nur, wie eine
  kommende Veranstaltung mit Tickets aussehen kann.
- Die zwei Links auf **czh.de** erst übernehmen, wenn die Website des Christlichen Zentrums Hannover wieder sauber ist.
  Unter „CZH News“ standen Beiträge „Hacked by CoupDeGrace“ (21. 8. und 21. 9. 2026, gesehen am 18. 11. 2026).

## 1. Entwurf ansehen

1. ZIP-Datei entpacken und `index.html` doppelklicken. Internet wird gebraucht: Einige Fotos kommen von wach-auf.com.
2. YouTube-Videos zeigen per Doppelklick „Fehler 153“. Zum Ansehen die Online-Vorschau nutzen oder im entpackten
   Ordner (Python nötig) `python -m http.server 8000 --bind 127.0.0.1` ausführen und http://127.0.0.1:8000 öffnen.
   Instagram-Videos laufen auch per Doppelklick.
3. In `vorschau/` liegen Bilder der ganzen Seiten: Startseite am Computer und am Handy, auf Französisch und Englisch,
   die Übersicht `veranstaltungen.html` und die beiden Veranstaltungsseiten (Fulda 2027, Gelsenkirchen 2026) je am
   Computer und am Handy (Stand 26. 11. 2026), dazu Mitgliedsantrag und Datenschutzerklärung (Stand 18. 11. 2026;
   der Abschnitt zu Tickets in der Datenschutzerklärung ist seitdem neu).

## 2. Fehler auf der Live-Seite beheben

Unabhängig vom neuen Design:

- [ ] **Mitgliedsformular:** Im Einwilligungstext steht „GK“ statt „Wach Auf e.V.“.
- [ ] **„Blogs“** zeigt nur „Demnächst verfügbar“ – aus dem Menü nehmen, bis es Beiträge gibt.
- [ ] **Veranstaltungsseite** sagt „keine Veranstaltungen“, obwohl auf Instagram Konferenzen angekündigt wurden –
      Termine auch im Kalender der Website eintragen.
- [ ] **Veranstaltungen und Tickets** (The Events Calendar, Event Tickets; gesehen am 26. 11. 2026):
  - Die Links für Liste/Monat/Tag, „Heute“, vor/zurück und „.ics-Datei exportieren“ zeigen auf Adressen wie
    `/events/(/?:list)/` und liefern 404. Vermutlich teilt sich die leere WordPress-Seite „Events“ (ID 32) die Adresse
    mit dem Kalender: diese Seite umbenennen oder auf Entwurf setzen, dann unter Einstellungen > Permalinks einmal
    speichern. Die Ursache ist nicht geprüft.
  - Der Kategorie-Link `/events/kategorie/nationale-konferenz/` (auf der Veranstaltungsseite und in der Sitemap)
    liefert 404, nur `/events/category/…` funktioniert.
  - Der Titel „Gebetskonferenz 2026 in Gelsenkirchen – **Jetzt Tickets sichern!**“ steht nach der Konferenz noch so da,
    auch in Seitentitel und Liste. Den Aufruf streichen.
  - Beim Veranstaltungsort steht eine **Handynummer** (auch im Quelltext und unter `/wp-json/`). Klären, wem sie
    gehört, und sonst entfernen.
  - Ohne Einwilligung laden auf der Veranstaltungsseite eine **Google-Maps-Karte** und das **Facebook-SDK** (Modul
    „Virtual Events“, obwohl die Veranstaltung nicht virtuell ist). Karte abschalten, Virtual Events abschalten.
  - **Englische Beschriftungen** („<< All Events“, „Date“, „Time“, „Cost“, „Local Time“, „All day“) und
    **US-Datumsformate** („Oktober 1“, „11/26/2026“): deutsche Texte und deutsche Datumsformate einstellen.
  - **Öffentliche Test- und Restseiten**, alle in der Sitemap: die Testkasse `/test-kassen/`, `/event-ticket-order/` mit
    Flatsome-Beispieltext („Mega sale starts today!“) und WooCommerce-Reste (`/warenkorb/`, `/mein-konto/`, `/shop/`).
    Auf Entwurf oder privat setzen.
  - **Ticket-Texte** (Übersetzung des Plugins, z. B. mit Loco Translate): „Gast-Namen dürfen nicht mehrfach verwendet
    **wenden**“ → „werden“, ebenso „Gast-Emailadressen nicht mehrfach verwendet **wenden**“ → „Gast-E-Mail-Adressen
    dürfen nicht mehrfach verwendet werden“; in der Kasse „Veranstaltungen aus **and** fügen“ → „und“.
  - **Ticketdaten:** Das ermäßigte Ticket sagt „Ermäßigter Preis für Studenten **bis 01.04.2026**“ – ein Datum vor dem
    Verkaufsstart. Die Kinderzahl („Anzahl der mitreisenden Kinder (8–14 Jahre)“) ist ein Freitextfeld statt einer
    Zahl. Die Antworten auf „Ab wann willst du dabei sein?“ lauten „Donnerstag, den 1.“ usw., ohne Monat.
- [ ] **Testkopie neu.wach-auf.com** hat ein selbst ausgestelltes Zertifikat, Browser warnen davor. In KAS für die
      Subdomain Let's Encrypt einschalten.
- [ ] **Tippfehler:**
  - Startseite: „Mehr **Efahren**“ → „Mehr erfahren“
  - Über uns: „dass **dir** Kirche“ → „dass die Kirche“
  - Über uns: „dass Gott **seine Seine** Herrschaft“ → „dass Gott seine Herrschaft“
  - Über uns: „Wach Auf ist vier Regionen untergegliedert“ → „Wach Auf ist **in** vier Regionen untergliedert“
  - Über uns: „**Wach Nord**“ → „Wach Auf Nord“
  - Über uns: „Berater für **interkulturellen** Fragen“ → „Berater für interkulturelle Fragen“
  - Kontakt: „Kontaktieren **sie** uns **!**“ → „Kontaktieren Sie uns!“ (bzw. „Schreib uns“)
  - YouTube: „ERWECKUNGSKONFERENZ **GELSENKICHEN**“ → „Gelsenkirchen“
- [ ] **Impressum fehlt** (Pflicht nach § 5 DDG, `/impressum/` liefert 404). Der Entwurf `impressum.html` kann online,
      sobald aus Schritt 3 vorliegen: Sitz, Registergericht und Registernummer, bestätigte Anschrift und Vertretung,
      Cedrics Zustimmung. Am besten vorher rechtlich prüfen lassen.

## 3. Offene Punkte klären lassen

Diese Punkte klären andere; die Antworten gehen an Arthur. In Impressum und Datenschutzerklärung sind die offenen
Stellen gelb markiert. Die 16 dringendsten Fragen beantwortet der Vorstand über die Prüfliste der Online-Vorschau.

**Vorstand**

- [ ] Das neue Design freigeben.
- [ ] Impressum: Sitz des Vereins, Registergericht und Registernummer nennen. Die alte Seite nennt als Sitz
      „Boxenheim“ – diesen Ort gibt es nicht, und im Netz ist kein Vereinsregistereintrag zu finden.
- [ ] Impressum: Anschrift bestätigen (bisher Prieskamp 1, 31275 Lehrte). Von ihr hängt die zuständige
      Datenschutz-Aufsichtsbehörde ab (eingetragen: Landesbeauftragte für den Datenschutz Niedersachsen).
- [ ] Impressum: Wer vertritt den Verein laut Satzung? Eingetragen sind der 1. und der 2. Vorsitzende.
- [ ] Datenschutz: Ist der Vertrag zur Auftragsverarbeitung mit All-Inkl abgeschlossen (sonst im Kundenmenü KAS
      abschließen)? Wie lange bewahrt All-Inkl die Server-Protokolle auf?
- [ ] Datenschutz: Wo werden die Mitgliederdaten gespeichert (Programm, Ort)?
- [ ] Datenschutz, Newsletter: Bestätigungs-E-Mail nach der Anmeldung einrichten, Versand immer in Bcc. Ohne
      Bestätigungs-E-Mail muss der Satz in der Erklärung geändert werden.
- [ ] Datenschutz: Sind Google und Meta weiterhin unter dem EU-US Data Privacy Framework zertifiziert? (Oder den
      Juristen fragen.)
- [ ] Startseite: 8 Erweckungszellen in 8 Städten (Entwurf und alte Über-uns-Seite) oder 7 Gebetshäuser (alte
      Startseite)?
- [ ] Startseite: Hat die Konferenz der Revival Church in Heilbronn im Juli 2026 wie angekündigt stattgefunden? Die
      Karte beschreibt sie als geschehen.
- [ ] Startseite: War das Gebet in Essen-Kettwig im Oktober 2018 ein Einsatz von Wach Auf? Der Zeitungsbericht nennt
      „Christen aus Kamerun“ und das Motto „Licht in der Stadt“, aber nicht Wach Auf.
- [ ] Startseite: Gehört das Instagram-Konto @licht_in_der_stadt zu Wach Auf, und soll es verlinkt bleiben?
- [ ] Bei den genannten Gemeinden nachfragen, ob sie so auf der Seite genannt werden möchten.
- [ ] Den echten PayPal-Spendenlink nennen.
- [ ] Schriftlich festhalten, wer die Einverständnisse wann eingeholt hat: Zeugnis-Videos, NRW-Videos, Abgebildete auf
      den NEW-FIRE-Fotos, Stéphanes Porträt (hier am besten eine kurze Nachricht von ihm selbst).

**Vorstand: Veranstaltungen und Tickets**

- [ ] Den Aufbau freigeben: Übersicht `veranstaltungen.html`, Seite einer Veranstaltung (Beispiel Fulda 2027) und
      Anmeldeschritt, auch am Handy.
- [ ] Beispiel Fulda 2027: Sind die fünf Mitglieder des Leitungsteams einverstanden, mit Foto als Mitwirkende eines
      erfundenen Programms zu erscheinen?
- [ ] Beispiel Fulda 2027: Ist es in Ordnung, Gloria International Ministries als Ort einer erfundenen Veranstaltung zu
      nennen? Sonst die Gemeinde fragen oder das Beispiel nur intern zeigen.
- [ ] Bezahlung: Stimmen „Karte oder SEPA-Lastschrift (über Stripe)“ und „PayPal“ mit dem überein, was in Tickets
      Commerce eingerichtet ist oder eingerichtet werden soll? Ist eine gültige Event-Tickets-Plus-Lizenz aktiv? Ohne
      sie behält Tickets Commerce 2 % Gebühr ein.
- [ ] Datenschutz: Nach welcher Frist werden die Buchungsdaten gelöscht (Name und E-Mail je Ticket, Zahl der Kinder,
      Anreisetag)? Die Frist ist in der Datenschutzerklärung gelb markiert.
- [ ] Welche Regeln gelten für Stornierung und Erstattung, bis wann werden Tickets verkauft, und sind Kinder von 8 bis
      14 Jahren wirklich kostenlos? Eine echte Veranstaltungsseite braucht diese Angaben.
- [ ] Event Tickets Plus fragt Zusatzfelder pro Ticket ab; der Entwurf fragt Kinderzahl und Anreisetag einmal pro
      Buchung. Was ist gewünscht?
- [ ] Adressen in WordPress: Der Entwurf nimmt `/events/`, `/events/<name-der-veranstaltung>/` und `/anmeldung/` an
      (statt der automatisch erzeugten `/698-2/`). Einverstanden?
- [ ] Erweckungskonferenz Gelsenkirchen, April 2026 (`veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html`):
      Stimmen Datum, Ort und „Veranstalter: Wach Auf e.V.“ (aus den Instagram-Ankündigungen abgeleitet)? Ist der
      Beschreibungstext der echte Text? Er stammt aus dem Eintrag auf der Testkopie neu.wach-auf.com; die Grammatik ist
      korrigiert, der letzte Satz steht jetzt in der Vergangenheit. Gehört Joels Zeugnis-Video (April 2026) zu dieser
      Konferenz? Vulons Video nennt sie ausdrücklich.

Im Beispiel Fulda 2027 vorgegeben: Ort (Gloria International Ministries, Dieselstraße 12 A, 36041 Fulda), Termin
8.–11. Juli 2027, Preise (Normalpreis 45,00 €, ermäßigt 35,00 €), Sprachen (Deutsch und Französisch mit Übersetzung),
Kinder von 8 bis 14 Jahren und das Leitungsteam als Mitwirkende. **Erfunden** und vor einer echten Veranstaltung durch
echte Angaben zu ersetzen:

- Name „Evangelisation Fulda 2027“ und Kartentitel „Evangelisation, Fulda“ (nach dem Testeintrag „Wach auf –
  Evangelisation summer 2026“), Thema „Hier bin ich – sende mich!“ (nach dem Leitvers Jesaja 6,8)
- Beginn Donnerstag 17:30 Uhr, Ende Sonntag gegen 13:30 Uhr
- die Beschreibung (vier Tage, vormittags Bibelarbeit und Workshops, nachmittags in Teams in der Innenstadt, abends
  Gottesdienst; „Christen aus vielen Nationen und Gemeinden sind dabei“)
- das ganze Programm mit Uhrzeiten und wer welchen Programmpunkt übernimmt
- „Der Preis gilt pro Person für alle vier Tage“ und höchstens 10 Tickets je Art
- „Gut zu wissen“: Anreise (Bahn, Bus oder Taxi, Parkplätze am Gebäude), Übernachtung (nicht im Ticket, Vermittlung über
  info@wach-auf.com), Verpflegung (Mittag- und Abendessen inklusive), Kinderprogramm (kostenlos, Jüngere bleiben bei
  den Eltern)
- Anmeldung: „Kinder sind kostenlos dabei.“, Donnerstag als vorausgewählter Anreisetag, der Hinweis zu Stripe und
  PayPal, der Knopf „Zahlungspflichtig buchen“
- Kalenderdatei `media/evangelisation-fulda-2027.ics`: Zeiten und Titel „Beispiel: …“; ohne Link, weil es die
  Adresse der Veranstaltung noch nicht gibt (die echte Datei erzeugt WordPress)
- die angenommenen WordPress-Adressen in den `hreflang`-Angaben der neuen Seiten
- das Foto `media/lobpreis-gemeinsam.jpg`: ein vorhandenes Foto von Wach Auf, nicht von dieser Veranstaltung

**Cedric**

- [ ] Zustimmen, im Impressum als „Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV“ genannt zu werden.
- [ ] Das Christliche Zentrum Hannover auf seine gehackte Website hinweisen (keine Voraussetzung für den Livegang).

**Leonel**

- [ ] Gemeinde im Steckbrief: VitaKirche statt „Kirche für Bonn (KFB)“ – so heißt die Gemeinde inzwischen.

**Jemand mit Kontakt zu NEW FIRE**

- [ ] Die Fotografen Julia Althoff (@julialthoff) und @holgerkayser sowie NEW FIRE / Gemeinsam für Essen e.V. um
      Erlaubnis für die zehn Fotos bitten – am einfachsten per Instagram-Nachricht, dabei gleich die Originaldateien
      erbitten.

**Muttersprachler Französisch und Englisch**

- [ ] Übersetzungen gegenlesen, besonders das Motto „Fortifier l’Église. Transformer le pays.“ / „Strengthen the
      church. Change the nation.“ und Begriffe wie „cellule de réveil“ / „revival cell“.

**Jurist**

- [ ] Impressum und Datenschutzerklärung prüfen. Beide sind sorgfältige Entwürfe, keine Rechtsberatung. Auch klären, ob
      die Angabe nach § 18 Abs. 2 MStV nötig ist.
- [ ] Ticketbuchung: Reicht der Knopf „Zahlungspflichtig buchen“ (§ 312j BGB)? Ist ein Einwilligungs-Häkchen beim
      Ticketkauf richtig, oder genügt ein Hinweis auf die Datenschutzerklärung (Rechtsgrundlage ist der Vertrag)?

**Tester aus dem Team**

- [ ] Darstellung und Bedienung auf den eigenen Geräten testen. Noch ungetestet: das Hintergrundvideo (auch auf dem
      iPhone), die Links zu anderen Websites und die Veranstaltungsseiten (Ticketauswahl, Anmeldung, „In den
      Kalender“; auch ohne JavaScript und mit Bildschirmleser).

Für den Livegang nicht nötig: wer künftig alle drei Sprachen pflegt, und die Originaldatei von Stéphanes Porträt (damit
würde es schärfer).

### Schon bestätigt

Paul hat am 18. 11. 2026 in der Prüfliste der Online-Vorschau 20 von 43 Punkten mit „passt“ beantwortet und kein Problem
gemeldet:

- „Wo alles begann“: Angaben (Februar 2001 zu viert, Juli 2001 in Stuttgart mit 25, 2002 fast 100) und Zitate. Sie
  stammen aus automatischen YouTube-Untertiteln.
- Zeitleiste der Konferenzen: Thema 2019 („Was hast du da in deiner Hand?“, aus dem Rückblick-Video abgeleitet), Daten
  von Fulda 2023, Fulda 2025 und der Retraite in Bonn 2026.
- Kasten „Gemeinden unserer Mitglieder“: bleibt bei den Beispielen, den Gemeinden des heutigen Leitungsteams.
- NEW FIRE: der Satz „Im Endspurt stand unser Lobpreisteam auf der Bühne“. Die Fotos zeigen das Lobpreisteam, und alle
  Abgebildeten sind einverstanden (auch die Besucherin auf Foto 8).
- Die Personen in den Zeugnis-Videos und in den fünf NRW-Videos sind einverstanden, dass die Aufnahmen auf der Website
  erscheinen.
- Stéphanes neues Porträtfoto ist freigegeben.
- Im Team kann jemand französische Nachrichten beantworten.
- Anrede: Deutsch bleibt beim „du“.
- Darstellung und Bedienung: Acht Tests liefen bei Paul ohne Fehler (Gerät und Browser nicht angegeben).

Zugestimmt, aber noch offen: Das Impressum soll bald online (es fehlen die Angaben oben). Künftig soll jemand jede
Änderung in allen drei Sprachen nachtragen (noch kein Name).

## 4. In WordPress einbauen

Zuerst in einer nicht öffentlichen Testkopie (z. B. mit Passwortschutz), nicht auf der Live-Seite. Die Seite läuft mit
**Flatsome** (plus Child-Theme), **Contact Form 7**, **The Events Calendar Pro** und **Event Tickets Plus** (Tickets
Commerce). Zwei Wege:

1. **Im UX Builder von Flatsome nachbauen:** Abschnitte, Farben und Schriften nach `styles.css`.
2. **Eigene Startseiten-Vorlage im Child-Theme:** Aufbau aus `index.html` als Page-Template, `styles.css` und
   `script.js` nur auf der Startseite einbinden. Näher am Entwurf.

Dabei:

- [ ] **Kontaktformular** → Contact Form 7 (Name, E-Mail, Betreff, Nachricht, Datenschutz-Häkchen). Das Betreff-Feld
      braucht das Attribut `data-subject`: `script.js` füllt es bei „Einladung schicken“ (`data-church-invite`) und bei
      „Besuch in … anfragen“ in den Erweckungszellen.
- [ ] **Mitgliedsantrag** → `mitglied-werden.html` hat dieselben Felder und `name`-Attribute wie das bisherige
      Contact-Form-7-Formular. Der Einwilligungstext nennt „Wach Auf e.V.“ statt „GK“.
- [ ] **Newsletter-Formular** → an den bestehenden Newsletter-Versand anbinden. Die Datenschutzerklärung beschreibt
      Versand per E-Mail aus dem Vereinspostfach; nutzt der Verein einen Newsletter-Dienst, muss sie ihn nennen.
- [ ] **Veranstaltungen** → The Events Calendar (live 6.18 mit Pro 7.7), Event Tickets 5.31 mit Tickets Commerce und
      Event Tickets Plus 6.9. Vorbild sind `veranstaltungen.html`, die zwei Veranstaltungsseiten und die Anmeldung:
  - **Aussehen:** Events > Einstellungen > Anzeige: „Skeleton Styles“ (nur Layout-CSS) und „Default Events Template“
    (Kopf und Fuß von Flatsome). Farben und Schriften aus `styles.css` im Child-Theme setzen, auch über die
    `--tec-*`-Variablen (z. B. `--tec-font-family-sans-serif`, `--tec-color-accent-primary`). Auf der Testkopie prüfen:
    Ein Forum meldet einen JavaScript-Konflikt mit Flatsome.
  - **Vorlagen im Child-Theme:** Liste unter `tribe/events/v2/…` (z. B. `list/event.php`), Aufbau wie
    `veranstaltungen.html`: nächste Termine, letzte Konferenz, Rückblick. Keine Monats- und Tagesansicht, dafür gibt es
    zu wenige Termine. Einzelne Veranstaltung: `tribe-events/single-event.php` (klassischer Editor) oder
    `tribe/events/single-event-blocks.php` (Block-Editor). Wie im Entwurf: H1 = Name, darunter Datum · Ort, jede Angabe
    nur einmal, am Handy Eckdaten und Tickets direkt unter der Überschrift, deutsche Formate („8.–11. Juli 2027“,
    „45,00 €“).
  - **Plugins ersetzen:** „Event Single Page Builder Pro“ (englische Beschriftungen, Bootstrap, viele Skripte) und
    „Events Shortcodes & Templates“ (lädt Google Fonts) durch diese Vorlagen ersetzen, dann deaktivieren.
  - **Startseite:** den nächsten Termin im Child-Theme mit `tribe_get_events()` holen (z. B. `'start_date' => 'now'`,
    `'posts_per_page' => 1`). Ist die Liste leer, statt der Karte nur den Satz „Der nächste Termin steht noch nicht fest.“
    zeigen, sonst nie; das Newsletter-Feld darunter bleibt. Den Kasten mit eigenem Newsletter-Formular gibt es nur auf
    `veranstaltungen.html` (Kommentar dort).
  - **Karte:** Google-Maps-Einbettung aus (Events > Einstellungen > Anzeige > Karten, oder Filter
    `tribe_embed_google_map`), den Link „Google Karte anzeigen“ mit dem Filter `tribe_show_google_map_link` ausblenden.
    Stattdessen die Adresse als Text und einen normalen Link „Route planen (Google Maps)“ in neuem Tab. Keine
    Telefonnummer beim Veranstaltungsort.
  - **Kalender:** nur den Export vom eigenen Server anbieten (`.ics`, `tribe_get_single_ical_link()`), die Google- und
    Outlook-Links ausblenden (Filter `tec_views_v2_subscribe_links`). Das Modul „Virtual Events“ abschalten (lädt das
    Facebook-SDK).
  - **Tickets:** Ticketbox, Teilnehmerangaben und Kasse im Stil von `anmeldung-evangelisation-fulda-2027.html`
    gestalten: Vorlagen unter `tribe/tickets/v2/…` und `tribe/tickets-plus/v2/…`, CSS in
    `tribe-events/tickets/tickets.css` im Child-Theme. Beide Zahlungsarten sichtbar nebeneinander statt des roten
    Hinweises zum Aufklappen. Die Skripte von Stripe und PayPal sollen erst in der Kasse laden, nicht schon auf der
    Veranstaltungsseite. Die Sprachwahl und „Anzahl ändern“ behalten die gewählten Tickets (im Entwurf hängt
    `script.js` die Anzahl an diese Links).
  - **Nach der Veranstaltung:** Zustand wie `veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html`: „Diese
    Veranstaltung hat stattgefunden“ statt Ticketbox, Videos und Stimmen über den Video-Player mit Zustimmung, Link zur
    nächsten Veranstaltung, Newsletter.
  - **Strukturierte Daten (JSON-LD):** mit dem Filter `tribe_json_ld_event_object` korrigieren: Veranstalter als
    Organisation „Wach Auf e.V.“, `addressCountry` „DE“, keine Telefonnummer, kein `performer` „Organization“, nach dem
    Verkaufsende keine Angebote mit „InStock“.
  - **Sprachen:** The Events Calendar unterstützt offiziell nur **WPML**. Polylang wird nicht offiziell unterstützt;
    laut Support-Foren läuft es allenfalls mit Polylang Pro, und es gibt Berichte über 404-Fehler. Darum auf der
    Testkopie prüfen, bevor das Sprach-Plugin feststeht.
- [ ] **„Mit PayPal spenden“** → echten Spendenlink eintragen (zeigt im Entwurf noch auf /mitglied-werden/).
- [ ] **Videos** laden erst nach Klick. Vorher steht ein Hinweis, dass Daten an YouTube bzw. Instagram gehen. YouTube
      läuft über `youtube-nocookie.com`. Wer „künftig direkt abspielen“ wählt, sieht den Hinweis nicht mehr (im Browser
      gespeichert). In WordPress z. B. mit dem Plugin **Embed Privacy**. Die Vorschaubilder liegen in `media/`.
- [ ] **Sprachen** → z. B. **Polylang** (kostenlos), WPML oder TranslatePress, Adressen `/fr/` und `/en/`. Die Texte
      aus `fr/` und `en/` übernehmen, auch die `hreflang`-Angaben im Seitenkopf. Kleine Texte, die das Skript schreibt,
      stehen in `script.js` oben in drei Sprachen.
- [ ] **Schriften** (Archivo, Source Serif 4) aus `media/fonts/` lokal einbinden. Die Lizenztexte `OFL-….txt` gehören
      dazu. Kein Plugin darf Google Fonts oder Tracking nachladen – auch die Plugin-Einstellungen prüfen.
- [ ] **Dateien aus `media/`** in die Mediathek laden, die NEW-FIRE-Fotos erst mit Erlaubnis der Fotografen.
- [ ] Hat das Medienteam die **Originaldatei des Fulda-Videos**: daraus neu exportieren (1280 px breit, stumm, MP4) –
      das wird schärfer.

Weicht dein Aufbau davon ab, muss die Datenschutzerklärung angepasst werden. Sie nennt:

- Hosting und E-Mail bei All-Inkl
- keine Analyse-, Werbe- oder Tracking-Cookies
- Schriften, Bilder und Hintergrundvideo vom eigenen Server
- Kontaktformular mit Contact Form 7
- Spenden über Freikirchen.Bank und PayPal
- Newsletter per normaler E-Mail
- Ticketbuchung für Veranstaltungen auf der Website (Event Tickets / Tickets Commerce; Name und E-Mail der
  buchenden Person und je Ticket, Zahl der Kinder, Anreisetag, Zahlungsart), bezahlt mit Karte oder SEPA-Lastschrift
  über **Stripe** oder mit **PayPal**. Der Abschnitt ist dafür neu geschrieben. Gelb markiert sind noch die
  Speicherfrist, das Warenkorb-Cookie und was beim Einrichten zu prüfen ist: welche Daten Tickets Commerce an Stripe
  und PayPal gibt und aus ihrer Antwort speichert und welche Cookies die beiden auf der Kassenseite setzen. Stripe muss genannt sein, sobald es
  genutzt wird; fällt ein Anbieter weg, den Abschnitt anpassen.
- Google Maps erst nach Klick auf „Route planen“, Kalenderdatei (`.ics`) vom eigenen Server

## 5. Vor dem Livegang prüfen

- [ ] Der Vorstand hat das Design freigegeben, und die Punkte aus Schritt 3 sind geklärt.
- [ ] Datenschutzerklärung rechtlich geprüft (das Impressum möglichst auch). Beide ohne gelbe Markierungen und
      Platzhalter.
- [ ] Die NEW-FIRE-Fotos sind nur online, wenn die Erlaubnis vorliegt.
- [ ] czh.de ist wieder sauber – sonst die zwei Links weglassen.
- [ ] Im Seitenquelltext stehen keine HTML-Kommentare aus dem Entwurf.
- [ ] Kontaktformular, Mitgliedsantrag und Newsletter-Anmeldung kommen an.
- [ ] Beim Laden der Seite geht nichts an Google oder Meta: keine Google Fonts, kein Tracking, keine Google-Maps-Karte,
      kein Facebook-SDK, Videos erst nach Klick.
- [ ] Das Beispiel Fulda 2027 und alle Etiketten „Beispiel“ sind nicht online. Eine Ticketbuchung im Testmodus von
      Stripe und PayPal kommt an.
- [ ] Auf Handy und Computer getestet, auch das Hintergrundvideo auf dem iPhone und die Links zu anderen Websites.
- [ ] Die Übersetzungen sind gegengelesen.

## 6. Die Seite pflegen

Die Schritte beziehen sich auf die Dateien des Entwurfs. In WordPress gelten sie sinngemäß: Änderungen im Seiteneditor,
Bilder in die Mediathek. Jede Änderung in allen drei Sprachen nachtragen.

- **Neues Video oder Reel:** in `index.html` eine bestehende Karte kopieren, Video-ID und Titel ändern, Vorschaubild
  nach `media/` legen. YouTube-Vorschaubilder gibt es unter `https://i.ytimg.com/vi/VIDEO-ID/maxresdefault.jpg`.
- **Nach jeder Konferenz:** ihre Seite auf „hat stattgefunden“ umstellen (Hinweis statt Ticketbox, Aufnahmen oder
  Stimmen, Link zur nächsten Veranstaltung; Vorbild `veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html`). In
  `veranstaltungen.html` einen Eintrag vorn in die Zeitleiste setzen – sie steht nicht mehr auf der Startseite – und den
  Block „Zuletzt“ dort und auf der Startseite austauschen. 1–3 Zeugnisse tauschen.
- **Instagram-Leiste:** alle paar Wochen die sechs Bilder durch die neuesten Beiträge ersetzen.
- **Video für eine weitere Stadt:** am Stadt-Knopf `data-cell-video="youtube:VIDEO-ID"` und einen Titel in `data-title`
  eintragen.
- **Neue Fotostrecke** (wie NEW FIRE): zuerst die Erlaubnis der Fotografen einholen. Die Fotos auf 1440 × 960 Pixel
  (groß) und 360 × 240 Pixel (klein) bringen, in `index.html` den Block `<article class="newfire">` kopieren und
  Dateinamen, Alternativtexte und Text anpassen. Arthur hat dafür das Skript `tools/build_photos.py`.

## Was neu ist

Startseite, von oben nach unten:

- **Kopfbereich:** stummer Film (49 s, Schleife) aus den Highlight-Videos von Tag 2 und Tag 3 der Erweckungskonferenz
  Fulda 2024, ohne Titel und Schrifttafeln, mit eigener Hochformat-Version fürs Handy (Bildausschnitt pro Szene
  gewählt) und Pause-Knopf. Bei „weniger Bewegung“ startet er nicht von selbst.
- **Über uns:** Video „Wer sind wir?“ (YouTube, 2:48) über dem Gebetsfoto.
- **Unsere Geschichte („Wo alles begann“):** Gebetsnacht am 27. Januar 2001 in Magdeburg, Zeitleiste bis heute, die
  zwei Gründer-Interviews (2018) mit je einem Zitat, Dank an die Gründer. Namen werden bewusst nicht genannt.
- **Vision:** Inhalte der bisherigen Über-uns-Seite, die Karten „Unser Motto“ und „Unser Ziel“, drei Säulen, das
  Jahresthema 2026 und der Vers Jesaja 6,8 (Elberfelder; FR Louis Segond 1910, EN King James – beide gemeinfrei).
- **Zeugnisse:** drei Reels (Joel, Vulon, Mitglieder) im Hochformat.
- **Erweckungszellen:** Deutschlandkarte mit acht Städten und der Kasten „Ein Wächter für deinen Ort“. Bei Essen und
  Dortmund erscheint zusätzlich ein Video der Zelle. Der Vereinssitz steht nicht auf der Seite, bis er geklärt ist.
- **Gemeinsam mit Gemeinden vor Ort** (`#gemeinden`): fünf Karten mit belegten Beispielen, der Kasten „Gemeinden unserer
  Mitglieder“, der Aufruf „Lade uns in deine Gemeinde ein“ und NEW FIRE Essen 2024 mit zehn Fotos. Der Fotobetrachter
  lässt sich mit Pfeilen, Pfeiltasten und Wischen bedienen; ohne JavaScript öffnen die Vorschaubilder das große Foto.
- **Veranstaltungen:** kürzer als bisher. Der nächste Termin als kompakte Karte (im Entwurf das Beispiel Fulda 2027),
  die letzte Gebetskonferenz (Oktober 2026) mit Video, ein kleines Newsletter-Feld und der Knopf „Alle
  Veranstaltungen“. Die Zeitleiste der Konferenzen ist nach `veranstaltungen.html` umgezogen. Steht kein Termin fest,
  zeigt WordPress „Der nächste Termin steht noch nicht fest.“ (als Kommentar im Entwurf).
- **Mediathek:** 20 YouTube-Videos in fünf Themen (Lobpreis, Tanz & Pantomime, Licht in der Stadt, Interviews, Lehre).
- **Team:** neues Porträt von Stéphane Tchangang (`media/team-stephane.jpg`), aus einem kleinen Profilbild vergrößert
  und darum etwas weicher als die anderen.
- **Mitglied werden und Spenden**, **Kontakt**, **Instagram-Leiste** mit den sechs neuesten Beiträgen. Instagram ist
  auch im Footer verlinkt.
- **Menü:** sechs Punkte und die Sprachwahl DE | FR | EN (auch am Handy sichtbar). Unter 1240 px klappt das Menü ein.
  „Veranstaltungen“ führt in Menü und Footer auf allen Seiten zu `veranstaltungen.html`.
- **Gestaltung:** Nachtblau `#161A44`, Gold aus dem Logo `#F6A805`, Morgenlicht `#F2F4FA`, Text `#15183A`; Archivo
  (Überschriften) und Source Serif 4 (Fließtext). Anrede „du“, Französisch „vous“.

Neue Seiten:

- **`mitglied-werden.html`:** Mitgliedsantrag (Vorname, Nachname, E-Mail, Geburtstag, Adresse, PLZ, Ort, Bundesland,
  Land, zwei Häkchen). Kontakt für Fragen: info@wach-auf.com.
- **`impressum.html`:** Entwurf, weil es bisher kein Impressum gibt. Anschrift und E-Mail stammen aus der alten
  Datenschutzerklärung, der Vorstand von der Über-uns-Seite.
- **`datenschutz.html`:** neue Datenschutzerklärung (Entwurf, Stand November 2026) in einfacher Sprache. Sie ersetzt
  den Generator-Text von 2021 und behandelt auch die Mitgliedschaft mit besonders geschützten Daten (Religion, Art. 9
  Abs. 2 lit. d DSGVO), Fotos und Videos von Veranstaltungen und die Social-Media-Auftritte (gemeinsame Verantwortung
  mit Meta).
- **`veranstaltungen.html`:** Übersicht mit den nächsten Terminen (je eine Karte), der letzten Konferenz mit Video und
  dem Rückblick auf die Konferenzen 2019–2026 (von der Startseite hierher verschoben, Einträge unverändert; April 2026
  führt jetzt zur eigenen Seite). Keine Monatsansicht, weil es nur wenige Termine im Jahr gibt.
- **`veranstaltung-evangelisation-fulda-2027.html`** (Beispiel, erfunden): eine kommende Veranstaltung. Eckdaten
  (am Handy direkt darunter der Knopf „Zu den Tickets“), „In den Kalender (.ics-Datei)“ vom eigenen Server, „Route planen“ als normaler Link zu Google Maps (lädt nichts beim
  Aufruf), Tickets Normalpreis 45,00 € und ermäßigt 35,00 € mit Plus/Minus und laufender Summe, Thema, Programm nach
  Tagen, „Mit dabei“ (das Leitungsteam mit den Fotos von der Startseite und das Lobpreisteam), „Gut zu wissen“. Ohne
  Telefonnummer des Veranstaltungsorts.
- **`anmeldung-evangelisation-fulda-2027.html`** (Beispiel): Anmeldeschritt mit Übersicht und Summe, je Ticket Vorname,
  Nachname und E-Mail, Zahl der Kinder (8–14 Jahre), Anreisetag, Bezahlung über Stripe (Karte, SEPA-Lastschrift) oder
  PayPal, Datenschutz-Häkchen. Schickt im Entwurf nichts ab; ohne JavaScript zeigt sie ein Ticket zum Normalpreis.
- **`veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html`:** die echte Erweckungskonferenz vom 16.–19. April 2026
  in der Kirche 62, Gelsenkirchen, als vergangene Veranstaltung: nur belegte Angaben, Plakat, Gastgeberin, „Stimmen
  danach“ (die Zeugnis-Videos von Joel und Vulon), Link zur nächsten Veranstaltung und Newsletter.

In den französischen und englischen Fassungen steht bei gesprochenen Videos „en allemand“ / „in German“, bei Impressum
und Datenschutzerklärung: Nur die deutsche Fassung ist rechtlich verbindlich.

## Belege

Woher die Angaben im Abschnitt „Gemeinsam mit Gemeinden vor Ort“, in der Mediathek und auf der Seite der
Erweckungskonferenz April 2026 stammen.

### Karten der Gemeinden

| Karte | Beleg |
|---|---|
| Kirche 62, Gelsenkirchen (ev. Freikirche, Mülheimer Verband): Gastgeberin im April und Oktober 2026 | Instagram @wach_auf_e.v („Kirche 62 in Gelsenkirchen öffnet uns ihre Tür vom 16. bis zum 19. April 2026“); wach-auf.com/events/wach-auf-gebetskonferenz/ (1.–4. 10. 2026, Kirche 62); Reel von @kirche62_gelsenkirchen („Abschluss einer wunderbaren Gebetskonferenz mit @wach_auf_e.v“, instagram.com/reel/DeIBSZNuamj/); kirche62.de |
| Jesus Haus Gemeinde, Fulda (ev.-charismatisch, BFP): Gastgeberin 27. 2.–2. 3. 2025 | Beschreibung des Einladungsvideos „Feurig für sein Werk“ (YouTube ErOewM3Jh-0); jhg-fulda.de/wersindwir |
| Revival Church Germany, Heilbronn: Konferenz 24.–26. 7. 2026 „in Zusammenarbeit mit Wach auf! e.V.“ (Regionen HRS und Süd) | Veranstaltungsportal cvents.ch („Diese Konferenz ist eine Zusammenarbeit mit Wach auf! e.V.“); revival-church.de (Wimpfener Weg 16, Heilbronn) |
| Licht in der Stadt, Essen: Oktober 2018 Gebet mit EFG und FeG Kettwig; Mai 2019 „gemeinsame Aktion von Wach Auf e.V., Gemeinsam für Essen und die evangelische Allianz“ | Lokalkompass-Artikel „Christen aus Kamerun bei der Freien evangelischen Gemeinde Kettwig“ von Markus Tillmann, 17. 10. 2018 (lokalkompass.de/essen-kettwig/c-ueberregionales/christen-aus-kamerun-bei-der-freien-evangelischen-gemeinde-kettwig_a1007412 – heute offline: lokalkompass.de leitet auf wvw-anzeigenblaetter.de um, dort 404; kein Internet-Archive- oder archive.today-Abzug; Volltext gelesen in einer Kopie von Common Crawl vom 22. 1. 2019); Beschreibung des Trailers (YouTube DhSHQTPwOiM: „Eine gemeinsame Aktion von: Wach Auf e.V., Gemeinsam für Essen und die evangelische Allianz.“); Interviews „Essen – LidS2019“ mit Arno Backhaus und Bastian Decker |
| Christliches Zentrum Hannover: Workshop „Glauben im Alltag weitergeben“ mit Geschwistern von Wach Auf, danach Straßeneinsatz (April 2021) | czh.de (Beitrag vom 24. 4. 2021: „… von einigen Geschwistern von „Wach auf!“ unterstützt“) |
| Gemeinden unserer Mitglieder (Beispiele: die Gemeinden des heutigen Leitungsteams): Christliches Zentrum Hannover (czh.de), VitaKirche Bonn (früher Kirche für Bonn, FeG; vitakirche-bonn.de), Every Nation Kirche Berlin (everynationberlin.org), Centrum Lebendiges Wort (CLW) in **Bonn**-Bad Godesberg (BFP; clwbonn.de), EFG Pforzheim (efg-pforzheim.de) | bisherige Über-uns-Seite; efg-pforzheim.de/ueber-uns (Stéphane Tchangang: Pastor und Ältester); vitakirche-bonn.de („Was als Kirche für Bonn begann, lebt als VitaKirche weiter“); clwbonn.de/impressum (CLW – Freie Christengemeinde Bonn e.V., Quellenstr. 17, 53177 Bonn) |

Der Rückblick der Kirche 62 öffnet sich wie die anderen Reels im Video-Fenster:
https://www.instagram.com/reel/DeIBSZNuamj/ (gepostet am 5. 10. 2026).

### Licht in der Stadt, Essen

- **Links der Karte:** „Gemeinsam für Essen“ → https://gemeinsam-fuer-essen.jimdosite.com/ (die alte Adresse
  gemeinsam-fuer-essen.de zeigt keine Website mehr; die Jimdo-Seite sperrt manche automatischen Linkprüfer mit 403 aus,
  im Browser lädt sie). „Evangelischen Allianz“ → https://ev-allianz-essen.de/. „Licht in der Stadt auf Instagram“ →
  https://www.instagram.com/licht_in_der_stadt/ (auf Wunsch des Vereins). In FR/EN tragen die Links `hreflang="de"`.
- **Instagram-Konto:** Das Profil nennt keinen Namen, nur „Gebet für unsere Stadt Essen“, und verweist nicht auf Wach
  Auf. Wach Aufs YouTube-Kanal „Licht in der Stadt“ und wach-auf.com verlinken es nicht. Die Ev. Allianz Essen
  beschreibt „Licht in der Stadt“ als überkonfessionelle, internationale Gebetsgruppe, unterstützt von der Allianz und
  „Gemeinsam für Essen“ (ev-allianz-essen.de/gebetstreffen/gebet-fuer-stadtteile/). Auch „Gemeinsam für Essen“ nennt
  ein wöchentliches Zoom-Gebet „Licht in der Stadt“. Beide Seiten erwähnen Wach Auf nicht.
- **Zeitungsbericht von 2018:** nicht verlinkt, weil er nicht mehr öffentlich abrufbar ist. Kurz der Inhalt: Mehr als
  100 Christen aus Kamerun, die in Deutschland leben, kamen zu einer Gebetskonferenz nach Essen. Unter dem Motto „Licht
  in der Stadt“ wollten sie gemeinsam mit Essener Christen für die Stadt beten. Dazu gab es Gebetswanderungen in
  mehreren Stadtteilen, auch in Kettwig – dort mit der Evangelisch-Freikirchlichen und der Freien evangelischen
  Gemeinde (zitiert wird Ulrich Schmidt, Pastor der FeG). Den Abschluss in Kettwig bildeten ein Frühstück und ein
  internationaler Gottesdienst in der FeG am Steinweg. Wach Auf wird nicht genannt.

### NEW FIRE Essen 2024

Die zehn Fotos stammen aus dem gemeinsamen Instagram-Beitrag von @essen.newfire und @wach_auf_e.v
(https://www.instagram.com/p/C1w_djIIqgK/, gepostet am 6. 1. 2024). Sie liegen lokal in `media/` (1440 × 960 und
`…-klein.jpg`, 360 × 240), die Originale bei Arthur in `tools/quellen/newfire-2024/`. Die Website newfire-essen.de ist
nicht mehr erreichbar, darum verlinkt die Karte die Ankündigung beim Lighthouse Essen und den Instagram-Beitrag.

| Angabe auf der Seite | Beleg |
|---|---|
| NEW FIRE 2024: 5.–6. Januar, 18–18 Uhr, 24 Stunden Lobpreis, Anbetung und Gebet im Lighthouse Essen | lighthouse-essen.de/2024/01/05/new-fire-2023-24h-worship/ (Adresse: Liebigstr. 1, 45145 Essen; früher die katholische Kirche St. Mariä Geburt, heute Konferenzkirche ohne eigene Gemeinde); Website newfire-essen.de im Internet Archive (29. 2. 2024) |
| „unter dem Dach von Gemeinsam für Essen“ | Lighthouse: „VERANSTALTER New Fire Essen unter dem Dach von Gemeinsam für Essen e.V.“; newfire-essen.de: „Wir stehen als Dienst unter dem Dach von ‚Gemeinsam für Essen‘, einem übergemeindlichen, christlichen Netzwerk“ (Impressum: Gemeinsam für Essen e.V., Vereinsregister Essen VR 5453) |
| „mit dem wir schon den Einsatz 2019 gestaltet haben“ | derselbe Netzwerkname wie in der Karte „Licht in der Stadt, Essen“ (Mai 2019) |
| Im Endspurt stand unser Lobpreisteam auf der Bühne; „Die Veranstalter schrieben dazu auf Instagram: ‚Endspurt – @wach_auf_e.v reißt die Hütte ab‘“ | Bildunterschrift des Beitrags („ENDSPURT — @wach_auf_e.v reißt die Hütte ab 🔥🔥🔥 NEW FIRE // 24 Stunden Lobpreis & Gebet …“; der gemeinsame Beitrag wurde laut Instagram von @essen.newfire geteilt) und das Reel C1w_dGEILut, das @essen.newfire allein eine halbe Minute später gepostet hat („ENDSPURT — @wach_auf_e.v reißt die Hütte ab. Kommt vorbei, bis 18 Uhr läuft NEW FIRE noch“) – beide etwa 33 Minuten vor Schluss. Beide standen auch im Instagram-Band auf newfire-essen.de (Internet Archive, 29. 2. 2024). |
| Fotos: @julialthoff und @holgerkayser | „📸 @julialthoff @holgerkayser“ in der Bildunterschrift; Instagram-Profil „Julia Althoff \| Fotografin“; bei @holgerkayser ist nur der Name des Kontos bekannt |

### Videos vom Kanal der Region NRW

Fünf Videos der Mediathek stammen vom Kanal youtube.com/@nrwwach-auf3115 („Nrw Wach-auf“, alle von 2018). Zwei davon
öffnen sich auch bei Essen und Dortmund unter „Erweckungszellen“.

| Video | Thema auf der Seite | Angabe laut Videobeschreibung |
|---|---|---|
| „Der einzige, dem meine Anbetung gilt“ (tfZDK2XxcDs, 4:26, nur 360p) | Lobpreis | „Wach-auf NRW Band in der Luisenstr. in Düsseldorf“, hochgeladen 30. 6. 2018 |
| „L'Eternel est bon“ – Zelle Essen (Mt_zxuYlruI, 4:05) | Lobpreis | „Regionales Treffen 20.01.2018 in Dortmund“ |
| „Lifehouse pantomime“ (ShHF0p0pA9s, 5:36) | Tanz & Pantomime | „Evangelisation in der Stadt Essen 2017“ |
| „Pantomime (Warum vergiss man Jesus?)“ (ptIEeg23mjg, 5:41) | Tanz & Pantomime | „Evangelisation in der Stadt Essen 2017“ |
| „Zelle Von Dortmund (Break every c)“ (bi5sXNT0S3o, 3:38, nur 360p) | Tanz & Pantomime | „Regionales Treffen 20.01.2018 Dortmund“ |

### Erweckungskonferenz Gelsenkirchen, April 2026

| Angabe auf der Seite | Beleg |
|---|---|
| Erweckungskonferenz, 16.–19. April 2026, Wanner Str. 153, 45888 Gelsenkirchen | Plakat im Instagram-Beitrag „Save the date“ von @wach_auf_e.v (instagram.com/p/DUBxO7BCCE8/), lokal `media/insta-termin-april-2026.jpg` |
| Gastgeberin Kirche 62 | Instagram @wach_auf_e.v („Kirche 62 in Gelsenkirchen öffnet uns ihre Tür vom 16. bis zum 19. April 2026“); siehe Karten der Gemeinden |
| Text unter „Worum es ging“ | Veranstaltungseintrag auf der Testkopie neu.wach-auf.com, vom Websiteverantwortlichen vorgegeben; Grammatik korrigiert, letzter Satz in der Vergangenheit. Bestätigung offen (Schritt 3) |
| „Veranstalter: Wach Auf e.V.“ | aus den Instagram-Ankündigungen abgeleitet. Bestätigung offen |
| „Stimmen danach“ | Zeugnis-Videos wie auf der Startseite: Vulon nennt die Erweckungskonferenz; Joels Video ist vom April 2026, die Zuordnung ist offen |

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Aufbau und Texte der Startseite (Deutsch) |
| `mitglied-werden.html`, `impressum.html`, `datenschutz.html` | Mitgliedsantrag, Impressum (Entwurf), Datenschutzerklärung |
| `veranstaltungen.html` | Übersicht der Veranstaltungen mit der Zeitleiste der Konferenzen |
| `veranstaltung-evangelisation-fulda-2027.html`, `anmeldung-evangelisation-fulda-2027.html` | Beispiel (erfunden): kommende Veranstaltung mit Tickets und Anmeldeschritt |
| `veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html` | Erweckungskonferenz April 2026 als vergangene Veranstaltung |
| `fr/`, `en/` | Französische und englische Fassung aller acht Seiten |
| `styles.css` | Farben, Schriften, Layout (mit Kommentaren) |
| `script.js` | Menü, Karte, Video-Player mit Zustimmung, Mediathek-Filter, Zeitleiste, IBAN kopieren, Betreff für die Gemeinde-Einladung, Ticketauswahl mit Summe, Anmeldeblöcke je Ticket |
| `media/` | Hintergrundvideo (quer + hoch), Standbilder, Vorschaubilder von YouTube/Instagram/Facebook, Schriften mit Lizenztexten (`media/fonts/`), Kalenderdatei des Beispiels (`evangelisation-fulda-2027.ics`) |
| `vorschau/` | Bilder der ganzen Startseite (Deutsch am Computer und Handy, Französisch, Englisch), der Veranstaltungsübersicht und der beiden Veranstaltungsseiten (je Computer und Handy), des Mitgliedsantrags und der Datenschutzerklärung |
