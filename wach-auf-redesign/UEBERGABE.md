# Neues Design für wach-auf.com – Übergabe an die Website-Betreuung

**Stand:** 19. 11. 2026 · **Rückfragen und Rückmeldungen** bitte an Arthur, der den Entwurf erstellt hat. Er bleibt bis
zum Livegang Ansprechpartner und pflegt den Entwurf. Bei ihm liegen außerdem sein Arbeitsordner `tools/` mit
Hilfsskripten und Originalfotos (nicht in diesem Paket; wo unten `tools/…` steht, ist dieser Ordner gemeint) und die
passwortgeschützte **Vorschau**: eine Kopie dieses Entwurfs im Netz mit der **Prüfliste** `pruefen.html` zum Abhaken
(Zugang bei Arthur).

Dieser Ordner enthält einen **Entwurf** für eine modernere, lebendigere Startseite von Wach Auf e.V.
sowie neue Seiten für Mitgliedsantrag, Impressum und Datenschutzerklärung – alles auf Deutsch, Französisch und Englisch.
Er ist ein statischer Prototyp (HTML, CSS, JavaScript) und noch **nicht** in WordPress eingebaut.
Die Live-Seite wurde nicht verändert.

> ⚠️ <mark>Gelb markiert</mark> = muss noch geprüft oder geklärt werden, bevor die neue Seite online geht. In einem
> einfachen Texteditor ist das Gelb nicht zu sehen – gemeint sind dann die Stellen mit ⚠️.
>
> ✓ **Bestätigt** = in einer Rückmeldung zur Vorschau mit „passt“ beantwortet (Name und Datum stehen dabei).

## Reihenfolge

1. **Sofort möglich**, unabhängig vom neuen Design: die Punkte unter „Dringend, unabhängig vom Design“ und die
   „Tippfehler auf der aktuellen Seite“ (beide Abschnitte weiter unten). Das Impressum aber erst, wenn Sitz,
   Registergericht und Registernummer ergänzt, Anschrift und Vertretung bestätigt sind und Cedric einverstanden ist,
   darin genannt zu werden – am besten vorher auch rechtlich prüfen lassen.
2. **Das neue Design** erst einbauen, wenn der Vorstand es freigegeben hat, und erst online stellen, wenn die gelben
   Punkte geklärt sind. Am besten zuerst in einer nicht öffentlichen Testkopie von WordPress (z. B. mit Passwortschutz),
   nicht direkt auf der Live-Seite.

## Bitte noch nicht

- Die **NEW-FIRE-Fotos** (`media/newfire-2024-…`) nicht in die WordPress-Mediathek hochladen: Dateien dort sind sofort
  über ihre Adresse öffentlich abrufbar, und die Erlaubnis der Fotografen fehlt noch. Aus demselben Grund diesen Ordner,
  die ZIP-Datei und die Bilder in `vorschau/` nur intern weitergeben.
- **Impressum und Datenschutzerklärung** nicht mit gelben Markierungen oder Entwurfshinweisen veröffentlichen.
- Die **HTML-Kommentare** (`<!-- … -->`) nicht nach WordPress übernehmen: Sie enthalten interne Notizen (Quellen,
  offene Fragen) und wären im Seitenquelltext für alle lesbar.
- Die **Formulare** des Entwurfs nicht 1:1 übernehmen: Sie schicken nichts ab, sie sind nur zum Ansehen. In WordPress
  Contact Form 7 bzw. den Newsletter-Dienst anbinden (siehe „Umsetzung in WordPress“).
- Die zwei Links auf **czh.de** erst übernehmen, wenn die Website des Christlichen Zentrums Hannover wieder sauber ist
  (siehe „Website des Christlichen Zentrums Hannover gehackt“).

## Offene Punkte auf einen Blick

Wer ist dran? Die Einzelheiten stehen weiter unten bei den Stellen mit ⚠️.

- **Vorstand**
  - das neue Design freigeben
  - fürs Impressum: Vereinssitz, Registergericht und Registernummer; Anschrift (davon hängt auch die zuständige
    Datenschutz-Aufsichtsbehörde ab) und Vertretung laut Satzung
  - für die Datenschutzerklärung: bei All-Inkl die Speicherdauer der Server-Protokolle und den Vertrag zur
    Auftragsverarbeitung; wo die Mitgliederdaten gespeichert werden; Newsletter (Bestätigungs-E-Mail, Versand in Bcc);
    Anmeldung zu Veranstaltungen und Löschfrist; ob Google und Meta noch unter dem EU-US Data Privacy Framework
    zertifiziert sind (oder den Juristen fragen)
  - Angaben auf der Startseite: 7 Gebetshäuser oder 8 Erweckungszellen; Konferenz in Heilbronn (Juli 2026); Gebet in
    Essen-Kettwig (Oktober 2018); Instagram-Konto @licht_in_der_stadt; bei den genannten Gemeinden nachfragen, ob sie so
    genannt werden möchten; echter PayPal-Spendenlink
  - schriftlich festhalten, wer die Einverständnisse eingeholt hat
- **Cedric:** zustimmen, dass er im Impressum als Verantwortlicher für den Inhalt genannt wird. Außerdem, aber keine
  Voraussetzung für den Livegang: das Christliche Zentrum Hannover auf seine gehackte Website hinweisen.
- **Leonel:** Gemeinde im Steckbrief – VitaKirche statt „Kirche für Bonn (KFB)“.
- **Jemand von Wach Auf mit Kontakt zu NEW FIRE:** die Fotografen Julia Althoff und @holgerkayser sowie NEW FIRE /
  Gemeinsam für Essen e.V. um Erlaubnis für die zehn Fotos bitten.
