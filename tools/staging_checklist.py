"""Prüfliste für die Vorschau (Staging) – wird von build_staging.py zu pruefen.html.

Quelle: die offenen Punkte in wach-auf-redesign/UEBERGABE.md (Schritt 3) und die
<mark>-Stellen in Impressum und Datenschutz. Punkte, die erst beim Einbau in WordPress
anfallen (Contact Form 7, Events Calendar, Plugins …), stehen nur in UEBERGABE.md.

Jeder Punkt: (Seite, Anker, Text, steht auf der Prüfliste?[, Zusatz])
Seite ist relativ zum Hauptordner der Website; Anker muss es auf der Seite geben
(build_staging.py bricht sonst ab).

Auf der Prüfliste (True) stehen nur die wichtigsten offenen Fragen: Sie müssen vor dem Livegang
beantwortet sein, und das kann nur der Verein. Alle anderen Punkte (False) bleiben offen und stehen
weiter hier und in UEBERGABE.md, erscheinen aber nicht in pruefen.html.

Zusatz (optional) ist ein dict:
  "source":  Text – Quelle oder Hintergrund, steht unter der Frage (z. B. für eine Quelle, die nicht mehr online ist)
  "links":   [(Beschriftung, https-Adresse)] – Quellen, die beim Punkt verlinkt werden
  "answers": [(Name, Datum, "ok" oder "issue", Anmerkung)] – schon eingegangene Rückmeldungen
  "settled": True – die Frage ist damit beantwortet: Der Punkt erscheint nicht mehr in pruefen.html,
             bleibt aber hier als Nachweis stehen (wer hat wann geklärt)
Links und Rückmeldungen ändern die Kennung des Punkts nicht: Häkchen der Prüfer bleiben erhalten.
Ein umformulierter Text dagegen gilt als neuer Punkt.
"""

# Rückmeldung zur Vorschau (Version c52b2fb + lokale Änderungen), eingegangen am 18. 11. 2026
PAUL = ("Paul", "18. 11. 2026", "ok", "")
# Paul hat „passt“ gewählt – damit ist die Frage bzw. Bitte beantwortet
PAUL_GEKLAERT = {"answers": [PAUL], "settled": True}
# Paul hat „passt“ gewählt, abgeschlossen ist der Punkt damit nicht (jeder testet sein Gerät; oder es
# fehlt noch etwas). Diese Punkte stehen nicht mehr auf der Prüfliste (False).
PAUL_PASST = {"answers": [PAUL]}

