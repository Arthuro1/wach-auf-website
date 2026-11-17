# Neues Design für wach-auf.com – Übergabe an die Website-Betreuung

Dieser Ordner enthält einen **Entwurf** für eine modernere, lebendigere Startseite von Wach Auf e.V.
sowie neue Seiten für Mitgliedsantrag, Impressum und Datenschutzerklärung – alles auf Deutsch, Französisch und Englisch.
Er ist ein statischer Prototyp (HTML, CSS, JavaScript) und noch **nicht** in WordPress eingebaut.
Die Live-Seite wurde nicht verändert.

> ⚠️ <mark>Gelb markiert</mark> = muss noch geprüft oder geklärt werden, bevor die neue Seite online geht.

## So siehst du dir den Entwurf an

1. ZIP-Datei entpacken.
2. `index.html` doppelklicken – die Seite öffnet sich im Browser.
   Internet wird gebraucht: einige Fotos kommen von wach-auf.com. Die Schriften liegen jetzt im Ordner `media/fonts/`.
3. Im Ordner `vorschau/` liegen Bilder der ganzen Seite (Computer und Handy) zum schnellen Weiterleiten.

## Was sich ändert

- **Kopfbereich mit echtem Konferenz-Video:** stummer Ausschnitt (24 s) aus dem Highlight-Reel
  der Erweckungskonferenz Fulda 2024 (Facebook), ohne Einblendungen, als Schleife. Eigene Version
  im Hochformat fürs Handy. Mit Pause-Knopf; bei „weniger Bewegung“ startet es nicht von selbst.
- **Über uns:** Video „Wer sind wir?“ (YouTube, 2:48) als Karte über dem Gebetsfoto.
- **Unsere Geschichte („Wo alles begann“):** Gebetsnacht am 27. Januar 2001 in Magdeburg, Zeitleiste bis heute,
  die zwei Gründer-Interviews (2018) mit je einem Zitat und ein Dank an die Gründer. Namen werden bewusst nicht genannt.
  „Unsere Geschichte“ steht im Menü und im Footer; mit sechs Menüpunkten und Sprachwahl klappt das Menü unter 1240 px ein.
  ⚠️ <mark>**Bitte prüfen:** Zitate und Angaben (Februar 2001 zu viert, Juli 2001 Stuttgart mit 25, 2002 fast 100) stammen aus
  automatischen YouTube-Untertiteln und sollten mit den Videos bzw. den Gründern abgeglichen werden.</mark>
- **Jahresthema 2026** „Ausgerüstet zur Alltagsmission“ mit der Grafik von Instagram.
- **Zeugnisse:** drei Reels (Joel, Vulon, Mitglieder) im Hochformat, abspielbar auf der Seite.
- **Veranstaltungen:** Newsletter-Hinweis, solange kein Termin feststeht, daneben die letzte
  Gebetskonferenz (Oktober 2026) mit Plenum 1 – und darunter eine **Zeitleiste** der Konferenzen
  2019–2026 mit Thema, Ort und Video.
- **Mediathek:** 15 ausgewählte YouTube-Videos in fünf Themen (Lobpreis, Tanz & Pantomime,
  Licht in der Stadt, Interviews, Lehre), Button zu allen Videos auf YouTube.
- **Instagram-Leiste:** die sechs neuesten Beiträge, jeder verlinkt auf Instagram.
- **Instagram** ist jetzt auch im Footer verlinkt.
- Einheitliche Farben und Schriften: Nachtblau `#161A44`, Gold aus dem Logo `#F6A805`,
  Morgenlicht `#F2F4FA`, Text `#15183A`; Archivo (Überschriften) und Source Serif 4 (Fließtext).
- Durchgehend „du“ als Anrede, auf dem Handy und mit Tastatur bedienbar.

## Drei Sprachen: Deutsch, Französisch, Englisch

- **Drei Fassungen** jeder Seite: Deutsch im Hauptordner (die Vorlage), Französisch in `fr/`, Englisch in `en/`.
  Oben rechts steht die Sprachwahl **DE | FR | EN**, auch auf dem Handy sichtbar.
  Im Kopf der Seiten stehen `hreflang`-Angaben, damit Suchmaschinen die richtige Sprache zeigen.
