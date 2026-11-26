"""Neue Datenschutzerklärung von Wach Auf e.V. (Stand November 2026) – Deutsch, Französisch, Englisch.
Jeder Block: (Typ, Deutsch, Französisch, Englisch). Gelb markierte Stellen (<mark class="todo">) muss der Vorstand bestätigen."""
import re

MAIL = '<a href="mailto:info@wach-auf.com">info@wach-auf.com</a>'
def todo(s): return f'<mark class="todo">{s}</mark>'

BLOCKS = [
("notice",
 "Entwurf: Gelb markierte Angaben muss der Vorstand ergänzen oder bestätigen. Bitte vor der Veröffentlichung rechtlich prüfen lassen.",
 "Projet : les passages surlignés en jaune doivent être complétés ou confirmés par le comité directeur. Traduction à titre informatif – seule la <a href=\"../datenschutz.html\">version allemande</a> fait foi.",
 "Draft: passages highlighted in yellow must be completed or confirmed by the board. Translation for information only – only the <a href=\"../datenschutz.html\">German version</a> is legally binding."),

("h2", "Das Wichtigste in Kürze", "L’essentiel en bref", "Summary"),
("li", f"Verantwortlich ist Wach Auf e.V. Bei Fragen erreichst du uns unter {MAIL}.",
       f"Le responsable est Wach Auf e.V. Pour toute question, écrivez-nous à {MAIL}.",
       f"Wach Auf e.V. is responsible for your data. If you have questions, write to us at {MAIL}."),
("li", "Wir setzen keine Analyse- oder Werbe-Cookies ein und verfolgen nicht, wie du dich auf der Website bewegst.",
       "Nous n’utilisons aucun cookie d’analyse ou de publicité et ne suivons pas votre navigation sur le site.",
       "We do not use analytics or advertising cookies and do not track how you move around the website."),
("li", "Schriften, Bilder und das Hintergrundvideo kommen von unserem eigenen Server.",
       "Les polices, les images et la vidéo de fond proviennent de notre propre serveur.",
       "Fonts, images and the background video come from our own server."),
("li", "Videos von YouTube und Beiträge von Instagram werden erst geladen, wenn du ausdrücklich auf „Video abspielen“ klickst.",
       "Les vidéos YouTube et les publications Instagram ne sont chargées que si vous cliquez expressément sur « Lire la vidéo ».",
       "YouTube videos and Instagram posts only load when you explicitly click “Play video”."),
("li", "Was du uns über ein Formular schickst, nutzen wir nur für dein Anliegen. Wir verkaufen keine Daten und geben sie nicht für Werbung weiter.",
       "Ce que vous nous envoyez par un formulaire ne sert qu’à traiter votre demande. Nous ne vendons aucune donnée et ne la transmettons pas à des fins publicitaires.",
       "Anything you send us through a form is used only for your request. We do not sell data or pass it on for advertising."),
("li", "Du hast jederzeit das Recht auf Auskunft, Berichtigung, Löschung und Widerspruch.",
       "Vous avez à tout moment le droit d’accès, de rectification, d’effacement et d’opposition.",
       "You have the right to access, correct, delete and object at any time."),

("h2", "Wer ist verantwortlich?", "Qui est responsable ?", "Who is responsible?"),
("p", "Verantwortlich im Sinne der Datenschutz-Grundverordnung (DSGVO) ist:",
      "Le responsable du traitement au sens du règlement général sur la protection des données (RGPD) est :",
      "The controller within the meaning of the General Data Protection Regulation (GDPR) is:"),
("p", f"Wach Auf e.V.<br>vertreten durch den Vorstand<br>{todo('Prieskamp 1, 31275 Lehrte')}<br>Deutschland<br>E-Mail: {MAIL}",
      f"Wach Auf e.V.<br>représentée par son comité directeur<br>{todo('Prieskamp 1, 31275 Lehrte')}<br>Allemagne<br>E-mail : {MAIL}",
      f"Wach Auf e.V.<br>represented by its board<br>{todo('Prieskamp 1, 31275 Lehrte')}<br>Germany<br>Email: {MAIL}"),
("p", "Einen Datenschutzbeauftragten haben wir nicht benannt, weil wir dazu gesetzlich nicht verpflichtet sind. Für Fragen zum Datenschutz ist der Vorstand unter der genannten E-Mail-Adresse erreichbar.",
      "Nous n’avons pas désigné de délégué à la protection des données, car la loi ne nous y oblige pas. Pour toute question relative à la protection des données, le comité directeur est joignable à l’adresse e-mail indiquée.",
      "We have not appointed a data protection officer because we are not legally required to do so. For data protection questions, the board can be reached at the email address above."),

("h2", "Deine Rechte", "Vos droits", "Your rights"),
("p", "Nach der DSGVO hast du folgende Rechte:", "En vertu du RGPD, vous disposez des droits suivants :", "Under the GDPR you have the following rights:"),
("li", "<strong>Auskunft</strong> darüber, welche Daten wir über dich speichern (Art. 15 DSGVO)",
       "<strong>droit d’accès</strong> aux données que nous détenons sur vous (art. 15 du RGPD)",
       "<strong>access</strong> to the data we hold about you (Art. 15 GDPR)"),
("li", "<strong>Berichtigung</strong> falscher Daten (Art. 16 DSGVO)", "<strong>rectification</strong> des données inexactes (art. 16 du RGPD)", "<strong>correction</strong> of inaccurate data (Art. 16 GDPR)"),
("li", "<strong>Löschung</strong> deiner Daten, soweit keine Aufbewahrungspflicht entgegensteht (Art. 17 DSGVO)",
       "<strong>effacement</strong> de vos données, sauf obligation légale de conservation (art. 17 du RGPD)",
       "<strong>erasure</strong> of your data, unless we are required to keep it (Art. 17 GDPR)"),
("li", "<strong>Einschränkung</strong> der Verarbeitung (Art. 18 DSGVO)", "<strong>limitation</strong> du traitement (art. 18 du RGPD)", "<strong>restriction</strong> of processing (Art. 18 GDPR)"),
("li", "<strong>Datenübertragbarkeit</strong> (Art. 20 DSGVO)", "<strong>portabilité</strong> des données (art. 20 du RGPD)", "<strong>data portability</strong> (Art. 20 GDPR)"),
("li", "<strong>Widerspruch</strong> gegen Verarbeitungen, die auf unserem berechtigten Interesse beruhen (Art. 21 DSGVO)",
       "<strong>opposition</strong> aux traitements fondés sur notre intérêt légitime (art. 21 du RGPD)",
       "<strong>objection</strong> to processing based on our legitimate interest (Art. 21 GDPR)"),
("li", "<strong>Widerruf</strong> einer Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)",
       "<strong>retrait</strong> d’un consentement pour l’avenir (art. 7, par. 3 du RGPD)",
       "<strong>withdrawal</strong> of consent with effect for the future (Art. 7 (3) GDPR)"),
("p", f"Schreib uns dafür einfach eine E-Mail an {MAIL}.", f"Il vous suffit de nous écrire à {MAIL}.", f"Simply send us an email at {MAIL}."),
("p", f"Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), insbesondere in dem Land, in dem du wohnst. Für uns zuständig ist {todo('die Landesbeauftragte für den Datenschutz Niedersachsen, Prinzenstraße 5, 30159 Hannover')}.",
      f"Vous pouvez également introduire une réclamation auprès d’une autorité de contrôle (art. 77 du RGPD), notamment dans le pays où vous résidez. L’autorité compétente pour nous est {todo('la Commissaire à la protection des données de Basse-Saxe (Die Landesbeauftragte für den Datenschutz Niedersachsen), Prinzenstraße 5, 30159 Hanovre')}.",
      f"You can also lodge a complaint with a data protection supervisory authority (Art. 77 GDPR), in particular in the country where you live. The authority responsible for us is {todo('the Data Protection Commissioner of Lower Saxony (Die Landesbeauftragte für den Datenschutz Niedersachsen), Prinzenstraße 5, 30159 Hannover')}."),

("h2", "Besuch der Website", "Visite du site", "Visiting the website"),
("h3", "Hosting und Server-Protokolle", "Hébergement et journaux du serveur", "Hosting and server logs"),
("p", f"Unsere Website und unser E-Mail-Postfach liegen bei All-Inkl.com – Neue Medien Münnich, Hauptstraße 68, 02742 Friedersdorf, Deutschland. Wenn du die Website aufrufst, speichert der Server automatisch technische Angaben, die dein Browser übermittelt: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser, Betriebssystem und die zuvor besuchte Seite. Das ist nötig, damit die Website funktioniert und sicher bleibt (Art. 6 Abs. 1 lit. f DSGVO). Die Protokolle werden nach {todo('[Anzahl] Tagen')} gelöscht. {todo('Mit dem Anbieter besteht ein Vertrag zur Auftragsverarbeitung (Art. 28 DSGVO).')}",
      f"Notre site web et notre messagerie sont hébergés par All-Inkl.com – Neue Medien Münnich, Hauptstraße 68, 02742 Friedersdorf, Allemagne. Lorsque vous consultez le site, le serveur enregistre automatiquement des informations techniques transmises par votre navigateur : adresse IP, date et heure, page consultée, navigateur, système d’exploitation et page visitée précédemment. Cela est nécessaire au fonctionnement et à la sécurité du site (art. 6, par. 1, point f) du RGPD). Les journaux sont effacés au bout de {todo('[nombre] jours')}. {todo('Un contrat de sous-traitance (art. 28 du RGPD) a été conclu avec l’hébergeur.')}",
      f"Our website and our mailbox are hosted by All-Inkl.com – Neue Medien Münnich, Hauptstraße 68, 02742 Friedersdorf, Germany. When you visit the website, the server automatically stores technical information sent by your browser: IP address, date and time, page visited, browser, operating system and the previously visited page. This is necessary for the website to work and stay secure (Art. 6 (1) (f) GDPR). The logs are deleted after {todo('[number] days')}. {todo('A data processing agreement (Art. 28 GDPR) is in place with the provider.')}"),
("h3", "Verschlüsselung", "Chiffrement", "Encryption"),
("p", "Alle Daten werden verschlüsselt übertragen (TLS). Du erkennst das an „https://“ und am Schloss-Symbol in der Adresszeile deines Browsers.",
      "Toutes les données sont transmises de manière chiffrée (TLS). Vous le reconnaissez à « https:// » et au cadenas dans la barre d’adresse de votre navigateur.",
      "All data is transmitted in encrypted form (TLS). You can recognise this by “https://” and the padlock in your browser’s address bar."),
("h3", "Cookies und lokaler Speicher", "Cookies et stockage local", "Cookies and local storage"),
("p", "Wir setzen keine Cookies zu Analyse- oder Werbezwecken ein und nutzen kein Tracking. Nur wer als Redakteur in WordPress angemeldet ist, erhält technisch notwendige Anmelde-Cookies. Wer Tickets bucht, erhält technisch notwendige Cookies für Auswahl und Bezahlung (siehe „Tickets und Anmeldung zu Veranstaltungen“).",
      "Nous n’utilisons aucun cookie d’analyse ou de publicité ni aucun outil de suivi. Seules les personnes connectées en tant que rédacteurs dans WordPress reçoivent des cookies de connexion techniquement nécessaires. Si vous réservez des billets, vous recevez des cookies techniquement nécessaires à la sélection et au paiement (voir « Billets et inscription aux événements »).",
      "We do not use cookies for analytics or advertising and do not use tracking. Only people logged in to WordPress as editors receive technically necessary login cookies. If you book tickets, you receive technically necessary cookies for your selection and payment (see “Tickets and event registration”)."),
("p", "Wenn du bei einem Video „künftig direkt abspielen“ anhakst, speichern wir diese Wahl im lokalen Speicher deines Browsers (localStorage), damit wir nicht jedes Mal nachfragen. Grundlage ist deine Einwilligung (§ 25 Abs. 1 TDDDG, Art. 6 Abs. 1 lit. a DSGVO). Du kannst sie jederzeit widerrufen, indem du die Website-Daten in deinem Browser löschst.",
      "Si vous cochez « Lire directement les vidéos à l’avenir », nous enregistrons ce choix dans le stockage local de votre navigateur (localStorage) afin de ne pas vous redemander à chaque fois. La base juridique est votre consentement (§ 25, al. 1 de la loi allemande TDDDG, art. 6, par. 1, point a) du RGPD). Vous pouvez le retirer à tout moment en effaçant les données du site dans votre navigateur.",
      "If you tick “Always play videos directly”, we store this choice in your browser’s local storage (localStorage) so that we do not have to ask every time. The legal basis is your consent (§ 25 (1) of the German TDDDG, Art. 6 (1) (a) GDPR). You can withdraw it at any time by deleting the site data in your browser."),
("h3", "Schriften, Bilder und Videos auf unserem Server", "Polices, images et vidéos sur notre serveur", "Fonts, images and videos on our server"),
("p", "Schriftarten, Fotos, Vorschaubilder und das Hintergrundvideo liegen auf unserem eigenen Server. Beim Laden der Seite werden dafür keine Daten an Google, Meta oder andere Dritte übertragen.",
      "Les polices, photos, vignettes et la vidéo de fond sont hébergées sur notre propre serveur. Aucune donnée n’est donc transmise à Google, Meta ou à d’autres tiers lors du chargement de la page.",
      "Fonts, photos, preview images and the background video are stored on our own server. No data is sent to Google, Meta or other third parties when the page loads."),

("h2", "Videos von YouTube und Beiträge von Instagram", "Vidéos YouTube et publications Instagram", "YouTube videos and Instagram posts"),
("p", "Wir zeigen Videos aus unserem YouTube-Kanal und Beiträge von unserem Instagram-Konto. Sie werden erst geladen, wenn du auf „Video abspielen“ klickst. Vorher siehst du nur ein Vorschaubild von unserem Server und einen Hinweis.",
      "Nous présentons des vidéos de notre chaîne YouTube et des publications de notre compte Instagram. Elles ne sont chargées que si vous cliquez sur « Lire la vidéo ». Auparavant, vous ne voyez qu’une vignette provenant de notre serveur et un avertissement.",
      "We show videos from our YouTube channel and posts from our Instagram account. They only load when you click “Play video”. Before that, you only see a preview image from our server and a notice."),
("p", "Nach deinem Klick verbindet sich dein Browser mit dem jeweiligen Anbieter. Dieser erhält mindestens deine IP-Adresse und Angaben zu deinem Gerät und kann Cookies setzen. Grundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 25 Abs. 1 TDDDG).",
      "Après votre clic, votre navigateur se connecte au service concerné. Celui-ci reçoit au minimum votre adresse IP et des informations sur votre appareil et peut déposer des cookies. La base juridique est votre consentement (art. 6, par. 1, point a) du RGPD, § 25, al. 1 TDDDG).",
      "After your click, your browser connects to the provider. The provider receives at least your IP address and information about your device and may set cookies. The legal basis is your consent (Art. 6 (1) (a) GDPR, § 25 (1) TDDDG)."),
("li", "<strong>YouTube:</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Wir binden Videos über youtube-nocookie.com im „erweiterten Datenschutzmodus“ ein. Datenschutzerklärung: https://policies.google.com/privacy",
       "<strong>YouTube :</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irlande. Nous intégrons les vidéos via youtube-nocookie.com en « mode de confidentialité avancé ». Politique de confidentialité : https://policies.google.com/privacy",
       "<strong>YouTube:</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland. We embed videos via youtube-nocookie.com in “privacy-enhanced mode”. Privacy policy: https://policies.google.com/privacy"),
("li", "<strong>Instagram:</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irland. Datenschutzerklärung: https://privacycenter.instagram.com/policy",
       "<strong>Instagram :</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irlande. Politique de confidentialité : https://privacycenter.instagram.com/policy",
       "<strong>Instagram:</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Ireland. Privacy policy: https://privacycenter.instagram.com/policy"),
("p", "Beide Anbieter können Daten auch an ihre Muttergesellschaften in den USA übermitteln. Google LLC und Meta Platforms, Inc. sind nach dem EU-US Data Privacy Framework zertifiziert, für das ein Angemessenheitsbeschluss der EU-Kommission gilt (Art. 45 DSGVO).",
      "Les deux services peuvent également transmettre des données à leurs sociétés mères aux États-Unis. Google LLC et Meta Platforms, Inc. sont certifiés au titre du cadre de protection des données UE–États-Unis (EU-US Data Privacy Framework), qui fait l’objet d’une décision d’adéquation de la Commission européenne (art. 45 du RGPD).",
      "Both providers may also transfer data to their parent companies in the USA. Google LLC and Meta Platforms, Inc. are certified under the EU-US Data Privacy Framework, which is covered by an adequacy decision of the European Commission (Art. 45 GDPR)."),

("h2", "Kontaktformular und E-Mail", "Formulaire de contact et e-mail", "Contact form and email"),
("p", "Wenn du uns über das Kontaktformular oder per E-Mail schreibst, verarbeiten wir deinen Namen, deine E-Mail-Adresse, den Betreff und deine Nachricht, um dir zu antworten (Art. 6 Abs. 1 lit. b und f DSGVO). Das Formular läuft mit dem WordPress-Plugin Contact Form 7 auf unserem Server und schickt deine Angaben per E-Mail an unser Postfach. Wir löschen die Nachrichten, wenn dein Anliegen erledigt ist und keine Aufbewahrungspflicht besteht.",
      "Lorsque vous nous écrivez via le formulaire de contact ou par e-mail, nous traitons votre nom, votre adresse e-mail, l’objet et votre message afin de vous répondre (art. 6, par. 1, points b) et f) du RGPD). Le formulaire fonctionne avec l’extension WordPress Contact Form 7 sur notre serveur et transmet vos informations par e-mail à notre boîte de réception. Nous effaçons les messages lorsque votre demande est traitée et qu’aucune obligation de conservation ne s’applique.",
      "If you write to us via the contact form or by email, we process your name, email address, subject and message in order to reply to you (Art. 6 (1) (b) and (f) GDPR). The form runs on our server with the WordPress plugin Contact Form 7 and sends your details by email to our mailbox. We delete the messages once your request has been dealt with and no retention obligation applies."),

("h2", "Mitgliedschaft", "Adhésion", "Membership"),
("p", "Für den Mitgliedsantrag und die Mitgliederverwaltung verarbeiten wir Vorname, Nachname, E-Mail-Adresse, Anschrift und – wenn du ihn angibst – deinen Geburtstag (Tag und Monat). Wir brauchen diese Angaben, um deine Mitgliedschaft zu führen, dich zu Mitgliederversammlungen einzuladen und dich über die Arbeit des Vereins zu informieren (Art. 6 Abs. 1 lit. b DSGVO).",
      "Pour la demande d’adhésion et la gestion des membres, nous traitons vos prénom, nom, adresse e-mail, adresse postale et – si vous l’indiquez – votre date d’anniversaire (jour et mois). Nous en avons besoin pour gérer votre adhésion, vous inviter aux assemblées générales et vous informer du travail de l’association (art. 6, par. 1, point b) du RGPD).",
      "For the membership application and membership administration, we process your first name, last name, email address, postal address and – if you provide it – your birthday (day and month). We need this information to manage your membership, invite you to general meetings and keep you informed about the association’s work (Art. 6 (1) (b) GDPR)."),
("p", "Weil Wach Auf eine christliche Gemeinschaft ist, lässt deine Mitgliedschaft auf deine religiöse Überzeugung schließen. Solche Daten sind besonders geschützt. Wir verarbeiten sie als Verein mit religiöser Ausrichtung nur im Rahmen unserer Vereinsarbeit für Mitglieder und regelmäßige Kontakte und geben sie ohne deine Einwilligung nicht an Dritte weiter (Art. 9 Abs. 2 lit. d DSGVO).",
      "Wach Auf étant une communauté chrétienne, votre adhésion révèle vos convictions religieuses. Ces données bénéficient d’une protection particulière. En tant qu’association à vocation religieuse, nous ne les traitons que dans le cadre de nos activités pour nos membres et nos contacts réguliers, et ne les communiquons pas à des tiers sans votre consentement (art. 9, par. 2, point d) du RGPD).",
      "Because Wach Auf is a Christian community, your membership reveals your religious beliefs. Such data is specially protected. As an association with a religious aim, we process it only within our activities for members and regular contacts and do not disclose it to third parties without your consent (Art. 9 (2) (d) GDPR)."),
("p", "Dein Einverständnis, dass wir dich per E-Mail kontaktieren, ist freiwillig und jederzeit widerrufbar (Art. 6 Abs. 1 lit. a DSGVO).",
      "Votre accord pour que nous vous contactions par e-mail est facultatif et révocable à tout moment (art. 6, par. 1, point a) du RGPD).",
      "Your agreement that we may contact you by email is voluntary and can be withdrawn at any time (Art. 6 (1) (a) GDPR)."),
("p", f"Die Mitgliederdaten speichern wir {todo('[Ort bzw. Programm eintragen, z. B. in einer passwortgeschützten Tabelle des Vorstands]')}. Nach dem Ende deiner Mitgliedschaft löschen wir sie, sobald sie nicht mehr gebraucht werden. Angaben, die wir aus steuerlichen Gründen aufbewahren müssen (z. B. zu Beiträgen und Spenden), bewahren wir bis zu zehn Jahre auf.",
      f"Nous conservons les données des membres {todo('[lieu ou logiciel à préciser, p. ex. dans un tableau du comité protégé par mot de passe]')}. À la fin de votre adhésion, nous les effaçons dès qu’elles ne sont plus nécessaires. Les informations que nous devons conserver pour des raisons fiscales (par ex. cotisations et dons) sont conservées jusqu’à dix ans.",
      f"We store membership data {todo('[enter place or software, e.g. in a password-protected spreadsheet kept by the board]')}. When your membership ends, we delete it as soon as it is no longer needed. Information we must keep for tax reasons (e.g. on fees and donations) is kept for up to ten years."),

("h2", "Spenden", "Dons", "Donations"),
("p", "Wenn du überweist, erhalten wir über unsere Bank (Freikirchen.Bank eG) deinen Namen, deine IBAN, den Betrag und den Verwendungszweck. Wir nutzen diese Angaben, um die Spende zu verbuchen und auf Wunsch eine Zuwendungsbestätigung auszustellen (Art. 6 Abs. 1 lit. b und c DSGVO). Buchungsbelege bewahren wir nach den steuerrechtlichen Vorschriften zehn Jahre auf.",
      "Lorsque vous faites un virement, nous recevons de notre banque (Freikirchen.Bank eG) votre nom, votre IBAN, le montant et la référence. Nous utilisons ces informations pour comptabiliser le don et, sur demande, établir un reçu fiscal (art. 6, par. 1, points b) et c) du RGPD). Les pièces comptables sont conservées dix ans conformément au droit fiscal allemand.",
      "When you make a bank transfer, our bank (Freikirchen.Bank eG) gives us your name, IBAN, the amount and the payment reference. We use this information to record the donation and, on request, to issue a donation receipt (Art. 6 (1) (b) and (c) GDPR). Accounting records are kept for ten years in accordance with German tax law."),
("p", "Wenn du über PayPal spendest, wirst du zu PayPal weitergeleitet. PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxemburg, verarbeitet deine Zahlungsdaten in eigener Verantwortung; wir erhalten nur die Angaben zur Zahlung. Datenschutzerklärung: https://www.paypal.com/de/webapps/mpp/ua/privacy-full",
      "Si vous donnez via PayPal, vous êtes redirigé vers PayPal. PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxembourg, traite vos données de paiement sous sa propre responsabilité ; nous ne recevons que les informations relatives au paiement. Politique de confidentialité : https://www.paypal.com/fr/webapps/mpp/ua/privacy-full",
      "If you donate via PayPal, you are redirected to PayPal. PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxembourg, processes your payment data under its own responsibility; we only receive the payment details. Privacy policy: https://www.paypal.com/uk/webapps/mpp/ua/privacy-full"),

("h2", "Newsletter per E-Mail", "Newsletter par e-mail", "Newsletter by email"),
("p", f"Wenn du dich für den Newsletter einträgst, speichern wir deine E-Mail-Adresse und schicken dir Neuigkeiten und Termine per E-Mail aus unserem Vereinspostfach. {todo('Nach der Anmeldung bitten wir dich per E-Mail, sie zu bestätigen.')} Grundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). {todo('Wir verschicken den Newsletter so, dass andere Empfänger deine Adresse nicht sehen (Bcc).')}",
      f"Si vous vous inscrivez à la newsletter, nous enregistrons votre adresse e-mail et vous envoyons des nouvelles et des dates par e-mail depuis la boîte de l’association. {todo('Après votre inscription, nous vous demandons de la confirmer par e-mail.')} La base juridique est votre consentement (art. 6, par. 1, point a) du RGPD). {todo('Nous envoyons la newsletter de sorte que les autres destinataires ne voient pas votre adresse (Cci).')}",
      f"If you sign up for the newsletter, we store your email address and send you news and dates by email from the association’s mailbox. {todo('After you sign up, we ask you to confirm by email.')} The legal basis is your consent (Art. 6 (1) (a) GDPR). {todo('We send the newsletter so that other recipients cannot see your address (Bcc).')}"),
("p", f"Du kannst dich jederzeit abmelden: Antworte einfach auf eine Newsletter-E-Mail oder schreib an {MAIL}. Dann löschen wir deine Adresse aus dem Verteiler.",
      f"Vous pouvez vous désinscrire à tout moment : répondez simplement à une newsletter ou écrivez à {MAIL}. Nous supprimons alors votre adresse de la liste de diffusion.",
      f"You can unsubscribe at any time: just reply to a newsletter email or write to {MAIL}. We will then remove your address from the mailing list."),

("h2", "Tickets und Anmeldung zu Veranstaltungen", "Billets et inscription aux événements", "Tickets and event registration"),
("p", "Für Konferenzen und Retraiten buchst du Tickets direkt auf unserer Website. Die Buchung läuft über das WordPress-Plugin „Event Tickets“ mit seiner Kasse „Tickets Commerce“; deine Angaben werden auf unserem Server gespeichert. Dabei verarbeiten wir:",
      "Pour les conférences et les retraites, vous réservez vos billets directement sur notre site. La réservation passe par l’extension WordPress « Event Tickets » et son module de paiement « Tickets Commerce » ; vos informations sont enregistrées sur notre serveur. Nous traitons alors :",
      "You book tickets for conferences and retreats directly on our website. Booking runs on the WordPress plugin “Event Tickets” and its checkout, “Tickets Commerce”; your details are stored on our server. We process:"),
("li", "Name und E-Mail-Adresse der Person, die bucht, und für jedes Ticket Vorname, Nachname und E-Mail-Adresse der Person, die teilnimmt",
       "le nom et l’adresse e-mail de la personne qui réserve et, pour chaque billet, le prénom, le nom et l’adresse e-mail de la personne qui participe",
       "the name and email address of the person booking, and for each ticket the first name, last name and email address of the person attending"),
("li", "wie viele Kinder von 8 bis 14 Jahren mitkommen und ab welchem Tag ihr dabei seid",
       "le nombre d’enfants de 8 à 14 ans qui vous accompagnent et le jour à partir duquel vous êtes présents",
       "how many children aged 8 to 14 are coming with you and from which day you will be there"),
("li", "Ticketart, Preis, Zahlungsart und Buchungsnummer sowie den Stand von Buchung und Zahlung",
       "le type de billet, le prix, le mode de paiement et le numéro de réservation, ainsi que l’état de la réservation et du paiement",
       "the ticket type, price, payment method and booking number, and the status of the booking and of the payment"),
("p", f"Wir brauchen diese Angaben, um deine Buchung abzuwickeln, dir Bestätigung und Tickets per E-Mail zu schicken, die Veranstaltung zu planen – etwa Essen und Kinderprogramm – und dich über Änderungen zu informieren. Grundlage ist der Vertrag über deine Teilnahme (Art. 6 Abs. 1 lit. b DSGVO). {todo('Solange du buchst, merkt sich das Plugin deine Auswahl in einem technisch notwendigen Cookie (§ 25 Abs. 2 Nr. 2 TDDDG).')}",
      f"Nous avons besoin de ces informations pour traiter votre réservation, vous envoyer la confirmation et les billets par e-mail, organiser l’événement – par exemple les repas et le programme pour les enfants – et vous informer en cas de changement. La base juridique est le contrat relatif à votre participation (art. 6, par. 1, point b) du RGPD). {todo('Pendant la réservation, l’extension mémorise votre sélection dans un cookie techniquement nécessaire (§ 25, al. 2, n° 2 TDDDG).')}",
      f"We need this information to process your booking, send you the confirmation and tickets by email, plan the event – for example meals and the children’s programme – and inform you of any changes. The legal basis is the contract for your participation (Art. 6 (1) (b) GDPR). {todo('While you are booking, the plugin remembers your selection in a technically necessary cookie (§ 25 (2) no. 2 TDDDG).')}"),
("p", "Buchst du Tickets für andere, gib ihre Namen und E-Mail-Adressen bitte nur an, wenn sie einverstanden sind, und sag ihnen, wo sie diese Datenschutzerklärung finden.",
      "Si vous réservez des billets pour d’autres personnes, n’indiquez leurs noms et adresses e-mail qu’avec leur accord et dites-leur où trouver la présente déclaration.",
      "If you book tickets for other people, please only enter their names and email addresses with their agreement, and tell them where to find this privacy policy."),
("p", f"Weil unsere Veranstaltungen christlich sind, kann eine Anmeldung etwas über den Glauben der Teilnehmenden verraten. Wir nutzen die Angaben deshalb nur für die Veranstaltung. Soweit dafür deine ausdrückliche Einwilligung nötig ist, bitten wir dich bei der Buchung darum (Art. 9 Abs. 2 lit. a DSGVO); du kannst sie jederzeit für die Zukunft widerrufen. {todo('Rechtlich prüfen lassen, ob und wie die Einwilligung im Buchungsformular abgefragt werden muss.')}",
      f"Nos événements étant chrétiens, une inscription peut révéler quelque chose de la foi des participants. Nous n’utilisons donc ces informations que pour l’événement. Si votre consentement explicite est nécessaire, nous vous le demandons lors de la réservation (art. 9, par. 2, point a) du RGPD) ; vous pouvez le retirer à tout moment pour l’avenir. {todo('À faire vérifier juridiquement : faut-il recueillir ce consentement dans le formulaire de réservation, et sous quelle forme ?')}",
      f"Because our events are Christian, a registration may reveal something about the participants’ faith. We therefore use the information only for the event. Where your explicit consent is required, we ask for it when you book (Art. 9 (2) (a) GDPR); you can withdraw it at any time with effect for the future. {todo('To be checked by a lawyer: whether and how consent must be requested in the booking form.')}"),
("p", f"Nach der Veranstaltung löschen wir die Anmeldedaten, sobald sie nicht mehr gebraucht werden, spätestens nach {todo('[Frist, z. B. drei Monaten]')}. Belege über Zahlungen bewahren wir so lange auf, wie es das Steuerrecht vorschreibt.",
      f"Après l’événement, nous effaçons les données d’inscription dès qu’elles ne sont plus nécessaires, au plus tard au bout de {todo('[délai, p. ex. trois mois]')}. Les justificatifs de paiement sont conservés aussi longtemps que le droit fiscal l’exige.",
      f"After the event, we delete the registration data as soon as it is no longer needed, at the latest after {todo('[period, e.g. three months]')}. Payment records are kept for as long as tax law requires."),
("h3", "Bezahlung mit Stripe oder PayPal", "Paiement avec Stripe ou PayPal", "Paying with Stripe or PayPal"),
("p", "Du bezahlst mit Karte oder SEPA-Lastschrift über Stripe oder mit PayPal. Deine Zahlungsdaten, etwa Kartennummer oder IBAN, gibst du direkt beim jeweiligen Anbieter ein; sie werden nicht auf unserem Server gespeichert. Der Anbieter erhält von uns den Betrag, deinen Namen, deine E-Mail-Adresse und die Angaben zur Bestellung. Wir erhalten von ihm, ob und wann bezahlt wurde, eine Zahlungsnummer und die Angaben, die er zur Zahlung zurückmeldet, bei PayPal etwa Name und E-Mail-Adresse deines PayPal-Kontos. Grundlage ist auch hier Art. 6 Abs. 1 lit. b DSGVO.",
      "Vous payez par carte ou par prélèvement SEPA via Stripe, ou avec PayPal. Vous saisissez vos données de paiement, comme votre numéro de carte ou votre IBAN, directement auprès du prestataire concerné ; elles ne sont pas enregistrées sur notre serveur. Le prestataire reçoit de notre part le montant, votre nom, votre adresse e-mail et les informations de la commande. Nous recevons de sa part l’indication que le paiement a été effectué et sa date, un numéro de paiement et les informations qu’il transmet sur le paiement, par exemple pour PayPal le nom et l’adresse e-mail de votre compte PayPal. La base juridique est ici aussi l’art. 6, par. 1, point b) du RGPD.",
      "You pay by card or SEPA direct debit via Stripe, or with PayPal. You enter your payment details, such as your card number or IBAN, directly with the provider; they are not stored on our server. The provider receives the amount, your name, your email address and the order details from us. We receive from the provider whether and when payment was made, a payment reference and the payment details it reports back, for PayPal for example the name and email address of your PayPal account. Here, too, the legal basis is Art. 6 (1) (b) GDPR."),
("p", f"Die Anbieter verarbeiten deine Zahlungsdaten in eigener Verantwortung, auch um Betrug vorzubeugen und gesetzliche Pflichten zu erfüllen. Auf der Kassenseite lädt dein Browser dafür Programmcode von Stripe und PayPal; dabei erhalten die Anbieter deine IP-Adresse und Angaben zu deinem Gerät und können Cookies setzen. Sie können Daten auch in Länder außerhalb der EU übermitteln, etwa in die USA; Einzelheiten stehen in ihren Datenschutzerklärungen. {todo('Beim Einrichten prüfen: Rolle der Anbieter laut ihren Verträgen (eigene Verantwortung oder Auftragsverarbeitung), ab wann ihr Programmcode auf der Kassenseite lädt, welche Daten Tickets Commerce an Stripe und PayPal übergibt und aus ihrer Antwort mit der Bestellung speichert und welche Cookies Stripe und PayPal auf der Kassenseite setzen (technisch notwendig oder Einwilligung nötig).')}",
      f"Les prestataires traitent vos données de paiement sous leur propre responsabilité, notamment pour prévenir la fraude et remplir leurs obligations légales. Sur la page de paiement, votre navigateur charge à cet effet du code de Stripe et de PayPal ; les prestataires reçoivent alors votre adresse IP et des informations sur votre appareil, et peuvent déposer des cookies. Ils peuvent aussi transférer des données vers des pays situés hors de l’UE, par exemple les États-Unis ; vous trouverez les détails dans leurs politiques de confidentialité. {todo('À vérifier lors de la mise en place : rôle des prestataires selon leurs contrats (responsabilité propre ou sous-traitance), moment où leur code se charge sur la page de paiement, données que Tickets Commerce transmet à Stripe et à PayPal et enregistre avec la commande à partir de leur réponse, et cookies que Stripe et PayPal déposent sur la page de paiement (techniquement nécessaires ou soumis à consentement).')}",
      f"The providers process your payment data under their own responsibility, including to prevent fraud and meet legal obligations. On the checkout page, your browser loads code from Stripe and PayPal for this purpose; the providers receive your IP address and information about your device and may set cookies. They may also transfer data to countries outside the EU, such as the USA; details are in their privacy policies. {todo('To be checked during setup: the providers’ role under their contracts (own responsibility or data processing on our behalf), when their code loads on the checkout page, which data Tickets Commerce passes to Stripe and PayPal and stores with the order from their response, and which cookies Stripe and PayPal set on the checkout page (technically necessary or consent required).')}"),
("li", "<strong>Stripe</strong> (Karte und SEPA-Lastschrift): Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Irland. Datenschutzerklärung: https://stripe.com/de/privacy",
       "<strong>Stripe</strong> (carte et prélèvement SEPA) : Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Irlande. Politique de confidentialité : https://stripe.com/fr/privacy",
       "<strong>Stripe</strong> (card and SEPA direct debit): Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Ireland. Privacy policy: https://stripe.com/privacy"),
("li", "<strong>PayPal:</strong> PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxemburg. Datenschutzerklärung: https://www.paypal.com/de/webapps/mpp/ua/privacy-full",
       "<strong>PayPal :</strong> PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxembourg. Politique de confidentialité : https://www.paypal.com/fr/webapps/mpp/ua/privacy-full",
       "<strong>PayPal:</strong> PayPal (Europe) S.à r.l. et Cie, S.C.A., 22–24 Boulevard Royal, L-2449 Luxembourg. Privacy policy: https://www.paypal.com/uk/webapps/mpp/ua/privacy-full"),
("h3", "Route planen und Kalenderdatei", "Itinéraire et fichier de calendrier", "Directions and calendar file"),
("p", "Auf den Seiten der Veranstaltungen führt der Link „Route planen“ zu Google Maps. Die Karte ist nicht in unsere Seite eingebunden: Erst wenn du auf den Link klickst, öffnet sich Google Maps in einem neuen Tab. Dann erhält Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, wie bei jedem Besuch seiner Website deine IP-Adresse und die Adresse des Veranstaltungsorts. Datenschutzerklärung: https://policies.google.com/privacy",
      "Sur les pages des événements, le lien « Calculer l’itinéraire » mène à Google Maps. La carte n’est pas intégrée à notre page : Google Maps ne s’ouvre, dans un nouvel onglet, que si vous cliquez sur le lien. Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irlande, reçoit alors, comme lors de toute visite de son site, votre adresse IP et l’adresse du lieu de l’événement. Politique de confidentialité : https://policies.google.com/privacy",
      "On the event pages, the “Get directions” link leads to Google Maps. The map is not embedded in our page: Google Maps only opens, in a new tab, when you click the link. Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland, then receives your IP address and the address of the venue, as with any visit to its website. Privacy policy: https://policies.google.com/privacy"),
("p", "Die Kalenderdatei (.ics) zum Herunterladen liegt auf unserem eigenen Server. Beim Herunterladen werden keine Daten an Dritte übertragen.",
      "Le fichier de calendrier (.ics) à télécharger se trouve sur notre propre serveur. Aucune donnée n’est transmise à des tiers lors du téléchargement.",
      "The calendar file (.ics) for download is stored on our own server. No data is sent to third parties when you download it."),

("h2", "Fotos und Videos von Veranstaltungen", "Photos et vidéos des événements", "Photos and videos from events"),
("p", "Bei unseren Veranstaltungen entstehen Fotos und Videos, die wir auf dieser Website und in unseren sozialen Netzwerken zeigen, um von unserer Arbeit zu berichten. Personen, die erkennbar im Mittelpunkt stehen – etwa in Zeugnis-Videos –, zeigen wir nur mit ihrer Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Bei Aufnahmen größerer Gruppen stützen wir uns auf unser berechtigtes Interesse, über unsere Veranstaltungen zu berichten (Art. 6 Abs. 1 lit. f DSGVO).",
      "Lors de nos événements, des photos et vidéos sont réalisées et publiées sur ce site et sur nos réseaux sociaux afin de rendre compte de notre travail. Les personnes clairement mises en avant – par exemple dans les vidéos de témoignage – ne sont montrées qu’avec leur consentement (art. 6, par. 1, point a) du RGPD). Pour les prises de vue de groupes plus larges, nous nous fondons sur notre intérêt légitime à rendre compte de nos événements (art. 6, par. 1, point f) du RGPD).",
      "Photos and videos are taken at our events and shown on this website and on our social networks to report on our work. People who are clearly the focus – for example in testimony videos – are only shown with their consent (Art. 6 (1) (a) GDPR). For pictures of larger groups, we rely on our legitimate interest in reporting on our events (Art. 6 (1) (f) GDPR)."),
("p", "Wenn du auf einem Bild oder Video zu sehen bist und das nicht möchtest, schreib uns – wir nehmen es dann von der Website.",
      "Si vous apparaissez sur une photo ou une vidéo et ne le souhaitez pas, écrivez-nous – nous la retirerons du site.",
      "If you appear in a photo or video and do not want to, write to us – we will take it off the website."),

("h2", "Unsere Auftritte in sozialen Netzwerken", "Nos présences sur les réseaux sociaux", "Our social media presence"),
("p", "Wir sind mit eigenen Seiten auf Facebook, Instagram und YouTube vertreten. Dort gelten die Datenschutzbestimmungen der jeweiligen Plattform; die Anbieter verarbeiten deine Daten auch für eigene Zwecke wie Werbung. Wir verarbeiten deine Daten dort, wenn du uns schreibst oder kommentierst (Art. 6 Abs. 1 lit. f DSGVO).",
      "Nous disposons de pages sur Facebook, Instagram et YouTube. Les règles de confidentialité de chaque plateforme s’y appliquent ; les plateformes traitent aussi vos données à leurs propres fins, comme la publicité. Nous traitons vos données sur ces plateformes lorsque vous nous écrivez ou commentez (art. 6, par. 1, point f) du RGPD).",
      "We have our own pages on Facebook, Instagram and YouTube. The privacy rules of each platform apply there; the platforms also process your data for their own purposes, such as advertising. We process your data there when you message us or comment (Art. 6 (1) (f) GDPR)."),
("p", "Für die Statistiken unserer Facebook- und Instagram-Seite („Insights“) sind wir gemeinsam mit Meta Platforms Ireland Limited verantwortlich. Die Vereinbarung dazu findest du unter https://www.facebook.com/legal/terms/page_controller_addendum. Deine Rechte kannst du am wirksamsten direkt bei Meta geltend machen.",
      "Pour les statistiques de nos pages Facebook et Instagram (« Insights »), nous sommes responsables conjointement avec Meta Platforms Ireland Limited. L’accord correspondant est disponible ici : https://www.facebook.com/legal/terms/page_controller_addendum. Vous pouvez exercer vos droits le plus efficacement directement auprès de Meta.",
      "We are jointly responsible with Meta Platforms Ireland Limited for the statistics of our Facebook and Instagram pages (“Insights”). The agreement can be found at https://www.facebook.com/legal/terms/page_controller_addendum. You can exercise your rights most effectively directly with Meta."),
("li", "<strong>Facebook und Instagram:</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irland – https://www.facebook.com/privacy/policy",
       "<strong>Facebook et Instagram :</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irlande – https://www.facebook.com/privacy/policy",
       "<strong>Facebook and Instagram:</strong> Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Ireland – https://www.facebook.com/privacy/policy"),
("li", "<strong>YouTube:</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland – https://policies.google.com/privacy",
       "<strong>YouTube :</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irlande – https://policies.google.com/privacy",
       "<strong>YouTube:</strong> Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland – https://policies.google.com/privacy"),

("h2", "Wie lange wir Daten speichern", "Durée de conservation", "How long we keep data"),
("p", "Wir speichern personenbezogene Daten nur so lange, wie es für den jeweiligen Zweck nötig ist oder wir gesetzlich dazu verpflichtet sind. Danach löschen wir sie oder schränken die Verarbeitung ein.",
      "Nous ne conservons les données personnelles que le temps nécessaire à la finalité concernée ou aussi longtemps que la loi nous y oblige. Ensuite, nous les effaçons ou en limitons le traitement.",
      "We only keep personal data for as long as is necessary for the purpose in question or as required by law. After that, we delete it or restrict its processing."),

("h2", "Änderungen", "Modifications", "Changes"),
("p", "Wir passen diese Datenschutzerklärung an, wenn sich unsere Website oder unsere Abläufe ändern. Es gilt die hier veröffentlichte Fassung.",
      "Nous adaptons la présente déclaration lorsque notre site ou nos procédures changent. La version publiée ici fait foi.",
      "We update this privacy policy when our website or our procedures change. The version published here applies."),
("p", "Stand: November 2026", "Version : novembre 2026", "Last updated: November 2026"),
]