- **Muttersprachler FR und EN:** Übersetzungen gegenlesen.
- **Jurist:** Impressum und Datenschutzerklärung prüfen, auch ob die Angabe nach § 18 Abs. 2 MStV nötig ist.
- **Prüfer aus dem Team:** Darstellung und Bedienung auf den eigenen Geräten testen. Noch
  ungetestet sind das Hintergrundvideo (auch auf dem iPhone) und die Links zu anderen Websites.
- **Website-Betreuung:** sofort die Punkte unter „Dringend, unabhängig vom Design“ und die Tippfehler; später der Einbau
  in WordPress (siehe „Umsetzung in WordPress“) mit Plugins ohne Google Fonts und Tracking; vor dem Livegang prüfen, ob
  czh.de wieder sauber ist.

Für den Livegang nicht nötig: wer künftig alle drei Sprachen pflegt (Vorstand) und die Originaldatei von Stéphanes Foto.

## Rückmeldungen aus der Vorschau

- **Paul, 18. 11. 2026** (Prüfliste der Vorschau, Version c52b2fb mit den Änderungen vom selben Tag): 20 von 43 Punkten mit „passt“
  beantwortet, kein Problem gemeldet, keine Anmerkungen.
  - **Damit geklärt:** „Wo alles begann“ (Angaben und Zitate), Zeitleiste der Konferenzen, Kasten „Gemeinden unserer
    Mitglieder“ (bleibt bei den Beispielen), der NEW-FIRE-Satz „Im Endspurt stand unser Lobpreisteam auf der Bühne“,
    der französische Kontakttext, die Anrede „du“; außerdem: Die NEW-FIRE-Fotos zeigen euer Lobpreisteam und die
    Abgebildeten sind einverstanden, die Personen in den Zeugnis-Videos und in den fünf NRW-Videos sind einverstanden,
    Stéphanes neues Porträtfoto ist freigegeben. Wer diese Einverständnisse wann eingeholt hat, ist noch schriftlich
    festzuhalten (siehe „Vom Vorstand zu bestätigen“).
  - **Zugestimmt, aber noch offen:** Wer künftig jede Änderung in allen drei Sprachen nachträgt (es ist noch kein Name
    genannt). Das Impressum soll bald online – dafür fehlen noch Sitz, Registergericht und -nummer; Anschrift und
    Vertretung sind noch zu bestätigen.
  - **Darstellung und Bedienung:** Die acht Punkte, die Paul ausprobiert hat, liefen bei ihm ohne Fehler (Gerät und
    Browser nicht angegeben). Hintergrundvideo und Links zu anderen Websites hat er nicht bewertet.
  - Nicht beantwortet sind u. a. die Fragen zu den Erweckungszellen, zu Heilbronn, zum Gebet in Essen-Kettwig 2018, zu
    Leonels Gemeinde, zum PayPal-Link, zur Erlaubnis der NEW-FIRE-Fotografen und alle Angaben für Impressum und
    Datenschutz.
  - Die Prüfliste der Vorschau zeigt seit dem 19. 11. 2026 nur noch die zehn wichtigsten offenen Fragen: Erweckungszellen,
    Heilbronn, „Licht in der Stadt, Essen“, PayPal-Link, Erlaubnis für die NEW-FIRE-Fotos; fürs Impressum Sitz und
    Register, Anschrift und Vertretung; für die Datenschutzerklärung der Vertrag mit All-Inkl und der Speicherort der
    Mitgliederdaten. Geklärte Punkte, die Punkte, denen Paul zugestimmt hat, und alle übrigen offenen Punkte stehen
    dort nicht mehr. Sie bleiben in diesem Dokument und in `tools/staging_checklist.py`.

## So siehst du dir den Entwurf an

1. ZIP-Datei entpacken.
2. `index.html` doppelklicken – die Seite öffnet sich im Browser.
   Internet wird gebraucht: einige Fotos kommen von wach-auf.com. Die Schriften liegen jetzt im Ordner `media/fonts/`.
   **Videos:** So geöffnet, zeigt YouTube beim Abspielen „Fehler 153“, weil YouTube nur auf Seiten mit einer Webadresse
   abspielt (getestet am 18. 11. 2026). Das ist kein Fehler des Entwurfs: Über einen Webserver geöffnet, laufen dieselben
   Videos, und auf der Website sollte das genauso sein. Instagram-Videos laufen auch per Doppelklick. Um die
   YouTube-Videos zu sehen, die Vorschau nutzen oder den entpackten Ordner über einen kleinen Webserver öffnen, z. B. mit
   Python: im Ordner `python -m http.server 8000 --bind 127.0.0.1` ausführen, dann im Browser http://127.0.0.1:8000
   aufrufen.
3. Im Ordner `vorschau/` liegen Bilder der ganzen Seite, Stand 18. 11. 2026: Startseite am Computer und am Handy, auf
   Französisch und Englisch, dazu Mitgliedsantrag und Datenschutzerklärung. Zum schnellen Ansehen – bitte nur intern
   weitergeben (siehe „Bitte noch nicht“).

## Was sich ändert

- **Kopfbereich mit echtem Konferenz-Video:** stummer Ausschnitt (24 s) aus dem Highlight-Reel
  der Erweckungskonferenz Fulda 2024 (Facebook), ohne Einblendungen, als Schleife. Eigene Version
  im Hochformat fürs Handy. Mit Pause-Knopf; bei „weniger Bewegung“ startet es nicht von selbst.
- **Über uns:** Video „Wer sind wir?“ (YouTube, 2:48) als Karte über dem Gebetsfoto.
- **Unsere Geschichte („Wo alles begann“):** Gebetsnacht am 27. Januar 2001 in Magdeburg, Zeitleiste bis heute,
  die zwei Gründer-Interviews (2018) mit je einem Zitat und ein Dank an die Gründer. Namen werden bewusst nicht genannt.
  „Unsere Geschichte“ steht im Menü und im Footer; mit sechs Menüpunkten und Sprachwahl klappt das Menü unter 1240 px ein.
  ✓ **Bestätigt (Paul, 18. 11. 2026):** Zitate und Angaben (Februar 2001 zu viert, Juli 2001 Stuttgart mit 25, 2002 fast
  100) stammen aus automatischen YouTube-Untertiteln; in der Rückmeldung zur Vorschau mit „passt“ bestätigt.