- **Umsetzung in WordPress:** z. B. mit dem Plugin **Polylang** (kostenlos) oder WPML / TranslatePress,
  Adressen `/fr/` und `/en/`. Die fertigen Texte stehen in den beiden Dateien und können übernommen werden.
- **Französisch** mit „vous“, Bibelverse nach Louis Segond (1910); **Englisch** nach der King James Version – beide gemeinfrei.
- Die Videos gibt es nur auf Deutsch – das steht jeweils dabei („en allemand“ / „in German“).
- Bei Impressum und Datenschutzerklärung steht in FR/EN: **nur die deutsche Fassung ist rechtlich verbindlich.**
- ⚠️ <mark>Beim Einbau in WordPress auch die Plugin-Einstellungen prüfen: Kein Plugin darf wieder Google Fonts oder Tracking nachladen.</mark>
- Kleine Texte, die das Skript schreibt (z. B. „Besuch in Bonn anfragen“), stehen in `script.js` oben in drei Sprachen.
- [ ] ⚠️ <mark>**Übersetzungen gegenlesen lassen** (Muttersprachler), besonders das Motto
      „Fortifier l’Église. Transformer le pays.“ / „Strengthen the church. Change the nation.“
      und Begriffe wie „cellule de réveil“ / „revival cell“.</mark>
- [ ] ⚠️ <mark>**Bestätigen:** Der französische Kontakttext lädt ein, „en français“ zu schreiben – stimmt das so?</mark>
- [ ] Künftig jede Änderung in allen drei Sprachen pflegen.

## Datenschutz bei Videos (wichtig)

- **Videos laden erst nach Klick.** Vorher erscheint ein Hinweis, dass Daten an YouTube bzw.
  Instagram übertragen werden („Zwei-Klick-Lösung“). YouTube läuft über `youtube-nocookie.com`.
  Besucher können „künftig direkt abspielen“ wählen (wird im Browser gespeichert).
- **Vorschaubilder liegen lokal** im Ordner `media/` – beim bloßen Ansehen der Seite geht nichts an Google oder Meta.
- In WordPress lässt sich das Gleiche z. B. mit dem Plugin **Embed Privacy** umsetzen.
- [x] **Schriften lokal eingebunden** (Archivo und Source Serif 4, OFL-Lizenz, in `media/fonts/`) – kein Abruf bei Google mehr.
- [ ] ⚠️ <mark>**Einverständnis der Personen** in den Zeugnis-Videos klären, dass ihr Video auch auf der Website erscheint.</mark>

## Neue Seiten: Mitgliedsantrag, Impressum, Datenschutzerklärung

- **`mitglied-werden.html`** – Mitgliedsantrag mit denselben Feldern und `name`-Attributen wie das bisherige
  Contact-Form-7-Formular (Vorname, Nachname, E-Mail, Geburtstag, Adresse, PLZ, Ort, Bundesland, Land, zwei Häkchen).
  Der Einwilligungstext nennt jetzt „Wach Auf e.V.“ statt „GK“. Kontakt für Fragen: info@wach-auf.com (aus der Datenschutzerklärung).
- **`impressum.html`** – **Entwurf**, weil es bisher kein Impressum gibt. Übernommen aus der Datenschutzerklärung:
  Anschrift Prieskamp 1, 31275 Lehrte, E-Mail info@wach-auf.com; Vorstand von der Über-uns-Seite.
  - [ ] ⚠️ <mark>Gelb markiert und vom Vorstand zu ergänzen bzw. bestätigen: **Registergericht, Registernummer,
        Anschrift des Vereins, Vertretungsberechtigung laut Satzung.**</mark>
- **`datenschutz.html`** – **neue Datenschutzerklärung** (Stand November 2026, Entwurf), in einfacher Sprache und
  passend zu dem, was die Website und der Verein tatsächlich tun. Ersetzt den alten Generator-Text von 2021.

### Neue Datenschutzerklärung – was drinsteht