LANG = {"de": 1, "fr": 2, "en": 3}
TOC_TITLE = {"de": "Inhalt", "fr": "Sommaire", "en": "Contents"}

def linkify(s):
    def rep(m):
        url, tail = m.group(1), ""
        while url[-1] in ".,)":
            tail = url[-1] + tail; url = url[:-1]
        return f'<a href="{url}">{url}</a>{tail}'
    return re.sub(r'(?<![">=/])\b(https?://[^\s<;]+[^\s<;])', rep, s)

def render(lang):
    i = LANG[lang]
    heads = [(n, b[i]) for n, b in enumerate(BLOCKS) if b[0] == "h2"]
    out, in_ul, toc_done = [], False, False
    for n, b in enumerate(BLOCKS):
        t, x = b[0], b[i]
        if t == "li":
            if not in_ul: out.append("<ul>"); in_ul = True
            out.append(f"<li>{linkify(x)}</li>"); continue
        if in_ul: out.append("</ul>"); in_ul = False
        if t == "notice":
            out.append(f'<p class="notice">{x}</p>')
            out.append(f'<h2 id="ds-inhalt">{TOC_TITLE[lang]}</h2>')
            out.append('<ul class="toc">' + "".join(f'<li><a href="#ds-{k}">{h}</a></li>' for k, h in heads) + "</ul>")
        elif t in ("h2", "h3"):
            out.append(f'<{t} id="ds-{n}">{x}</{t}>')
        else:
            out.append(f"<p>{linkify(x)}</p>")
    if in_ul: out.append("</ul>")
    return "\n".join(out)