- **Inhalte der bisherigen Über-uns-Seite übernommen** (Reiter Über, Vision, Strategie, Aufbau):
  - Vision: „mächtiger Wind der Erweckung“, neue Karten **Unser Motto** („Stärke die Kirche, verändere das Land!“ mit
    Begründung: Kirche bibeltreu, ihren Platz wieder einnehmen, Missionsbefehl) und **Unser Ziel** („Dass Gott seine
    Herrschaft in Deutschland aufrichtet“), darunter „Wir geben unser Ja zum Ruf Gottes“ mit dem ganzen Vers Jesaja 6,8
    nach der Elberfelder Bibel wie auf der alten Seite (mit Quellenangabe; FR Louis Segond, EN King James).
  - Erweckungszellen: Sie befassen sich gründlich mit der geistlichen Lage ihrer Stadt und suchen Wege, ihre Ortsgemeinden
    neu zu beleben; dazu der Kasten **„Ein Wächter für deinen Ort“** (Verantwortung für den eigenen Wohnort).
  - Regionen, acht Städte und Treffen ein- bis viermal im Monat standen schon im Entwurf.
  - Wer **Essen** oder **Dortmund** anklickt, sieht im Kasten der Stadt zusätzlich ein Video der Zelle vom
    Regionaltreffen NRW am 20. 1. 2018 in Dortmund (Lobpreis der Zelle Essen, Tanz der Zelle Dortmund; Kanal der Region
    NRW, siehe unten). Weitere Städte bekommen ein Video, indem man am Stadt-Knopf `data-cell-video="youtube:VIDEO-ID"`
    und einen Titel in `data-title` einträgt.
  - ⚠️ <mark>**Vereinssitz klären:** Die alte Seite sagt „eingetragener Verein mit Sitz in **Boxenheim**“. Einen Ort dieses
    Namens gibt es nicht (ähnlich: Bockenheim an der Weinstraße, Bobenheim-Roxheim …), und im Netz ist kein
    Vereinsregistereintrag zu finden. Deshalb steht der Sitz noch nicht auf der neuen Seite. Bitte den richtigen Sitz,
    das Registergericht und die Registernummer nennen – sie werden auch fürs Impressum gebraucht.</mark>