- Hosting und E-Mail bei **All-Inkl.com** (aus DNS und Mailserver ermittelt), Server-Protokolle, TLS.
- **Keine** Analyse-, Werbe- oder Tracking-Cookies (auf der Live-Seite ist auch keines eingebunden).
- Schriften, Bilder und Videos vom **eigenen Server**; YouTube (youtube-nocookie) und Instagram erst nach Klick,
  gespeicherte Video-Zustimmung im Browser (localStorage, § 25 TDDDG).
- Kontaktformular (Contact Form 7), **Mitgliedschaft** inkl. Hinweis auf **besonders geschützte Daten
  (Religion, Art. 9 Abs. 2 lit. d DSGVO)**, Spenden (Freikirchen.Bank, PayPal), Newsletter per normaler E-Mail,
  Anmeldung zu Veranstaltungen (Website und/oder Google Forms), Fotos und Videos von Veranstaltungen,
  Social-Media-Auftritte (gemeinsame Verantwortung mit Meta für Insights), Rechte inkl. Beschwerderecht.

### Vom Vorstand zu bestätigen (gelb markiert)

- [ ] ⚠️ <mark>Anschrift des Vereins (bisher Prieskamp 1, 31275 Lehrte) und damit die zuständige Aufsichtsbehörde
      (eingetragen: Landesbeauftragte für den Datenschutz Niedersachsen).</mark>
- [ ] ⚠️ <mark>Wie lange All-Inkl die Server-Protokolle aufbewahrt, und ob der **Vertrag zur Auftragsverarbeitung** mit
      All-Inkl abgeschlossen ist (im Kundenmenü KAS abschließbar).</mark>
- [ ] ⚠️ <mark>Wo die Mitgliederdaten gespeichert werden (Programm/Ort).</mark>
- [ ] ⚠️ <mark>Newsletter: Bestätigungs-E-Mail nach der Anmeldung und Versand in **Bcc** – bitte so umsetzen.</mark>
- [ ] ⚠️ <mark>Veranstaltungen: Website-Anmeldung, Google Forms oder beides? Löschfrist für Anmeldedaten.</mark>
- [ ] ⚠️ <mark>Prüfen, ob Google und Meta weiterhin unter dem **EU-US Data Privacy Framework** zertifiziert sind.</mark>
- [ ] ⚠️ <mark>Einverständnis der Personen in Zeugnis-Videos einholen (so steht es jetzt in der Erklärung).</mark>
- [ ] ⚠️ <mark>Vor dem Veröffentlichen **rechtlich prüfen lassen** – die Erklärung ist ein sorgfältiger Entwurf, keine Rechtsberatung.</mark>

## Umsetzung in WordPress

Die Seite läuft mit **Flatsome** (plus Child-Theme), **Contact Form 7** und **The Events Calendar Pro**.
Zwei mögliche Wege:

1. **Im UX Builder von Flatsome nachbauen:** Abschnitte, Farben und Schriften nach `styles.css` übernehmen.
2. **Eigene Startseiten-Vorlage im Child-Theme:** Aufbau aus `index.html` als Page-Template,
   `styles.css` und `script.js` nur auf der Startseite einbinden. Näher am Entwurf.

Beim Einbau anbinden bzw. ersetzen:

- [ ] Kontaktformular → Contact Form 7 (Felder: Name, E-Mail, Betreff, Nachricht, Datenschutz-Häkchen).
      Das Betreff-Feld braucht die ID `c-subject` bzw. das Attribut `data-subject`, damit die Karte es ausfüllen kann.
- [ ] Newsletter-Formular → bestehender Newsletter-Dienst.
- [ ] Veranstaltungen → nächste Termine aus The Events Calendar; der Hinweis „Der nächste Termin
      steht noch nicht fest“ nur, wenn die Liste leer ist.
- [ ] ⚠️ <mark>„Mit PayPal spenden“ → echten PayPal-Spendenlink eintragen (zeigt im Entwurf noch auf /mitglied-werden/).</mark>
- [ ] Dateien aus `media/` in die Mediathek hochladen. Wenn das Medienteam die **Originaldatei**
      des Fulda-Videos hat: daraus neu exportieren (1280 px breit, stumm, MP4) – noch schärfer.