ROLES = [
    {
        "id": "vorstand",
        "title": "Angaben auf der Startseite",
        "items": [
            ("index.html", "#geschichte", "„Wo alles begann“: Die Angaben (Februar 2001 zu viert, Juli 2001 in Stuttgart mit 25, 2002 fast 100) und alle drei Zitate (das Gebet „Vater, ich bin bereit.“ und die zwei Zitate unter „Die Gründer erzählen“) stammen aus automatischen YouTube-Untertiteln. Bitte mit den Interview-Videos oder den Gründern abgleichen.", True, PAUL_GEKLAERT),
            ("index.html", "#zellen", "Der Entwurf zeigt 8 Erweckungszellen in 8 Städten, die alte Startseite nennt 7 Gebetshäuser. Stimmen die 8 Städte?", True),
            ("index.html", "#events", "Zeitleiste der Konferenzen: Stimmen das Thema 2019 („Was hast du da in deiner Hand?“, nur aus dem Rückblick-Video abgeleitet) und die Daten von Fulda 2023, Fulda 2025 und der Retraite in Bonn 2026?", True, PAUL_GEKLAERT),
            ("index.html", "#gemeinden", "Hat die Konferenz der Revival Church in Heilbronn im Juli 2026 stattgefunden? Die Seite beschreibt sie als geschehen.", True),
            ("index.html", "#gemeinden", "Kasten „Licht in der Stadt, Essen“: War das Gebet in Essen-Kettwig im Oktober 2018 ein Einsatz von Wach Auf? Und gehört das Instagram-Konto @licht_in_der_stadt zu Wach Auf?", True,
             {"links": [("Instagram-Profil", "https://www.instagram.com/licht_in_der_stadt/")],
              "source": "Der Zeitungsbericht von 2018 nennt „Christen aus Kamerun“ und das Motto „Licht in der Stadt“, aber nicht "
                        "Wach Auf. Auch das Instagram-Profil nennt Wach Auf nicht."}),
            ("index.html", "#gemeinden", "Bei den genannten Gemeinden kurz nachfragen, ob sie so auf der Seite genannt werden möchten.", False),
            ("index.html", "#gemeinden", "Die Website des Christlichen Zentrums Hannover (czh.de) zeigte im August und September 2026 Beiträge „Hacked by …“. Bitte die Gemeinde informieren (über Cedric). Eine Person prüft vor dem Livegang, ob czh.de wieder sauber ist – sonst die zwei Links vorerst entfernen. Bis dahin czh.de bitte nicht anklicken; in der Vorschau sind die Links abgeschaltet.", False),
            ("index.html", "#gemeinden", "Kasten „Gemeinden unserer Mitglieder“: Er nennt als Beispiele nur die Gemeinden des heutigen Leitungsteams. Passt das so, oder sollen weitere dazukommen (Name, Ort, Website)?", False, PAUL_GEKLAERT),
            ("index.html", "#team", "Leonels Steckbrief nennt noch „Kirche für Bonn (KFB)“; die Gemeinde heißt inzwischen VitaKirche. Bitte mit Leonel abstimmen.", False),
            ("index.html", "#newfire-title", "NEW FIRE Essen 2024: Stimmt der Satz „Im Endspurt stand unser Lobpreisteam auf der Bühne“, und ist „Lobpreisteam“ das richtige Wort? Die Quellen sagen nur, dass Wach Auf im Endspurt „die Hütte abreißt“.", True, PAUL_GEKLAERT),
            ("index.html", "#mitmachen", "Wie lautet der PayPal-Spendenlink? Der Knopf „Mit PayPal spenden“ hat noch kein Ziel.", True),
            ("fr/index.html", "#kontakt", "Der französische Kontakttext lädt ein, „en français“ zu schreiben. Kann jemand im Team französische Nachrichten beantworten?", True, PAUL_GEKLAERT),
            ("index.html", "", "Anrede auf der deutschen Seite: „du“ (wie im Entwurf) oder „Sie“?", True, PAUL_GEKLAERT),
            ("index.html", "", "Wer trägt künftig jede Änderung in allen drei Sprachen nach, damit DE, FR und EN gleich bleiben?", False, PAUL_PASST),
        ],
    },
    {
        "id": "veranstaltungen",
        "title": "Veranstaltungen und Anmeldung",
        "intro": "Neu sind die Übersicht „Veranstaltungen“, je eine Seite pro Veranstaltung und der Anmeldeschritt. Fulda 2027 ist ein erfundenes Beispiel (markiert mit „Beispiel“).",
        "items": [
            ("veranstaltungen.html", "#main", "Gefällt euch der neue Aufbau? Die Übersicht zeigt die nächsten Termine, die letzte Konferenz und den Rückblick (die Zeitleiste ist von der Startseite hierher umgezogen; die Startseite zeigt nur noch den nächsten Termin, die letzte Konferenz und den Newsletter). Über „Programm und Infos“ geht es zur Seite einer Veranstaltung, dort über „Weiter zur Anmeldung“ zum Anmeldeschritt. Bitte auch am Handy ansehen.", True),
            ("veranstaltung-evangelisation-fulda-2027.html", "#people-title", "Beispiel Fulda 2027: Unter „Mit dabei“ stehen die fünf Mitglieder des Leitungsteams mit ihren Fotos, und im Programm übernehmen sie erfundene Programmpunkte. Sind alle fünf einverstanden, so in einem Beispiel zu erscheinen?", True),
            ("veranstaltung-evangelisation-fulda-2027.html", "#main", "Beispiel Fulda 2027: Als Ort steht Gloria International Ministries, Dieselstraße 12 A, Fulda. Ist es in Ordnung, die Gemeinde als Ort einer erfundenen Veranstaltung zu nennen? Sonst die Gemeinde fragen oder das Beispiel nur intern zeigen.", True),
            ("anmeldung-evangelisation-fulda-2027.html", "#main", "Bezahlung: Die Anmeldung bietet „Karte oder SEPA-Lastschrift (über Stripe)“ und „PayPal“ an. Sind das die Zahlungsarten, die in WordPress (Tickets Commerce) eingerichtet sind oder eingerichtet werden sollen?", True),
            ("veranstaltung-evangelisation-fulda-2027.html", "#tickets", "Vor dem ersten echten Ticketverkauf: Wie lange werden die Buchungsdaten (Name und E-Mail je Ticket, Zahl der Kinder, Anreisetag) aufbewahrt? Die Frist fehlt noch in der Datenschutzerklärung. Welche Regeln gelten für Stornierung und Erstattung? Und sind Kinder von 8 bis 14 Jahren wirklich kostenlos (wie im Beispiel), oder gibt es einen Kinderpreis?", True),
            ("veranstaltung-erweckungskonferenz-gelsenkirchen-2026.html", "#main", "Erweckungskonferenz Gelsenkirchen, April 2026: Stimmen die Angaben (16.–19. April 2026, Kirche 62, Wanner Str. 153, Veranstalter Wach Auf e.V.) und der Text unter „Worum es ging“? Gehört Joels Zeugnis-Video unter „Stimmen danach“ zu dieser Konferenz?", True,
             {"links": [("Instagram-Beitrag mit dem Plakat", "https://www.instagram.com/p/DUBxO7BCCE8/")],
              "source": "Datum und Ort stehen auf dem Plakat und in der Ankündigung „Kirche 62 in Gelsenkirchen öffnet uns ihre Tür vom 16. bis zum 19. April 2026“. "
                        "Der Text stammt aus dem Veranstaltungseintrag auf der Testkopie neu.wach-auf.com (Grammatik korrigiert, der letzte Satz "
                        "jetzt in der Vergangenheit). „Veranstalter: Wach Auf e.V.“ ist aus den Instagram-Ankündigungen abgeleitet. Vulons Video "
                        "nennt die Erweckungskonferenz, Joels Video (April 2026) nicht ausdrücklich."}),
        ],
    },
    {
        "id": "einwilligungen",
        "title": "Fotos",
        "items": [
            ("index.html", "#newfire-title", "Haben die Fotografen (@julialthoff und @holgerkayser) und NEW FIRE / Gemeinsam für Essen e.V. erlaubt, die zehn Fotos zu zeigen? Wenn nicht: bitte fragen, am einfachsten per Instagram-Nachricht.", True),
            ("index.html", "#newfire-title", "Bestätigen, dass die NEW-FIRE-Fotos euer Lobpreisteam zeigen und alle erkennbar Abgebildeten einverstanden sind. Auf Foto 8 ist auch eine Besucherin groß zu sehen.", True, PAUL_GEKLAERT),
            ("index.html", "#zeugnisse", "Das Einverständnis der Personen in den Zeugnis-Videos (Joel, Vulon, Mitglieder) einholen, dass ihr Video auf der Website erscheint. Die Datenschutzerklärung sagt das bereits zu.", True, PAUL_GEKLAERT),
            ("index.html", "#videos", "Bei der Region NRW nachfragen, ob die Personen in den fünf Videos vom NRW-Kanal (2017/2018, unter Lobpreis sowie Tanz & Pantomime) einverstanden sind. Zwei davon öffnen sich auch bei Essen und Dortmund unter „Erweckungszellen“.", True, PAUL_GEKLAERT),
            ("index.html", "#team", "Stéphane bitten, sein neues Porträtfoto freizugeben und die Originaldatei zu schicken. Das jetzige ist aus einem kleinen Profilbild vergrößert und darum etwas unscharf.", True, PAUL_GEKLAERT),
        ],
    },
    {
        "id": "recht",
        "title": "Impressum und Datenschutz",
        "items": [
            ("impressum.html", "#main", "Wo hat der Verein seinen Sitz, und wie lauten Registergericht und Registernummer? Die alte Seite nennt als Sitz „Boxenheim“ – diesen Ort gibt es nicht.", True),
            ("impressum.html", "#main", "Ist „Prieskamp 1, 31275 Lehrte“ die Anschrift des Vereins?", True),
            ("impressum.html", "#main", "Im Impressum steht: Den Verein vertreten der 1. und der 2. Vorsitzende. Stimmt das laut Satzung?", True),
            ("impressum.html", "#main", "Die heutige Website hat gar kein Impressum (Pflicht nach § 5 DDG). Den fertigen Text möglichst bald online stellen – auch unabhängig vom neuen Design.", False, PAUL_PASST),
            ("datenschutz.html", "#ds-12", "Ist die Landesbeauftragte für den Datenschutz Niedersachsen die zuständige Aufsichtsbehörde? Das hängt von der Anschrift des Vereins ab.", False),
            ("datenschutz.html", "#ds-24", "Ist der Vertrag zur Auftragsverarbeitung mit All-Inkl abgeschlossen? Das geht im Kundenmenü KAS.", True),
            ("datenschutz.html", "#ds-41", "Wo und womit speichert der Verein die Mitgliederdaten? In der Datenschutzerklärung steht dafür noch ein Platzhalter.", True),
            ("datenschutz.html", "#ds-49", "Newsletter: Bitte so einrichten, dass neue Abonnenten eine Bestätigungs-E-Mail bekommen und der Newsletter immer in Bcc verschickt wird. Ist das so? (Gibt es keine Bestätigungs-E-Mail, muss nur dieser Satz geändert werden – Bcc ist Pflicht.)", False),
            ("datenschutz.html", "#ds-33", "Sind Google und Meta weiterhin unter dem EU-US Data Privacy Framework zertifiziert?", False),
            ("mitglied-werden.html", "#main", "Einwilligungstext des Mitgliedsantrags lesen: Er nennt jetzt „Wach Auf e.V.“ (auf der heutigen Seite steht dort noch „GK“).", False),
            ("datenschutz.html", "#ds-inhalt", "Nach dem Ergänzen die Datenschutzerklärung und das Impressum rechtlich prüfen lassen. Beide sind sorgfältige Entwürfe, aber keine Rechtsberatung. Auf FR/EN ist nur die deutsche Fassung verbindlich.", False),
        ],
    },
    {
        "id": "uebersetzung",
        "title": "Übersetzung (Französisch und Englisch)",
        "intro": "Am besten von Muttersprachlern gegenlesen lassen – alle acht Seiten je Sprache.",
        "items": [
            ("fr/index.html", "#vision", "Alle acht französischen Seiten gegenlesen. Besonders wichtig: das Motto „Fortifier l’Église. Transformer le pays.“ und Begriffe wie „cellule de réveil“. Französisch nutzt „vous“, Bibelverse nach Louis Segond.", False),
            ("en/index.html", "#vision", "Alle acht englischen Seiten gegenlesen. Besonders wichtig: das Motto „Strengthen the church. Change the nation.“ und Begriffe wie „revival cell“. Bibelverse nach der King James Version.", False),
        ],
    },
    {
        "id": "technik",
        "title": "Darstellung und Bedienung (für alle)",
        "intro": "Bitte am Handy und am Computer ausprobieren.",
        "items": [
            ("index.html", "", "Alle Seiten (Startseite, Mitglied werden, Impressum, Datenschutz) am Handy und am Computer ansehen: Nichts ist abgeschnitten oder verrutscht, man muss nicht seitlich wischen, alle Bilder erscheinen.", False, PAUL_PASST),
            ("index.html", "", "Auf jeder Seite oben rechts die Sprachwahl DE | FR | EN anklicken: Sie führt zur selben Seite in der anderen Sprache und ist auch am Handy sichtbar.", False, PAUL_PASST),
            ("index.html", "#site-nav", "Fenster schmal ziehen oder Tablet nehmen: Unter 1240 px klappt das Menü zum Knopf „Menü“ zusammen. Öffnen, schließen, und jeder Menüpunkt springt zum richtigen Abschnitt.", False, PAUL_PASST),
            ("index.html", "#top", "Hintergrundvideo: Es läuft (auch auf dem iPhone), der Pause-Knopf hält es an und startet es wieder. Mit „Bewegung reduzieren“ im Gerät startet es nicht von selbst.", False),
            ("index.html", "#videos", "Ein YouTube-Video und ein Instagram-Reel (unter „Was Menschen bei uns erleben“) anklicken: Zuerst kommt der Hinweis zur Datenübertragung, das Video lädt erst nach „Video abspielen“. Auch „künftig direkt abspielen“ und „Auf YouTube öffnen“ ausprobieren.", False, PAUL_PASST),
            ("index.html", "#newfire-title", "NEW-FIRE-Fotobetrachter: mit den Pfeilen blättern, Vorschaubilder anklicken, am Computer die Pfeiltasten, am Handy Wischen. Der Zähler („Foto 3 von 10“) passt immer zum Foto.", False, PAUL_PASST),
            ("index.html", "#zellen", "Auf der Karte eine Stadt wählen: Der Kasten zeigt die Stadt, bei Essen und Dortmund zusätzlich ein Video. Außerdem unter „Videos zum Anschauen“ die Themen-Knöpfe, unter „Rückblick auf unsere Konferenzen“ die Pfeile und unter „Mitglied werden und Spenden“ den Knopf „IBAN kopieren“ ausprobieren.", False, PAUL_PASST),
            ("index.html", "#kontakt", "Kontaktformular, Newsletter-Feld und Mitgliedsantrag nur mit Testangaben absenden: Es erscheint die Vorschau-Meldung, verschickt wird nichts. „Einladung schicken“ bei den Gemeinden füllt den Betreff „Einladung in unsere Gemeinde“ aus.", False, PAUL_PASST),
            ("index.html", "#gemeinden", "Links zu anderen Websites anklicken (Gemeinden, Lighthouse Essen, Instagram, YouTube, Facebook, Fußzeile): Jeder öffnet die richtige Seite. Die zwei Links auf czh.de sind in der Vorschau abgeschaltet (siehe Vorstand).", False),
            ("index.html", "", "Nur mit der Tastatur (Tab, Enter, Esc): „Zum Inhalt springen“ erscheint als Erstes, man sieht immer, wo man ist, und Menü, Video-Fenster und Knöpfe funktionieren ohne Maus.", False, PAUL_PASST),
            ("veranstaltung-evangelisation-fulda-2027.html", "#tickets", "Tickets und Anmeldung (Beispiel Fulda 2027): Mit − und + die Anzahl ändern, die Summe passt sich an. „Weiter zur Anmeldung“ zeigt je Ticket Felder für Name und E-Mail; Absenden schickt nichts. „In den Kalender (.ics-Datei)“ übernimmt den Termin in den eigenen Kalender, „Route planen“ öffnet Google Maps erst nach dem Klick in einem neuen Tab.", False),
        ],
    },
]

# Kurzfassung für Prüfer, die kein Deutsch lesen (Übersetzung)
TRANSLATOR_NOTE = {
    "fr": ("Pour les relecteurs", "Merci de relire les huit pages en français (accueil, devenir membre, mentions légales, protection des données, événements, deux pages d’événement et inscription), surtout la devise « Fortifier l’Église. Transformer le pays. » et les termes comme « cellule de réveil ». L’événement « Fulda 2027 » est un exemple inventé. Notez la page et la phrase, puis envoyez vos remarques à la personne qui vous a transmis le lien.", "fr/index.html", "Version française"),
    "en": ("For proofreaders", "Please proofread the eight English pages (home, become a member, legal notice, privacy policy, events, two event pages and registration), especially the motto “Strengthen the church. Change the nation.” and terms such as “revival cell”. The Fulda 2027 event is an invented example. Note the page and sentence, then send your comments to the person who gave you the link.", "en/index.html", "English version"),
}