- **Neuer Abschnitt „Gemeinsam mit Gemeinden vor Ort“** (`#gemeinden`, zwischen Erweckungszellen und Veranstaltungen,
  verlinkt aus „Über uns“ und im Footer als „Mit Gemeinden“): Lobpreis-Foto, fünf Karten mit belegten Beispielen (die
  neueste Gastgeberin, Kirche 62, über zwei Spalten), der Kasten **„Gemeinden unserer Mitglieder“** (als Beispiele die fünf Gemeinden des heutigen Leitungsteams – dieselben,
  die in den Steckbriefen stehen) und der Aufruf
  **„Lade uns in deine Gemeinde ein“** (füllt im Kontaktformular den Betreff „Einladung in unsere Gemeinde“ aus).
  Jede genannte Gemeinde ist mit ihrer Website verlinkt (alle Adressen am 18. 11. 2026 aufgerufen und geprüft). Der
  Instagram-Rückblick der Kirche 62 öffnet sich wie die anderen Reels im Video-Fenster mit Zustimmung:
  https://www.instagram.com/reel/DeIBSZNuamj/ (gepostet am 5. 10. 2026).
  Gesucht wurde auf Instagram, Facebook, YouTube und im Netz; jede Angabe wurde ein zweites Mal an der Quelle geprüft:

  | Karte | Beleg |
  |---|---|
  | Kirche 62, Gelsenkirchen (ev. Freikirche, Mülheimer Verband): Gastgeberin im April und Oktober 2026 | Instagram @wach_auf_e.v („Kirche 62 in Gelsenkirchen öffnet uns ihre Tür vom 16. bis zum 19. April 2026“); wach-auf.com/events/wach-auf-gebetskonferenz/ (1.–4. 10. 2026, Kirche 62); Reel von @kirche62_gelsenkirchen („Abschluss einer wunderbaren Gebetskonferenz mit @wach_auf_e.v“, instagram.com/reel/DeIBSZNuamj/); kirche62.de |
  | Jesus Haus Gemeinde, Fulda (ev.-charismatisch, BFP): Gastgeberin 27. 2.–2. 3. 2025 | Beschreibung des Einladungsvideos „Feurig für sein Werk“ (YouTube ErOewM3Jh-0); jhg-fulda.de/wersindwir |
  | Revival Church Germany, Heilbronn: Konferenz 24.–26. 7. 2026 „in Zusammenarbeit mit Wach auf! e.V.“ (Regionen HRS und Süd) | Veranstaltungsportal cvents.ch („Diese Konferenz ist eine Zusammenarbeit mit Wach auf! e.V.“); revival-church.de (Wimpfener Weg 16, Heilbronn) |
  | Licht in der Stadt, Essen: Oktober 2018 Gebet mit EFG und FeG Kettwig; Mai 2019 „gemeinsame Aktion von Wach Auf e.V., Gemeinsam für Essen und die evangelische Allianz“ | Lokalkompass-Artikel „Christen aus Kamerun bei der Freien evangelischen Gemeinde Kettwig“ von Markus Tillmann, 17. 10. 2018 (lokalkompass.de/essen-kettwig/c-ueberregionales/christen-aus-kamerun-bei-der-freien-evangelischen-gemeinde-kettwig_a1007412 – heute offline: lokalkompass.de leitet auf wvw-anzeigenblaetter.de um, dort 404; kein Internet-Archive- oder archive.today-Abzug; Volltext gelesen in einer Kopie von Common Crawl vom 22. 1. 2019); Beschreibung des Trailers (YouTube DhSHQTPwOiM: „Eine gemeinsame Aktion von: Wach Auf e.V., Gemeinsam für Essen und die evangelische Allianz.“); Interviews „Essen – LidS2019“ mit Arno Backhaus und Bastian Decker |
  | Christliches Zentrum Hannover: Workshop „Glauben im Alltag weitergeben“ mit Geschwistern von Wach Auf, danach Straßeneinsatz (April 2021) | czh.de (Beitrag vom 24. 4. 2021: „… von einigen Geschwistern von „Wach auf!“ unterstützt“) |
  | Gemeinden unserer Mitglieder (Beispiele: die Gemeinden des heutigen Leitungsteams): Christliches Zentrum Hannover (czh.de), VitaKirche Bonn (früher Kirche für Bonn, FeG; vitakirche-bonn.de), Every Nation Kirche Berlin (everynationberlin.org), Centrum Lebendiges Wort (CLW) in **Bonn**-Bad Godesberg (BFP; clwbonn.de), EFG Pforzheim (efg-pforzheim.de) | bisherige Über-uns-Seite; efg-pforzheim.de/ueber-uns (Stéphane Tchangang: Pastor und Ältester); vitakirche-bonn.de („Was als Kirche für Bonn begann, lebt als VitaKirche weiter“); clwbonn.de/impressum (CLW – Freie Christengemeinde Bonn e.V., Quellenstr. 17, 53177 Bonn) |

  **Links in der Karte „Licht in der Stadt, Essen“** (alle am 18. 11. 2026 aufgerufen und zweimal unabhängig geprüft):
  „Gemeinsam für Essen“ → https://gemeinsam-fuer-essen.jimdosite.com/ (Impressum: Gemeinsam für Essen e.V., Vereinsregister
  Essen VR 5453; die alte Adresse gemeinsam-fuer-essen.de zeigt keine Website mehr; die Jimdo-Seite sperrt manche
  automatischen Linkprüfer mit 403 aus, im Browser lädt sie). „Evangelischen Allianz“ → https://ev-allianz-essen.de/ (die
  Ortsallianz Essen; die Deutsche Evangelische Allianz verweist für Essen auf diese Seite; die Gemeinsam-für-Essen-Seite
  nennt die Allianz Essen als eines ihrer Netzwerke). „Licht in der Stadt auf Instagram“ → https://www.instagram.com/licht_in_der_stadt/
  (auf Wunsch des Vereins). Die Website-Texte beider Organisationen sind deutsch; in FR/EN tragen die Links `hreflang="de"`.
  ⚠️ <mark>**Instagram-Konto bestätigen:** Das Profil @licht_in_der_stadt nennt keinen Namen, nur „Gebet für unsere Stadt
  Essen“, und verweist nicht auf Wach Auf; Wach Aufs YouTube-Kanal „Licht in der Stadt“ und wach-auf.com verlinken es nicht.
  Die Ev. Allianz Essen beschreibt „Licht in der Stadt“ als überkonfessionelle, internationale Gebetsgruppe, unterstützt von
  der Allianz und „Gemeinsam für Essen“ (ev-allianz-essen.de/gebetstreffen/gebet-fuer-stadtteile/). Auch „Gemeinsam für
  Essen“ nennt ein wöchentliches Zoom-Gebet „Licht in der Stadt“; beide Seiten erwähnen Wach Auf nicht. Bitte bestätigen, dass
  das Konto zu Wach Auf gehört bzw. so verlinkt werden soll.</mark>
  Der Zeitungsbericht von 2018 ist nicht verlinkt, weil er nicht mehr öffentlich abrufbar ist (nur noch als Rohdaten-Kopie
  bei Common Crawl). Kurz der Inhalt: Mehr als 100 Christen aus Kamerun, die in Deutschland leben, kamen zu einer
  Gebetskonferenz nach Essen. Unter dem Motto „Licht in der Stadt“ wollten sie gemeinsam mit Essener Christen für die
  Stadt beten. Dazu gab es Gebetswanderungen in mehreren Stadtteilen, auch in Kettwig – dort mit der
  Evangelisch-Freikirchlichen und der Freien evangelischen Gemeinde (zitiert wird Ulrich Schmidt, Pastor der FeG). Den
  Abschluss in Kettwig bildeten ein Frühstück und ein internationaler Gottesdienst in der FeG am Steinweg. Wach Auf wird
  nicht genannt.

  **Wo die Zusammenarbeit am meisten zu sehen ist:** auf YouTube (Essen 2019 und Fulda 2025 nennen die Partner ausdrücklich)
  und auf Instagram (Kirche 62). Facebook war ohne Anmeldung nicht auswertbar. Die Websites der Gastgemeinden erwähnen
  Wach Auf bisher nicht. **Tipp:** Gastgebergemeinden in Beiträgen immer markieren und sie bitten, Termine auch bei sich zu
  verlinken – das macht die Zusammenarbeit von außen sichtbar.

  ⚠️ <mark>**Bitte bestätigen:** (1) dass die Heilbronner Konferenz im Juli 2026 wie angekündigt stattgefunden hat;
  (2) dass das Gebet in Essen-Kettwig im Oktober 2018 euer Einsatz war (der Zeitungsbericht nennt „Christen aus Kamerun“
  und das Motto „Licht in der Stadt“, aber nicht Wach Auf); (3) bei den genannten Gemeinden kurz nachfragen, ob sie so
  genannt werden möchten; (4) Leonels Gemeinde heißt inzwischen **VitaKirche** – in seinem Steckbrief steht noch
  „Kirche für Bonn (KFB)“. Das CLW liegt in Bonn-Bad Godesberg (laut Impressum), nicht in Sankt Augustin.</mark>

  ✓ **Gemeinden unserer Mitglieder – bestätigt (Paul, 18. 11. 2026):** Der Kasten nennt bewusst nur Beispiele – die
  Gemeinden des heutigen Leitungsteams, wie sie in den Steckbriefen stehen; so passt es. Wer später weitere Gemeinden
  nennen möchte (Name, Ort, Website), kann sie einfach in die Liste setzen. Die Gemeinden **früherer Leitungsteams** (2016–2021, aus alten Seiten von wach-auf.com im
  Internet Archive: Rheinkirche Düsseldorf/früher EFG Christophstraße, FeG Hanau, FeG Offenburg, FeG Paderborn,
  Christliches Zentrum VS) sind wieder von der Seite genommen: Ob sie noch stimmen, ist unsicher.

  ⚠️ <mark>**Website des Christlichen Zentrums Hannover gehackt:** Auf der Startseite von czh.de stehen unter „CZH News“
  Beiträge mit dem Titel „Hacked by CoupDeGrace“ (21. 8. und 21. 9. 2026, gesehen am 18. 11. 2026). Bitte Cedric bitten,
  der Gemeinde Bescheid zu geben, und vor dem Livegang prüfen, ob die Seite wieder sauber ist (sonst die zwei Links auf
  czh.de vorerst entfernen).</mark>

  Weitere Funde, die (noch) nicht auf der Seite stehen: Gebetskonferenz Paderborn 2013, Konferenz „Wonach Gott sucht“
  Fulda 2022/2023, Interview mit dem Evangelisten Friedhelm Appel (2018) und „Ein Abend im Bundestag“ mit Uwe Heimowski
  (Evangelische Allianz) auf YouTube. Für Fulda 2019 und 2024, Gelsenkirchen 2023 und Juni 2025 sowie Bonn 2022 und 2026
  war keine Gastgebergemeinde zu finden – wenn ihr sie kennt, ergänzt sie in der Zeitleiste oder als weitere Karte.
  Noch nicht zweimal geprüft (alte Seiten von wach-auf.com im Internet Archive): Das CLW Bonn war 2022 Ort der
  20-Jahr-Feier; die Kirche 62 war schon im November 2023 Gastgeberin von „ON FIRE“; in der Jesus Haus Gemeinde Fulda
  fanden auch 2020, 2023 und 2024 Veranstaltungen statt; Gloria International Ministries (Fulda) ist seit Dezember 2025
  als Veranstaltungsort angelegt. Ältere Gemeinden von Verantwortlichen (Blog 2009): Freie Christengemeinde Bremen,
  EFG Frankfurt-Nordwest, JEB-CityKirche Darmstadt, eine freie evangelische Gemeinde in Mainz, Wort Gottes Gemeinde
  Nürnberg, Internationale Jesus Gemeinde Erlangen; 2016 außerdem „Christen Gemeinde Freiburg“ (nicht eindeutig
  zuzuordnen). Partner von „Licht in der Stadt“ Magdeburg 2010: Scala Gemeinde, FeG Magdeburg, Christus-Gemeinde (EFG).
