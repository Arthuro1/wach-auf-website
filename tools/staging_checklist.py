"""Prüfliste für die Vorschau (Staging) – wird von build_staging.py zu pruefen.html.

Quelle: die gelb markierten bzw. offenen Punkte in wach-auf-redesign/UEBERGABE.md und die
<mark>-Stellen in Impressum und Datenschutz. Punkte, die erst beim Einbau in WordPress
anfallen (Contact Form 7, Events Calendar, Plugins …), stehen nur in UEBERGABE.md.

Jeder Punkt: (Seite, Anker, Text, muss vor dem Livegang geklärt sein?[, Zusatz])
Seite ist relativ zum Hauptordner der Website; Anker muss es auf der Seite geben
(build_staging.py bricht sonst ab).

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
# Paul hat „passt“ gewählt, der Punkt bleibt aber offen (jeder testet sein Gerät; oder es fehlt noch etwas)
PAUL_PASST = {"answers": [PAUL]}

ROLES = [
    {
        "id": "vorstand",
        "title": "Vorstand: Angaben und Entscheidungen",
        "intro": "Stimmen die Angaben? Was soll so auf die Seite?",
        "items": [
            ("index.html", "#geschichte", "„Wo alles begann“: Die Angaben (Februar 2001 zu viert, Juli 2001 in Stuttgart mit 25, 2002 fast 100) und alle drei Zitate (das Gebet „Vater, ich bin bereit.“ und die zwei Zitate unter „Die Gründer erzählen“) stammen aus automatischen YouTube-Untertiteln. Bitte mit den Interview-Videos oder den Gründern abgleichen.", True, PAUL_GEKLAERT),
            ("index.html", "#zellen", "Die alte Startseite nennt 7 Gebetshäuser, die alte Über-uns-Seite 8 Erweckungszellen in 8 Städten. Der Entwurf zeigt die 8 Städte. Welche Zahl und welche Städte stimmen?", True),
            ("index.html", "#events", "Zeitleiste der Konferenzen: Stimmen das Thema 2019 („Was hast du da in deiner Hand?“, nur aus dem Rückblick-Video abgeleitet) und die Daten von Fulda 2023, Fulda 2025 und der Retraite in Bonn 2026?", True, PAUL_GEKLAERT),
            ("index.html", "#gemeinden", "Hat die Konferenz der Revival Church in Heilbronn im Juli 2026 wie angekündigt stattgefunden? Die Karte beschreibt sie als geschehen.", True),
            ("index.html", "#gemeinden", "Karte „Licht in der Stadt, Essen“: War das Gebet in Essen-Kettwig im Oktober 2018 ein Einsatz von Wach Auf? Der Zeitungsbericht nennt „Christen aus Kamerun“, aber nicht Wach Auf.", True,
             {"source": "Der Bericht: „Christen aus Kamerun bei der Freien evangelischen Gemeinde Kettwig“ von Markus Tillmann, "
                        "Lokalkompass Essen-Kettwig, 17. 10. 2018. Er ist nicht mehr online (die Adresse führt heute auf eine "
                        "Fehlerseite) und weder im Internet Archive noch bei archive.today gespeichert. Gelesen wurde er in einer "
                        "Kopie von Common Crawl (Januar 2019). Kurz der Inhalt: Mehr als 100 Christen aus Kamerun, die in "
                        "Deutschland leben, kamen zu einer Gebetskonferenz nach Essen. Unter dem Motto „Licht in der Stadt“ wollten "
                        "sie gemeinsam mit Essener Christen für die Stadt beten. Dazu gab es Gebetswanderungen in mehreren "
                        "Stadtteilen, auch in Kettwig – dort mit der Evangelisch-Freikirchlichen und der Freien evangelischen "
                        "Gemeinde (zitiert wird Ulrich Schmidt, Pastor der FeG). Den Abschluss in Kettwig bildeten ein Frühstück "
                        "und ein internationaler Gottesdienst in der FeG am Steinweg. Wach Auf wird nicht genannt."}),
            ("index.html", "#gemeinden", "Karte „Licht in der Stadt, Essen“: Der neue Link „Licht in der Stadt auf Instagram“ führt zu @licht_in_der_stadt. Das Profil nennt keinen Namen, nur „Gebet für unsere Stadt Essen“, und verweist nicht auf Wach Auf. Gehört das Konto zu Wach Auf (z. B. zur Erweckungszelle Essen), und soll der Link so bleiben?", True,
             {"links": [("Instagram-Profil", "https://www.instagram.com/licht_in_der_stadt/"),
                        ("Gebetsgruppe bei der Ev. Allianz Essen", "https://ev-allianz-essen.de/gebetstreffen/gebet-fuer-stadtteile/")],
              "source": "Die Evangelische Allianz Essen beschreibt „Licht in der Stadt“ als überkonfessionelle, internationale "
                        "Gebetsgruppe, unterstützt von der Allianz und „Gemeinsam für Essen“, die in den äußeren Stadtteilen "
                        "betet. Auch „Gemeinsam für Essen“ nennt ein wöchentliches Zoom-Gebet „Licht in der Stadt“. Beide Seiten "
                        "erwähnen Wach Auf nicht."}),
            ("index.html", "#gemeinden", "Bei den genannten Gemeinden kurz nachfragen, ob sie so auf der Seite genannt werden möchten.", True),
            ("index.html", "#gemeinden", "Die Website des Christlichen Zentrums Hannover (czh.de) zeigte im August und September 2026 Beiträge „Hacked by …“. Bitte die Gemeinde informieren (über Cedric). Eine Person prüft vor dem Livegang, ob czh.de wieder sauber ist – sonst die zwei Links vorerst entfernen. Bis dahin czh.de bitte nicht anklicken; in der Vorschau sind die Links abgeschaltet.", True),
            ("index.html", "#gemeinden", "Kasten „Gemeinden unserer Mitglieder“: Er nennt als Beispiele nur die Gemeinden des heutigen Leitungsteams. Passt das so, oder sollen weitere dazukommen (Name, Ort, Website)?", False, PAUL_GEKLAERT),
            ("index.html", "#team", "Leonels Steckbrief nennt noch „Kirche für Bonn (KFB)“; die Gemeinde heißt inzwischen VitaKirche. Bitte mit Leonel abstimmen.", True),
            ("index.html", "#newfire-title", "NEW FIRE Essen 2024: Stimmt der Satz „Im Endspurt stand unser Lobpreisteam auf der Bühne“, und ist „Lobpreisteam“ das richtige Wort? Die Quellen sagen nur, dass Wach Auf im Endspurt „die Hütte abreißt“.", True, PAUL_GEKLAERT),
            ("index.html", "#mitmachen", "Bitte den echten PayPal-Spendenlink nennen. In dieser Vorschau führt der Knopf „Mit PayPal spenden“ noch nirgendwohin.", True),
            ("fr/index.html", "#kontakt", "Der französische Kontakttext lädt ein, „en français“ zu schreiben. Kann jemand im Team französische Nachrichten beantworten?", True, PAUL_GEKLAERT),
            ("index.html", "", "Anrede auf der deutschen Seite: „du“ (wie im Entwurf) oder „Sie“?", True, PAUL_GEKLAERT),
            ("index.html", "", "Wer trägt künftig jede Änderung in allen drei Sprachen nach, damit DE, FR und EN gleich bleiben?", False, PAUL_PASST),
        ],
    },
    {
        "id": "einwilligungen",
        "title": "Fotos und Einwilligungen",
        "intro": "Dürfen diese Fotos auf die öffentliche Seite? (Die Fragen zu Videos sind geklärt.)",
        "items": [
            ("index.html", "#newfire-title", "Die Fotografen Julia Althoff (@julialthoff) und @holgerkayser sowie NEW FIRE / Gemeinsam für Essen e.V. um Erlaubnis bitten, die zehn Fotos zu zeigen – am einfachsten per Instagram-Nachricht, dabei gleich die Originaldateien erbitten.", True),
            ("index.html", "#newfire-title", "Bestätigen, dass die NEW-FIRE-Fotos euer Lobpreisteam zeigen und alle erkennbar Abgebildeten einverstanden sind. Auf Foto 8 ist auch eine Besucherin groß zu sehen.", True, PAUL_GEKLAERT),
            ("index.html", "#zeugnisse", "Das Einverständnis der Personen in den Zeugnis-Videos (Joel, Vulon, Mitglieder) einholen, dass ihr Video auf der Website erscheint. Die Datenschutzerklärung sagt das bereits zu.", True, PAUL_GEKLAERT),
            ("index.html", "#videos", "Bei der Region NRW nachfragen, ob die Personen in den fünf Videos vom NRW-Kanal (2017/2018, unter Lobpreis sowie Tanz & Pantomime) einverstanden sind. Zwei davon öffnen sich auch bei Essen und Dortmund unter „Erweckungszellen“.", True, PAUL_GEKLAERT),
            ("index.html", "#team", "Stéphane bitten, sein neues Porträtfoto freizugeben und die Originaldatei zu schicken. Das jetzige ist aus einem kleinen Profilbild vergrößert und darum etwas unscharf.", True, PAUL_GEKLAERT),
        ],
    },
    {
        "id": "recht",
        "title": "Impressum und Datenschutz",
        "intro": "Die gelb markierten Stellen auf diesen Seiten müssen ergänzt oder bestätigt werden.",
        "items": [
            ("impressum.html", "#main", "Vereinssitz, Registergericht und Registernummer ergänzen. Die alte Seite nennt „Boxenheim“ – einen Ort dieses Namens gibt es nicht.", True),
            ("impressum.html", "#main", "Ist „Prieskamp 1, 31275 Lehrte“ die richtige Anschrift des Vereins? Sie steht im Impressum und in der Datenschutzerklärung.", True),
            ("impressum.html", "#main", "Wer darf den Verein laut Satzung vertreten? Stimmt die Angabe im Impressum (1. und 2. Vorsitzender)?", True),
            ("impressum.html", "#main", "Die heutige Website hat gar kein Impressum (Pflicht nach § 5 DDG). Den fertigen Text möglichst bald online stellen – auch unabhängig vom neuen Design.", True, PAUL_PASST),
            ("datenschutz.html", "#ds-12", "Ist die Landesbeauftragte für den Datenschutz Niedersachsen die zuständige Aufsichtsbehörde? Das hängt von der Anschrift des Vereins ab.", True),
            ("datenschutz.html", "#ds-24", "Nach wie vielen Tagen löscht All-Inkl die Server-Protokolle? Und ist der Vertrag zur Auftragsverarbeitung mit All-Inkl abgeschlossen (im Kundenmenü KAS möglich)?", True),
            ("datenschutz.html", "#ds-41", "Wo und womit werden die Mitgliederdaten gespeichert? Den Platzhalter in eckigen Klammern ersetzen.", True),
            ("datenschutz.html", "#ds-49", "Newsletter: Bitte so einrichten, dass neue Abonnenten eine Bestätigungs-E-Mail bekommen und der Newsletter immer in Bcc verschickt wird. Ist das so? (Gibt es keine Bestätigungs-E-Mail, muss nur dieser Satz geändert werden – Bcc ist Pflicht.)", True),
            ("datenschutz.html", "#ds-52", "Anmeldung zu Veranstaltungen: über die Website, über Google Forms oder beides? Nach welcher Frist werden die Anmeldedaten gelöscht?", True),
            ("datenschutz.html", "#ds-33", "Sind Google und Meta weiterhin unter dem EU-US Data Privacy Framework zertifiziert?", True),
            ("mitglied-werden.html", "#main", "Einwilligungstext des Mitgliedsantrags lesen: Er nennt jetzt „Wach Auf e.V.“ (auf der heutigen Seite steht dort noch „GK“).", False),
            ("datenschutz.html", "#ds-inhalt", "Nach dem Ergänzen die Datenschutzerklärung und das Impressum rechtlich prüfen lassen. Beide sind sorgfältige Entwürfe, aber keine Rechtsberatung. Auf FR/EN ist nur die deutsche Fassung verbindlich.", True),
        ],
    },
    {
        "id": "uebersetzung",
        "title": "Übersetzung (Französisch und Englisch)",
        "intro": "Am besten von Muttersprachlern gegenlesen lassen – alle vier Seiten je Sprache.",
        "items": [
            ("fr/index.html", "#vision", "Alle vier französischen Seiten gegenlesen. Besonders wichtig: das Motto „Fortifier l’Église. Transformer le pays.“ und Begriffe wie „cellule de réveil“. Französisch nutzt „vous“, Bibelverse nach Louis Segond.", True),
            ("en/index.html", "#vision", "Alle vier englischen Seiten gegenlesen. Besonders wichtig: das Motto „Strengthen the church. Change the nation.“ und Begriffe wie „revival cell“. Bibelverse nach der King James Version.", True),
        ],
    },
    {
        "id": "technik",
        "title": "Darstellung und Bedienung (für alle)",
        "intro": "Bitte am Handy und am Computer ausprobieren.",
        "items": [
            ("index.html", "", "Alle Seiten (Startseite, Mitglied werden, Impressum, Datenschutz) am Handy und am Computer ansehen: Nichts ist abgeschnitten oder verrutscht, man muss nicht seitlich wischen, alle Bilder erscheinen.", True, PAUL_PASST),
            ("index.html", "", "Auf jeder Seite oben rechts die Sprachwahl DE | FR | EN anklicken: Sie führt zur selben Seite in der anderen Sprache und ist auch am Handy sichtbar.", True, PAUL_PASST),
            ("index.html", "#site-nav", "Fenster schmal ziehen oder Tablet nehmen: Unter 1240 px klappt das Menü zum Knopf „Menü“ zusammen. Öffnen, schließen, und jeder Menüpunkt springt zum richtigen Abschnitt.", True, PAUL_PASST),
            ("index.html", "#top", "Hintergrundvideo: Es läuft (auch auf dem iPhone), der Pause-Knopf hält es an und startet es wieder. Mit „Bewegung reduzieren“ im Gerät startet es nicht von selbst.", True),
            ("index.html", "#videos", "Ein YouTube-Video und ein Instagram-Reel (unter „Was Menschen bei uns erleben“) anklicken: Zuerst kommt der Hinweis zur Datenübertragung, das Video lädt erst nach „Video abspielen“. Auch „künftig direkt abspielen“ und „Auf YouTube öffnen“ ausprobieren.", True, PAUL_PASST),
            ("index.html", "#newfire-title", "NEW-FIRE-Fotobetrachter: mit den Pfeilen blättern, Vorschaubilder anklicken, am Computer die Pfeiltasten, am Handy Wischen. Der Zähler („Foto 3 von 10“) passt immer zum Foto.", True, PAUL_PASST),
            ("index.html", "#zellen", "Auf der Karte eine Stadt wählen: Der Kasten zeigt die Stadt, bei Essen und Dortmund zusätzlich ein Video. Außerdem unter „Videos zum Anschauen“ die Themen-Knöpfe, unter „Rückblick auf unsere Konferenzen“ die Pfeile und unter „Mitglied werden und Spenden“ den Knopf „IBAN kopieren“ ausprobieren.", True, PAUL_PASST),
            ("index.html", "#kontakt", "Kontaktformular, Newsletter-Feld und Mitgliedsantrag nur mit Testangaben absenden: Es erscheint die Vorschau-Meldung, verschickt wird nichts. „Einladung schicken“ bei den Gemeinden füllt den Betreff „Einladung in unsere Gemeinde“ aus.", True, PAUL_PASST),
            ("index.html", "#gemeinden", "Links zu anderen Websites anklicken (Gemeinden, Lighthouse Essen, Instagram, YouTube, Facebook, Fußzeile): Jeder öffnet die richtige Seite. Die zwei Links auf czh.de sind in der Vorschau abgeschaltet (siehe Vorstand).", True),
            ("index.html", "", "Nur mit der Tastatur (Tab, Enter, Esc): „Zum Inhalt springen“ erscheint als Erstes, man sieht immer, wo man ist, und Menü, Video-Fenster und Knöpfe funktionieren ohne Maus.", False, PAUL_PASST),
        ],
    },
]

# Kurzfassung für Prüfer, die kein Deutsch lesen (Übersetzung)
TRANSLATOR_NOTE = {
    "fr": ("Pour les relecteurs", "Merci de relire les quatre pages en français (accueil, devenir membre, mentions légales, protection des données), en particulier la devise « Fortifier l’Église. Transformer le pays. » et les termes comme « cellule de réveil ». Notez la page, la section et la phrase concernée, puis envoyez vos remarques à la personne qui vous a transmis le lien.", "fr/index.html"),
    "en": ("For proofreaders", "Please proofread the four English pages (home, become a member, legal notice, privacy policy), especially the motto “Strengthen the church. Change the nation.” and terms such as “revival cell”. Note the page, section and sentence, then send your comments to the person who gave you the link.", "en/index.html"),
}