## So bleibt die Seite lebendig

- **Neues Video oder Reel:** in `index.html` eine bestehende Karte kopieren, Video-ID und Titel
  ändern, Vorschaubild nach `media/` legen. YouTube-Vorschaubilder gibt es unter
  `https://i.ytimg.com/vi/VIDEO-ID/maxresdefault.jpg`.
- **Nach jeder Konferenz:** einen Eintrag vorn in die Zeitleiste setzen und 1–3 Zeugnisse tauschen.
- **Instagram-Leiste:** alle paar Wochen die sechs Bilder durch die neuesten Beiträge ersetzen.

## Dringend, unabhängig vom Design

- [ ] **Impressum fehlt** auf der Live-Seite (§ 5 DDG, `/impressum/` liefert 404). Entwurf liegt als `impressum.html` bei.
- [ ] **Mitgliedsformular:** Im Einwilligungstext der Live-Seite steht „GK“ statt „Wach Auf e.V.“ (im Entwurf korrigiert).
- [ ] **„Blogs“** zeigt nur „Demnächst verfügbar“ – aus dem Menü nehmen, bis es Beiträge gibt.
- [ ] **Veranstaltungsseite** sagt „keine Veranstaltungen“, obwohl auf Instagram Konferenzen angekündigt wurden –
      Termine künftig auch im Kalender der Website eintragen.

## Tippfehler auf der aktuellen Seite

- Startseite: „Mehr **Efahren**“ → „Mehr erfahren“
- Über uns: „dass **dir** Kirche“ → „dass die Kirche“
- Über uns: „dass Gott **seine Seine** Herrschaft“ → „dass Gott seine Herrschaft“
- Über uns: „Wach Auf ist vier Regionen untergegliedert“ → „Wach Auf ist **in** vier Regionen untergliedert“
- Über uns: „**Wach Nord**“ → „Wach Auf Nord“
- Über uns: „Berater für **interkulturellen** Fragen“ → „Berater für interkulturelle Fragen“
- Kontakt: „Kontaktieren **sie** uns **!**“ → „Kontaktieren Sie uns!“ (bzw. „Schreib uns“)
- YouTube: „ERWECKUNGSKONFERENZ **GELSENKICHEN**“ → „Gelsenkirchen“

## Bitte vom Vorstand klären

- ⚠️ <mark>Startseite nennt **7 Gebetshäuser**, „Über uns“ **8 Erweckungszellen in 8 Städten**. Der Entwurf verwendet die 8 Städte.</mark>
- ⚠️ <mark>**Zeitleiste prüfen:** Thema 2019 („Was hast du da in deiner Hand?“, aus dem Rückblick-Video abgeleitet),
  Datum der Konferenzen Fulda 2023 und Fulda 2025 sowie der Retraite in Bonn 2026.</mark>
- ⚠️ <mark>Vereinssitz „**Boxenheim**“ – Schreibweise prüfen (im Entwurf vorerst weggelassen).</mark>
- ⚠️ <mark>Anrede **du oder Sie** auf Deutsch? (Französisch nutzt „vous“, Englisch „you“.)</mark>
- ⚠️ <mark>Besseres **Porträtfoto von Stéphane** (bisher ein rundes YouTube-Profilbild).</mark>

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Aufbau und Texte der Startseite (Deutsch) |
| `mitglied-werden.html`, `impressum.html`, `datenschutz.html` | Mitgliedsantrag, Impressum (Entwurf), Datenschutzerklärung |
| `fr/`, `en/` | Französische und englische Fassung aller vier Seiten |
| `styles.css` | Farben, Schriften, Layout (mit Kommentaren) |
| `script.js` | Menü, Karte, Video-Player mit Zustimmung, Mediathek-Filter, Zeitleiste, IBAN kopieren |
| `media/` | Hintergrundvideo (quer + hoch), Standbilder, Vorschaubilder von YouTube/Instagram/Facebook, Schriften (`media/fonts/`) |
| `vorschau/` | Bilder der Startseite (Deutsch am Computer und Handy, Französisch, Englisch) und des Mitgliedsantrags |