- **NEW FIRE Essen 2024 mit Fotostrecke** (im Abschnitt `#gemeinden`, unter den fünf Karten): Text links, rechts ein
  Fotobetrachter mit den **10 Fotos** aus dem gemeinsamen Instagram-Beitrag von @essen.newfire und @wach_auf_e.v
  (https://www.instagram.com/p/C1w_djIIqgK/, gepostet am 6. 1. 2024 um 17:27 Uhr). Großes Foto mit Pfeilen und Zähler
  („Foto 3 von 10“), darunter alle Vorschaubilder; auch mit Pfeiltasten und Wischen bedienbar. Ohne JavaScript öffnen die
  Vorschaubilder einfach das große Foto. Die Fotos liegen lokal (`media/newfire-2024-01.jpg` … `-10.jpg`, 1440 × 960,
  unverändert von Instagram, und `…-klein.jpg`, 360 × 240) – beim Ansehen der Seite geht nichts an Instagram.
  Originale in `tools/quellen/newfire-2024/`, erzeugt mit `tools/build_photos.py`.
  Jede Angabe wurde ein zweites Mal an der Quelle geprüft (18. 11. 2026):

  | Angabe auf der Seite | Beleg |
  |---|---|
  | NEW FIRE 2024: 5.–6. Januar, 18–18 Uhr, 24 Stunden Lobpreis, Anbetung und Gebet im Lighthouse Essen | lighthouse-essen.de/2024/01/05/new-fire-2023-24h-worship/ (Adresse: Liebigstr. 1, 45145 Essen; früher die katholische Kirche St. Mariä Geburt, heute Konferenzkirche ohne eigene Gemeinde); Website newfire-essen.de im Internet Archive (29. 2. 2024) |
  | „unter dem Dach von Gemeinsam für Essen“ | Lighthouse: „VERANSTALTER New Fire Essen unter dem Dach von Gemeinsam für Essen e.V.“; newfire-essen.de: „Wir stehen als Dienst unter dem Dach von ‚Gemeinsam für Essen‘, einem übergemeindlichen, christlichen Netzwerk“ (Impressum: Gemeinsam für Essen e.V., Vereinsregister Essen VR 5453) |
  | „mit dem wir schon den Einsatz 2019 gestaltet haben“ | derselbe Netzwerkname wie in der Karte „Licht in der Stadt, Essen“ (Mai 2019) |
  | Im Endspurt stand unser Lobpreisteam auf der Bühne; „Die Veranstalter schrieben dazu auf Instagram: ‚Endspurt – @wach_auf_e.v reißt die Hütte ab‘“ | Bildunterschrift des Beitrags („ENDSPURT — @wach_auf_e.v reißt die Hütte ab 🔥🔥🔥 NEW FIRE // 24 Stunden Lobpreis & Gebet …“; der gemeinsame Beitrag wurde laut Instagram von @essen.newfire geteilt) und das Reel C1w_dGEILut, das @essen.newfire allein eine halbe Minute später gepostet hat („ENDSPURT — @wach_auf_e.v reißt die Hütte ab. Kommt vorbei, bis 18 Uhr läuft NEW FIRE noch“) – beide etwa 33 Minuten vor Schluss. Beide standen auch im Instagram-Band auf newfire-essen.de (Internet Archive, 29. 2. 2024). |
  | Fotos: @julialthoff und @holgerkayser | „📸 @julialthoff @holgerkayser“ in der Bildunterschrift; Instagram-Profil „Julia Althoff \| Fotografin“; bei @holgerkayser ist nur der Name des Kontos bekannt |

  **Link:** Die Website **newfire-essen.de ist nicht mehr erreichbar** (Adresse löst nicht mehr auf, 18. 11. 2026). Darum
  verlinkt die Karte die Ankündigung beim Lighthouse Essen und den Instagram-Beitrag.

  ⚠️ <mark>**Vor dem Livegang klären:** **Erlaubnis der Fotografen** Julia Althoff (@julialthoff) und @holgerkayser
  sowie von NEW FIRE / Gemeinsam für Essen e.V., die Fotos auf wach-auf.com zu zeigen – eine eigene Website oder
  Kontaktseite der beiden war nicht zu finden, am einfachsten per Instagram-Nachricht fragen und dabei gleich die
  Originaldateien erbitten.</mark>
  ✓ **Bestätigt (Paul, 18. 11. 2026):** Die Fotos zeigen euer Lobpreisteam, und alle Abgebildeten sind einverstanden
  (auch die Besucherin auf Foto 8). Der Satz „Im Endspurt stand unser Lobpreisteam auf der Bühne“ und das Wort
  „Lobpreisteam“ passen so (die Quellen selbst sagen nur, dass @wach_auf_e.v im Endspurt „die Hütte abreißt“).

  Nicht auf die Seite genommen: Für NEW FIRE 2023 und 2025 (ebenfalls im Lighthouse) und andere Jahre war keine
  Teilnahme von Wach Auf zu finden; ein NEW FIRE 2026 war nicht zu finden. Die Veranstaltung „Wacht auf!“ mit David
  Hathaway im Lighthouse (19. 11. 2023) hat nichts mit Wach Auf e.V. zu tun.
- **Porträt von Stéphane Tchangang:** neues Foto (vor Bücherregal, weißes Hemd), ausgeschnitten aus einem runden
  Profilbild (Bildschirmfoto, 285 × 272 Pixel, `tools/quellen/stephane-profil.png`). Weil der Kreis Schultern und Kopf
  anschneidet, ist nur ein enger Ausschnitt möglich (`media/team-stephane.jpg`, 480 × 600, vergrößert) – etwas weicher
  als die anderen Porträts. ✓ **Freigegeben (Paul, 18. 11. 2026).** Eine Originaldatei liegt noch nicht vor; wenn
  Stéphane sie schickt, wird der Ausschnitt scharf und kann wie bei den anderen Porträts Kopf und Schultern zeigen.
  Das vorige Foto (vor Bäumen,
  `stephane_changa_profil_image.jpeg` aus der WordPress-Mediathek) liegt weiter in `tools/quellen/stephane.jpg`;
  `tools/build_photos.py` beschreibt, wie man zurückwechselt. In WordPress das Foto aus `media/team-stephane.jpg` einsetzen.
- **Jahresthema 2026** „Ausgerüstet zur Alltagsmission“ mit der Grafik von Instagram.
- **Zeugnisse:** drei Reels (Joel, Vulon, Mitglieder) im Hochformat, abspielbar auf der Seite.
- **Veranstaltungen:** Newsletter-Hinweis, solange kein Termin feststeht, daneben die letzte
  Gebetskonferenz (Oktober 2026) mit Plenum 1 – und darunter eine **Zeitleiste** der Konferenzen
  2019–2026 mit Thema, Ort und Video.
- **Mediathek:** 20 ausgewählte YouTube-Videos in fünf Themen (Lobpreis, Tanz & Pantomime,
  Licht in der Stadt, Interviews, Lehre), Button zu allen Videos auf YouTube.
  Fünf davon stammen vom **Kanal der Region NRW** (youtube.com/@nrwwach-auf3115, „Nrw Wach-auf“, 6 Videos, alle
  hochgeladen Januar bis Juni 2018) und stehen jeweils am Ende ihres Themas:

  | Video | Thema auf der Seite | Angabe laut Videobeschreibung |
  |---|---|---|
  | „Der einzige, dem meine Anbetung gilt“ (tfZDK2XxcDs, 4:26, nur 360p) | Lobpreis | „Wach-auf NRW Band in der Luisenstr. in Düsseldorf“, hochgeladen 30. 6. 2018 |
  | „L'Eternel est bon“ – Zelle Essen (Mt_zxuYlruI, 4:05) | Lobpreis | „Regionales Treffen 20.01.2018 in Dortmund“ |
  | „Lifehouse pantomime“ (ShHF0p0pA9s, 5:36) | Tanz & Pantomime | „Evangelisation in der Stadt Essen 2017“ |
  | „Pantomime (Warum vergiss man Jesus?)“ (ptIEeg23mjg, 5:41) | Tanz & Pantomime | „Evangelisation in der Stadt Essen 2017“ |
  | „Zelle Von Dortmund (Break every c)“ (bi5sXNT0S3o, 3:38, nur 360p) | Tanz & Pantomime | „Regionales Treffen 20.01.2018 Dortmund“ |

  Nicht übernommen: die 56-Sekunden-Einladung zur „Evangelisation in Wuppertal am 24.03.2018“ (pogfUVUP4uE) – ein
  abgelaufener Termin. Ihre Beschreibung enthält aber eine schöne Selbstbeschreibung von damals („überkonfessionell
  und multirassisch … weder eine Gemeinde, noch von irgendeiner abhängig … arbeiten eng mit den christlichen Gemeinden
  zusammen“), die zum Abschnitt „Über uns“ passt. Den Kanal selbst verlinkt die Seite nicht (seit 2018 still,
  17 Abonnenten). ✓ **Bestätigt (Paul, 18. 11. 2026):** Die Personen in diesen Videos sind einverstanden, dass die
  Aufnahmen auf der Website erscheinen.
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
- Die meisten Videos sind auf Deutsch. Bei gesprochenen Videos (Interviews, Lehre, Einsätze) steht das dabei
  („en allemand“ / „in German“). Lieder, Tanz und Pantomime haben keinen Hinweis; ein Lied (Zelle Essen,
  „L’Éternel est bon“) ist auf Französisch.
- Bei Impressum und Datenschutzerklärung steht in FR/EN: **nur die deutsche Fassung ist rechtlich verbindlich.**
- ⚠️ <mark>Beim Einbau in WordPress auch die Plugin-Einstellungen prüfen: Kein Plugin darf wieder Google Fonts oder Tracking nachladen.</mark>
- Kleine Texte, die das Skript schreibt (z. B. „Besuch in Bonn anfragen“), stehen in `script.js` oben in drei Sprachen.
- [ ] ⚠️ <mark>**Übersetzungen gegenlesen lassen** (Muttersprachler), besonders das Motto
      „Fortifier l’Église. Transformer le pays.“ / „Strengthen the church. Change the nation.“
      und Begriffe wie „cellule de réveil“ / „revival cell“.</mark>
- [x] ✓ **Bestätigt (Paul, 18. 11. 2026):** Der französische Kontakttext lädt ein, „en français“ zu schreiben – im Team
      kann jemand französische Nachrichten beantworten.
- [ ] Künftig jede Änderung in allen drei Sprachen pflegen. (Paul, 18. 11. 2026: „passt“ – wer das übernimmt, ist noch
      nicht genannt.)

## Datenschutz bei Videos (wichtig)

- **Videos laden erst nach Klick.** Vorher erscheint ein Hinweis, dass Daten an YouTube bzw.
  Instagram übertragen werden („Zwei-Klick-Lösung“). YouTube läuft über `youtube-nocookie.com`.
  Besucher können „künftig direkt abspielen“ wählen (wird im Browser gespeichert).
- **Vorschaubilder liegen lokal** im Ordner `media/` – beim bloßen Ansehen der Seite geht nichts an Google oder Meta.
- In WordPress lässt sich das Gleiche z. B. mit dem Plugin **Embed Privacy** umsetzen.
- [x] **Schriften lokal eingebunden** (Archivo und Source Serif 4, OFL-Lizenz, in `media/fonts/`) – kein Abruf bei Google mehr.
      Die Lizenztexte `OFL-Archivo.txt` und `OFL-Source-Serif-4.txt` liegen daneben und gehören zu den Schriftdateien.
- [x] ✓ **Einverständnis der Personen** in den Zeugnis-Videos, dass ihr Video auch auf der Website erscheint –
      bestätigt (Paul, 18. 11. 2026).

## Neue Seiten: Mitgliedsantrag, Impressum, Datenschutzerklärung

- **`mitglied-werden.html`** – Mitgliedsantrag mit denselben Feldern und `name`-Attributen wie das bisherige
  Contact-Form-7-Formular (Vorname, Nachname, E-Mail, Geburtstag, Adresse, PLZ, Ort, Bundesland, Land, zwei Häkchen).
  Der Einwilligungstext nennt jetzt „Wach Auf e.V.“ statt „GK“. Kontakt für Fragen: info@wach-auf.com (aus der Datenschutzerklärung).
- **`impressum.html`** – **Entwurf**, weil es bisher kein Impressum gibt. Übernommen aus der Datenschutzerklärung:
  Anschrift Prieskamp 1, 31275 Lehrte, E-Mail info@wach-auf.com; Vorstand von der Über-uns-Seite.
  - [ ] ⚠️ <mark>Gelb markiert und vom Vorstand zu ergänzen bzw. bestätigen: **Registergericht, Registernummer,
        Anschrift des Vereins, Vertretungsberechtigung laut Satzung.**</mark>
  - [ ] ⚠️ <mark>Der Entwurf nennt Cedric Poutong als „Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV“. Bitte mit
        ihm abstimmen, ob er so genannt werden möchte, und bei der rechtlichen Prüfung klären, ob diese Angabe nötig ist.</mark>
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
- [x] ✓ Einverständnis der Personen in Zeugnis-Videos (so steht es jetzt in der Erklärung) – bestätigt (Paul, 18. 11. 2026).
- [ ] ⚠️ <mark>Einverständnisse **schriftlich festhalten**: Paul hat die Punkte zu den Zeugnis-Videos, den NRW-Videos, den
      Abgebildeten auf den NEW-FIRE-Fotos und zu Stéphanes Porträt mit „passt“ beantwortet. Bitte notieren, wer die
      Einverständnisse wann eingeholt hat (bei Stéphanes Foto am besten eine kurze Nachricht von ihm selbst). Dann lässt
      sich belegen, dass sie vorliegen, falls jemand nachfragt.</mark>
- [ ] ⚠️ <mark>Vor dem Veröffentlichen **rechtlich prüfen lassen** – die Erklärung ist ein sorgfältiger Entwurf, keine Rechtsberatung.</mark>

## Umsetzung in WordPress

Die Seite läuft mit **Flatsome** (plus Child-Theme), **Contact Form 7** und **The Events Calendar Pro**.
Zwei mögliche Wege:

1. **Im UX Builder von Flatsome nachbauen:** Abschnitte, Farben und Schriften nach `styles.css` übernehmen.
2. **Eigene Startseiten-Vorlage im Child-Theme:** Aufbau aus `index.html` als Page-Template,
   `styles.css` und `script.js` nur auf der Startseite einbinden. Näher am Entwurf.

Beim Einbau anbinden bzw. ersetzen:

- [ ] Kontaktformular → Contact Form 7 (Felder: Name, E-Mail, Betreff, Nachricht, Datenschutz-Häkchen).
      Das Betreff-Feld braucht die ID `c-subject` bzw. das Attribut `data-subject`, damit die Karte und der Knopf
      „Einladung schicken“ (Attribut `data-church-invite`) es ausfüllen können.
- [ ] Newsletter-Formular → bestehender Newsletter-Dienst.
- [ ] Veranstaltungen → nächste Termine aus The Events Calendar; der Hinweis „Der nächste Termin
      steht noch nicht fest“ nur, wenn die Liste leer ist.
- [ ] ⚠️ <mark>„Mit PayPal spenden“ → echten PayPal-Spendenlink eintragen (zeigt im Entwurf noch auf /mitglied-werden/).</mark>
- [ ] Dateien aus `media/` in die Mediathek hochladen (die NEW-FIRE-Fotos erst, wenn die Fotografen zugestimmt haben).
      Wenn das Medienteam die **Originaldatei**
      des Fulda-Videos hat: daraus neu exportieren (1280 px breit, stumm, MP4) – noch schärfer.

## So bleibt die Seite lebendig

Die Schritte beziehen sich auf die Dateien dieses Entwurfs. Nach dem Einbau gelten sie sinngemäß in WordPress: dieselben
Änderungen im Seiteneditor, Bilder in die Mediathek.

- **Neues Video oder Reel:** in `index.html` eine bestehende Karte kopieren, Video-ID und Titel
  ändern, Vorschaubild nach `media/` legen. YouTube-Vorschaubilder gibt es unter
  `https://i.ytimg.com/vi/VIDEO-ID/maxresdefault.jpg`.
- **Nach jeder Konferenz:** einen Eintrag vorn in die Zeitleiste setzen und 1–3 Zeugnisse tauschen.
- **Instagram-Leiste:** alle paar Wochen die sechs Bilder durch die neuesten Beiträge ersetzen.
- **Neue Fotostrecke** (wie NEW FIRE): Originale in einen Ordner unter `tools/quellen/` legen, in `tools/build_photos.py`
  die NEW-FIRE-Schleife für diesen Ordner kopieren, dann in `index.html` den Block `<article class="newfire">` kopieren und
  Dateinamen, Alternativtexte und Text anpassen. Vorher die Erlaubnis der Fotografen einholen. Das Skript liegt in
  Arthurs Arbeitsordner; wer es nicht hat, bringt die Fotos von Hand auf 1440 × 960 Pixel (groß) und 360 × 240 Pixel
  (klein).

## Dringend, unabhängig vom Design

- [ ] **Impressum fehlt** auf der Live-Seite (§ 5 DDG, `/impressum/` liefert 404). Entwurf liegt als `impressum.html` bei.
      Paul (18. 11. 2026): „passt“ – möglichst bald online stellen. Vorher müssen Sitz, Registergericht und -nummer
      ergänzt, Anschrift und Vertretung bestätigt und Cedric mit seiner Nennung einverstanden sein.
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
- ✓ **Zeitleiste – bestätigt (Paul, 18. 11. 2026):** Thema 2019 („Was hast du da in deiner Hand?“, aus dem
  Rückblick-Video abgeleitet), Datum der Konferenzen Fulda 2023 und Fulda 2025 sowie der Retraite in Bonn 2026.
- ⚠️ <mark>Vereinssitz „**Boxenheim**“ – diesen Ort gibt es nicht; richtigen Sitz, Registergericht und Registernummer nennen
  (im Entwurf vorerst weggelassen, Details oben unter „Inhalte der bisherigen Über-uns-Seite“).</mark>
- ✓ **Anrede – bestätigt (Paul, 18. 11. 2026):** Deutsch bleibt beim „du“ wie im Entwurf. (Französisch nutzt „vous“,
  Englisch „you“.)
- ✓ **Porträtfoto von Stéphane** (`media/team-stephane.jpg`) – freigegeben (Paul, 18. 11. 2026).
- [ ] Bei Stéphane die **Originaldatei** des Fotos erbitten – für den Livegang nicht nötig, aber damit würde das Foto schärfer.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Aufbau und Texte der Startseite (Deutsch) |
| `mitglied-werden.html`, `impressum.html`, `datenschutz.html` | Mitgliedsantrag, Impressum (Entwurf), Datenschutzerklärung |
| `fr/`, `en/` | Französische und englische Fassung aller vier Seiten |
| `styles.css` | Farben, Schriften, Layout (mit Kommentaren) |
| `script.js` | Menü, Karte, Video-Player mit Zustimmung, Mediathek-Filter, Zeitleiste, IBAN kopieren, Betreff für die Gemeinde-Einladung |
| `media/` | Hintergrundvideo (quer + hoch), Standbilder, Vorschaubilder von YouTube/Instagram/Facebook, Schriften mit Lizenztexten (`media/fonts/`) |
| `vorschau/` | Bilder der ganzen Startseite (Deutsch am Computer und Handy, Französisch, Englisch), des Mitgliedsantrags und der Datenschutzerklärung |

Nicht in diesem Paket: Arthurs Arbeitsordner `tools/` (Skripte für die französische und englische Fassung, die Fotos und
die Vorschau; Originalfotos in `tools/quellen/`) und die Vorschau selbst. Beides bleibt bei Arthur, bis die Seite in
WordPress läuft.
