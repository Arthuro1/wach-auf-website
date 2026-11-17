# German -> (French, English). Whole text nodes or attribute values.
# French: "vous", Bible Louis Segond 1910. English: King James Version (both public domain).

FRAGMENTS = [
    # Elemente mit gemischtem Inhalt – als HTML-Stück ersetzen
    ('<strong>Joel</strong> erzählt von seiner Erfahrung<small>April 2026</small>',
     '<strong>Joel</strong> raconte son expérience<small>Avril 2026</small>',
     '<strong>Joel</strong> shares his story<small>April 2026</small>'),
    ('<strong>Vulon</strong>, eine Woche nach der Erweckungskonferenz<small>April 2026</small>',
     '<strong>Vulon</strong>, une semaine après la conférence de réveil<small>Avril 2026</small>',
     '<strong>Vulon</strong>, one week after the revival conference<small>April 2026</small>'),
    ('<strong>Mitglieder</strong> über das, was Gott sie gelehrt hat<small>März 2025</small>',
     '<strong>Des membres</strong> racontent ce que Dieu leur a appris<small>Mars 2025</small>',
     '<strong>Members</strong> on what God has taught them<small>March 2025</small>'),
    ('<li><strong>Beten</strong> in einer Erweckungszelle oder dort, wo du lebst.</li>',
     '<li><strong>Prier</strong> dans une cellule de réveil ou là où vous vivez.</li>',
     '<li><strong>Pray</strong> in a revival cell or wherever you live.</li>'),
    ('<li><strong>Mitmachen</strong> mit deinen Gaben bei Einsätzen und Veranstaltungen.</li>',
     '<li><strong>Participer</strong> avec vos dons lors des actions et des événements.</li>',
     '<li><strong>Take part</strong> with your gifts in outreaches and events.</li>'),
    ('<li><strong>Mittragen</strong>, damit die Arbeit in allen vier Regionen weitergeht.</li>',
     '<li><strong>Soutenir</strong> le travail pour qu’il continue dans les quatre régions.</li>',
     '<li><strong>Support</strong> the work so it can continue in all four regions.</li>'),
    ('<span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und bin einverstanden, dass Wach Auf e.V. mich per E-Mail kontaktiert.</span>',
     '<span>J’ai lu la <a href="datenschutz.html">politique de confidentialité</a> et j’accepte que Wach Auf e.V. me contacte par e-mail.</span>',
     '<span>I have read the <a href="datenschutz.html">privacy policy</a> and agree that Wach Auf e.V. may contact me by email.</span>'),
    ('<p>Dieses Video liegt bei <strong data-player-host>YouTube</strong>. Wenn du es abspielst, werden Daten wie deine IP-Adresse an den Anbieter übertragen. Mehr dazu in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>',
     '<p>Cette vidéo est hébergée par <strong data-player-host>YouTube</strong>. Si vous la lancez, des données comme votre adresse IP sont transmises à ce service. Plus d’informations dans la <a href="datenschutz.html">politique de confidentialité</a>.</p>',
     '<p>This video is hosted by <strong data-player-host>YouTube</strong>. If you play it, data such as your IP address is sent to that service. More in our <a href="datenschutz.html">privacy policy</a>.</p>'),
    ('<span>Videos von <span data-player-host>YouTube</span> künftig direkt abspielen</span>',
     '<span>Lire directement les vidéos <span data-player-host>YouTube</span> à l’avenir</span>',
     '<span>Always play <span data-player-host>YouTube</span> videos directly from now on</span>'),
    ('<span>Auf <span data-player-host>YouTube</span> öffnen</span>',
     '<span>Ouvrir sur <span data-player-host>YouTube</span></span>',
     '<span>Open on <span data-player-host>YouTube</span></span>'),
    ('>Tanz &amp; Pantomime<', '>Danse &amp; mime<', '>Dance &amp; mime<'),
]

T = {
    # Kopf, Navigation
    "Wach Auf e.V. – Stärke die Kirche, verändere das Land": ("Wach Auf e.V. – Fortifier l’Église, transformer le pays", "Wach Auf e.V. – Strengthen the church, change the nation"),
    "Wach Auf ist eine Missionsbewegung von Christen aus vielen Nationen und Kirchen. Seit 2001 beten wir für Deutschland und bringen das Evangelium in unsere Städte.": (
        "Wach Auf est un mouvement missionnaire de chrétiens de nombreuses nations et Églises. Depuis 2001, nous prions pour l’Allemagne et portons l’Évangile dans nos villes.",
        "Wach Auf is a mission movement of Christians from many nations and churches. Since 2001 we have been praying for Germany and taking the gospel to our cities."),
    "Zum Inhalt springen": ("Aller au contenu", "Skip to content"),
    "Wach Auf e.V. – Startseite": ("Wach Auf e.V. – Accueil", "Wach Auf e.V. – Home"),
    "Hauptnavigation": ("Navigation principale", "Main navigation"),
    "Über uns": ("Qui sommes-nous", "About us"),
    "Unsere Geschichte": ("Notre histoire", "Our story"),
    "Erweckungszellen": ("Cellules de réveil", "Revival cells"),
    "Veranstaltungen": ("Événements", "Events"),
    "Videos": ("Vidéos", "Videos"),
    "Kontakt": ("Contact", "Contact"),
    "Mitglied werden": ("Devenir membre", "Become a member"),
    "Sprache": ("Langue", "Language"),
    "Menü": ("Menu", "Menu"),

    # Hero
    "Stärke die Kirche.": ("Fortifier l’Église.", "Strengthen the church."),
    "Verändere das Land.": ("Transformer le pays.", "Change the nation."),
    "Wach Auf ist eine Missionsbewegung von Christen aus vielen Nationen, Kirchen und Städten. Seit 2001 beten wir für Deutschland und bringen das Evangelium in unsere Städte.": (
        "Wach Auf est un mouvement missionnaire de chrétiens venus de nombreuses nations, Églises et villes. Depuis 2001, nous prions pour l’Allemagne et portons l’Évangile dans nos villes.",
        "Wach Auf is a mission movement of Christians from many nations, churches and cities. Since 2001 we have been praying for Germany and taking the gospel to our cities."),
    "Erweckungszelle finden": ("Trouver une cellule de réveil", "Find a revival cell"),
    "Mehr über uns": ("En savoir plus", "More about us"),
    "Erweckungskonferenz Fulda 2024": ("Conférence de réveil, Fulda 2024", "Revival conference, Fulda 2024"),
    "Hintergrundvideo anhalten": ("Mettre la vidéo de fond en pause", "Pause background video"),

    # Über uns
    "Keine Gemeinde, sondern ein Netzwerk, das Gemeinden stärkt": ("Pas une Église, mais un réseau qui fortifie les Églises", "Not a church, but a network that strengthens churches"),
    "Wach Auf wurde 2001 in Magdeburg gegründet. Heute verbindet die Bewegung Christen aus unterschiedlichen Nationen, Kirchen und deutschen Städten. Wir bekennen, dass Jesus Christus der Weg, die Wahrheit und das Leben ist – der einzige Weg zu Gott.": (
        "Wach Auf a été fondé en 2001 à Magdebourg. Aujourd’hui, le mouvement rassemble des chrétiens de différentes nations, Églises et villes d’Allemagne. Nous confessons que Jésus-Christ est le chemin, la vérité et la vie – le seul chemin vers Dieu.",
        "Wach Auf was founded in Magdeburg in 2001. Today the movement brings together Christians from different nations, churches and German cities. We confess that Jesus Christ is the way, the truth and the life – the only way to God."),
    "Wir unterstützen Ortsgemeinden vor allem in Fürbitte und Evangelisation. Denn wir glauben: Eine nachhaltige Erweckung in Deutschland braucht eine erweckte Kirche, die bibeltreu lebt und den Missionsbefehl ausführt.": (
        "Nous soutenons les Églises locales surtout dans l’intercession et l’évangélisation. Car nous croyons qu’un réveil durable en Allemagne a besoin d’une Église réveillée, fidèle à la Bible, qui accomplit le mandat missionnaire.",
        "We support local churches above all in intercession and evangelism. We believe that lasting revival in Germany needs an awakened church that lives by the Bible and carries out the Great Commission."),
    "Gegründet": ("Fondé", "Founded"),
    "2001 in Magdeburg": ("2001 à Magdebourg", "2001 in Magdeburg"),
    "Eingetragener Verein": ("Association déclarée", "Registered association"),
    "seit 2013": ("depuis 2013", "since 2013"),
    "Mitglieder": ("Membres", "Members"),
    "rund 90": ("environ 90", "about 90"),
    "Regionen": ("Régions", "Regions"),
    "4, für alle 16 Bundesländer": ("4, pour les 16 Länder", "4, covering all 16 federal states"),
    "Wach auf – Wer sind wir?": ("Wach Auf – Qui sommes-nous ? (en allemand)", "Wach Auf – Who are we? (in German)"),
    "Wer sind wir?": ("Qui sommes-nous ?", "Who are we?"),
    "Wach Auf in knapp drei Minuten": ("Wach Auf en moins de trois minutes (en allemand)", "Wach Auf in under three minutes (in German)"),
    "Christen stehen im Kreis und beten gemeinsam": ("Des chrétiens prient ensemble en cercle", "Christians standing in a circle, praying together"),

    # Geschichte
    "27. Januar 2001": ("27 janvier 2001", "27 January 2001"),
    "Wo alles begann": ("Là où tout a commencé", "Where it all began"),
    "Drei junge Christen aus Kamerun, zum Studium nach Deutschland gekommen, verbringen eine Nacht im Gebet und stellen sich Gott für dieses Land zur Verfügung. Daraus ist Wach Auf geworden.": (
        "Trois jeunes chrétiens du Cameroun, venus étudier en Allemagne, passent une nuit dans la prière et se mettent à la disposition de Dieu pour ce pays. C’est ainsi qu’est né Wach Auf.",
        "Three young Christians from Cameroon, who had come to Germany to study, spent a night in prayer and offered themselves to God for this country. That is how Wach Auf began."),
    "Ende 2000": ("Fin 2000", "Late 2000"),
    "Im Gespräch und im Gebet merken die drei Studenten, dass sie dieselbe Last tragen: Gott liebt die Menschen in diesem Land, und die Gemeinde braucht eine Erweckung. Von deutscher Kultur wissen sie noch wenig – aber sie spüren, dass Gott einen Plan für Deutschland hat.": (
        "En échangeant et en priant, les trois étudiants découvrent qu’ils portent le même fardeau : Dieu aime les gens de ce pays, et l’Église a besoin d’un réveil. Ils connaissent encore peu la culture allemande – mais ils sentent que Dieu a un plan pour l’Allemagne.",
        "Through conversation and prayer the three students realise they carry the same burden: God loves the people of this country, and the church needs revival. They still know little about German culture – but they sense that God has a plan for Germany."),
    "27. Januar 2001, Magdeburg": ("27 janvier 2001, Magdebourg", "27 January 2001, Magdeburg"),
    "Nach Wochen, in denen jeder für sich gebetet hat, kommen sie zu einer Gebetsnacht zusammen. Jeder wägt ab, was es kostet – und spricht es dann aus:": (
        "Après des semaines où chacun a prié de son côté, ils se retrouvent pour une nuit de prière. Chacun mesure ce que cela coûte – puis le dit à haute voix :",
        "After weeks in which each of them had prayed alone, they meet for a night of prayer. Each weighs what it will cost – and then says it out loud:"),
    "„Vater, ich bin bereit.“": ("« Père, je suis prêt. »", "“Father, I am ready.”"),
    "Der Vers, der die drei in dieser Nacht prägte, ist bis heute unser Leitvers: Jesaja 6,8.": (
        "Le verset qui a marqué les trois cette nuit-là est aujourd’hui encore notre verset directeur : Ésaïe 6.8.",
        "The verse that shaped the three of them that night is still our guiding verse today: Isaiah 6:8."),
    "Februar 2001": ("Février 2001", "February 2001"),
    "Einen Monat später sind sie zu viert. Sie besuchen eine Stadt nach der anderen und laden Geschwister ein, mit ins Boot zu steigen.": (
        "Un mois plus tard, ils sont quatre. Ils visitent une ville après l’autre et invitent frères et sœurs à monter dans le bateau.",
        "A month later there are four of them. They visit one city after another and invite brothers and sisters to come on board."),
    "Juli 2001, Stuttgart": ("Juillet 2001, Stuttgart", "July 2001, Stuttgart"),
    "Beim Treffen in Stuttgart sind es schon 25.": ("À la rencontre de Stuttgart, ils sont déjà 25.", "At the meeting in Stuttgart there are already 25."),
    "Ein Jahr später kommen fast 100 Menschen zusammen. Auf die ersten Gebetsnächte folgen Bibelarbeiten und Gebetsfreizeiten – und viele Gemeinden öffnen ihre Türen.": (
        "Un an plus tard, près de 100 personnes se rassemblent. Aux premières nuits de prière s’ajoutent des études bibliques et des retraites de prière – et de nombreuses Églises ouvrent leurs portes.",
        "A year later almost 100 people gather. The first nights of prayer are followed by Bible studies and prayer retreats – and many churches open their doors."),
    "Wach Auf wird ein eingetragener Verein.": ("Wach Auf devient une association déclarée (e.V.).", "Wach Auf becomes a registered association (e.V.)."),
    "25. Juni 2022, Bonn": ("25 juin 2022, Bonn", "25 June 2022, Bonn"),
    "20 Jahre Wach Auf: Wir feiern gemeinsam, was Gott aus einer Gebetsnacht gemacht hat.": (
        "20 ans de Wach Auf : nous célébrons ensemble ce que Dieu a fait d’une nuit de prière.",
        "20 years of Wach Auf: together we celebrate what God has made of one night of prayer."),
    "20-jähriges Jubiläum – Einladung": ("20e anniversaire – invitation (en allemand)", "20th anniversary – invitation (in German)"),
    "Einladung zum Jubiläum ansehen": ("Voir l’invitation à l’anniversaire", "Watch the anniversary invitation"),
    "Heute": ("Aujourd’hui", "Today"),
    "Acht Erweckungszellen in vier Regionen, rund 90 Mitglieder aus vielen Nationen – und bei jeder Konferenz neue Gesichter.": (
        "Huit cellules de réveil dans quatre régions, environ 90 membres de nombreuses nations – et de nouveaux visages à chaque conférence.",
        "Eight revival cells in four regions, about 90 members from many nations – and new faces at every conference."),
    "Die Gründer erzählen": ("Les fondateurs racontent", "The founders tell the story"),
    "Wie Wach Auf entstanden ist – Interview mit einem Mitgründer": ("Comment Wach Auf est né – entretien avec un cofondateur (en allemand)", "How Wach Auf began – interview with a co-founder (in German)"),
    "Wie Wach Auf entstanden ist": ("Comment Wach Auf est né", "How Wach Auf began"),
    "Ein Mitgründer erzählt": ("Un cofondateur raconte (en allemand)", "A co-founder tells the story (in German)"),
    "„Ich sehe einfach die Hand Gottes, die uns lenkt.“": ("« Je vois simplement la main de Dieu qui nous conduit. »", "“I simply see the hand of God guiding us.”"),
    "Was Wach Auf will – Interview mit einem früheren Vorsitzenden": ("Ce que veut Wach Auf – entretien avec un ancien président (en allemand)", "What Wach Auf is about – interview with a former chairman (in German)"),
    "Was Wach Auf will": ("Ce que veut Wach Auf", "What Wach Auf is about"),
    "Ein früherer Vorsitzender über die Vision": ("Un ancien président parle de la vision (en allemand)", "A former chairman on the vision (in German)"),
    "„Unser Ziel ist es, selbst erweckt zu sein – und dann andere zu erwecken.“": ("« Notre but est d’être nous-mêmes réveillés – puis de réveiller les autres. »", "“Our goal is to be revived ourselves – and then to awaken others.”"),
    "In Dankbarkeit": ("Avec gratitude", "With gratitude"),
    "Wir danken den Gründern und allen, die seit 2001 gebetet, Türen geöffnet und diesen Weg mitgegangen sind. Viele der ersten Geschwister leben heute in anderen Städten und Ländern – ihr Gebet trägt diese Bewegung bis heute. Die Vision ist dieselbe geblieben. Jetzt ist unsere Generation dran, sie weiterzutragen.": (
        "Nous remercions les fondateurs et tous ceux qui, depuis 2001, ont prié, ouvert des portes et fait ce chemin avec nous. Beaucoup des premiers frères et sœurs vivent aujourd’hui dans d’autres villes et d’autres pays – leur prière porte ce mouvement jusqu’à aujourd’hui. La vision est restée la même. C’est maintenant à notre génération de la porter plus loin.",
        "We thank the founders and everyone who, since 2001, has prayed, opened doors and walked this road with us. Many of the first brothers and sisters now live in other cities and countries – their prayers still carry this movement today. The vision has stayed the same. Now it is our generation’s turn to carry it on."),
    "Die Vision mittragen": ("Porter la vision avec nous", "Carry the vision with us"),

    # Vision
    "Worauf unsere Vision steht": ("Les fondements de notre vision", "What our vision stands on"),
    "Wir vertrauen Gott für einen Wind der Erweckung, der über ganz Deutschland weht. Drei Säulen tragen unsere Arbeit.": (
        "Nous comptons sur Dieu pour un vent de réveil qui souffle sur toute l’Allemagne. Trois piliers portent notre travail.",
        "We trust God for a wind of revival blowing across all of Germany. Three pillars carry our work."),
    "Fürbitte": ("Intercession", "Intercession"),
    "Wir beten regelmäßig und gezielt für unsere Städte, unsere Gemeinden und für Deutschland.": (
        "Nous prions régulièrement et de façon ciblée pour nos villes, nos Églises et pour l’Allemagne.",
        "We pray regularly and specifically for our cities, our churches and for Germany."),
    "Evangelisation": ("Évangélisation", "Evangelism"),
    "Gemeinsam mit Ortsgemeinden gehen wir auf Menschen zu und laden sie ein, Jesus kennenzulernen.": (
        "Avec les Églises locales, nous allons vers les gens et les invitons à découvrir Jésus.",
        "Together with local churches we reach out to people and invite them to get to know Jesus."),
    "Unterweisung im Wort": ("Enseignement de la Parole", "Teaching of the Word"),
    "Wir lernen zusammen aus der Bibel und wachsen im Glauben – in echter Gemeinschaft nach dem Vorbild der Urgemeinde.": (
        "Nous apprenons ensemble de la Bible et grandissons dans la foi – dans une vraie communion, à l’exemple de l’Église primitive.",
        "We learn from the Bible together and grow in faith – in true fellowship, following the example of the early church."),
    "Grafik: Thema des Jahres 2026 – Ausgerüstet zur Alltagsmission": ("Visuel : thème de l’année 2026 – Équipés pour la mission au quotidien", "Graphic: theme of the year 2026 – Equipped for everyday mission"),
    "Jahresthema 2026: Ausgerüstet zur Alltagsmission": ("Thème de l’année 2026 : équipés pour la mission au quotidien", "Theme for 2026: Equipped for everyday mission"),
    "Nach einem Jahr über ausgewogenen Dienst geht es jetzt um den Alltag: Jede und jeder von uns soll die nötige Ausrüstung bekommen, um dort, wo wir leben und arbeiten, Zeuge Christi zu sein.": (
        "Après une année consacrée à un service équilibré, l’accent est mis sur le quotidien : chacun et chacune doit recevoir l’équipement nécessaire pour être témoin du Christ là où il vit et travaille.",
        "After a year focused on balanced service, the focus now is everyday life: each of us should receive what we need to be a witness for Christ wherever we live and work."),
    "vgl. 2. Korinther 2,14": ("cf. 2 Corinthiens 2.14", "cf. 2 Corinthians 2:14"),
    "„Wen soll ich senden, und wer wird für uns gehen? Da sprach ich: Hier bin ich, sende mich!“": (
        "« Qui enverrai-je, et qui marchera pour nous ? Je répondis : Me voici, envoie-moi. »",
        "“Whom shall I send, and who will go for us? Then said I, Here am I; send me.”"),
    "Jesaja 6,8": ("Ésaïe 6.8", "Isaiah 6:8"),

    # Zeugnisse
    "Was Menschen bei uns erleben": ("Ce que vivent les gens parmi nous", "What people experience with us"),
    "Nach jeder Konferenz erzählen Geschwister, was Gott in ihrem Leben bewegt hat. Hier sind ein paar Stimmen.": (
        "Après chaque conférence, des frères et sœurs racontent ce que Dieu a fait dans leur vie. Voici quelques témoignages (en allemand).",
        "After every conference, brothers and sisters share what God has done in their lives. Here are a few of their stories (in German)."),
    "Mehr Stimmen auf Instagram": ("Plus de témoignages sur Instagram", "More stories on Instagram"),
    "Joel erzählt von seiner Erfahrung": ("Joel raconte son expérience", "Joel shares his story"),
    "Vulon, eine Woche nach der Erweckungskonferenz": ("Vulon, une semaine après la conférence de réveil", "Vulon, one week after the revival conference"),
    "Was hat Gott dich gelehrt? Mitglieder antworten": ("Qu’est-ce que Dieu t’a appris ? Des membres répondent", "What has God taught you? Members answer"),

    # Zellen
    "Karte von Deutschland mit den acht Städten, in denen sich Erweckungszellen treffen": ("Carte de l’Allemagne avec les huit villes où se réunissent les cellules de réveil", "Map of Germany showing the eight cities where revival cells meet"),
    "Magdeburg, seit 2001": ("Magdebourg, depuis 2001", "Magdeburg, since 2001"),
    "Hannover": ("Hanovre", "Hanover"),
    "München": ("Munich", "Munich"),
    "Erweckungszellen in acht Städten": ("Des cellules de réveil dans huit villes", "Revival cells in eight cities"),
    "In einer Erweckungszelle treffen sich Christen aus verschiedenen Gemeinden. Sie beten für ihre Stadt, stärken ihre Ortsgemeinden und erreichen Menschen mit dem Evangelium. Je nach Stadt trifft sich eine Zelle ein- bis viermal im Monat.": (
        "Dans une cellule de réveil, des chrétiens de différentes Églises se retrouvent. Ils prient pour leur ville, fortifient leurs Églises locales et atteignent les gens avec l’Évangile. Selon la ville, une cellule se réunit d’une à quatre fois par mois.",
        "In a revival cell, Christians from different churches meet. They pray for their city, strengthen their local churches and reach people with the gospel. Depending on the city, a cell meets one to four times a month."),
    "Nord": ("Nord", "North"),
    "Alle übrigen Bundesländer": ("Tous les autres Länder", "All other federal states"),
    "Nordrhein-Westfalen": ("Rhénanie-du-Nord-Westphalie", "North Rhine-Westphalia"),
    "Hessen, Rheinland-Pfalz, Saarland": ("Hesse, Rhénanie-Palatinat, Sarre", "Hesse, Rhineland-Palatinate, Saarland"),
    "Süd": ("Sud", "South"),
    "Bayern, Baden-Württemberg": ("Bavière, Bade-Wurtemberg", "Bavaria, Baden-Württemberg"),
    "Wähle eine Stadt, um eine Zelle kennenzulernen. Deine Stadt ist nicht dabei? Schreib uns trotzdem – vielleicht entsteht bei dir die nächste Zelle.": (
        "Choisissez une ville pour découvrir sa cellule. Votre ville n’y figure pas ? Écrivez-nous quand même – la prochaine cellule naîtra peut-être chez vous.",
        "Choose a city to get to know its cell. Your city isn’t listed? Write to us anyway – the next cell might start where you live."),
    "Komm einfach mal vorbei. Schreib uns kurz, dann bringen wir dich mit den Leuten vor Ort in Kontakt und sagen dir, wann das nächste Treffen ist.": (
        "Passez nous voir, tout simplement. Écrivez-nous un mot : nous vous mettrons en contact avec les personnes sur place et vous dirons quand a lieu la prochaine rencontre.",
        "Just come along. Send us a short message and we’ll put you in touch with the people there and tell you when the next meeting is."),

    # Veranstaltungen
    "Konferenzen, Retraiten und Gebetsabende – hier findest du, was als Nächstes ansteht und was zuletzt war.": (
        "Conférences, retraites et soirées de prière – retrouvez ici ce qui est prévu et ce qui a eu lieu récemment.",
        "Conferences, retreats and prayer evenings – find out what’s coming up and what happened recently."),
    "Der nächste Termin steht noch nicht fest.": ("La prochaine date n’est pas encore fixée.", "The next date hasn’t been set yet."),
    "Trag dich in den Newsletter ein, dann erfährst du als Erstes davon.": ("Inscrivez-vous à la newsletter pour l’apprendre en premier.", "Sign up for the newsletter to be the first to know."),
    "E-Mail-Adresse": ("Adresse e-mail", "Email address"),
    "deine@email.de": ("vous@exemple.fr", "you@example.com"),
    "Newsletter abonnieren": ("S’abonner à la newsletter", "Subscribe to the newsletter"),
    "Plenum 1 mit Marco – Gebetskonferenz 2026": ("Plénière 1 avec Marco – conférence de prière 2026 (en allemand)", "Plenary 1 with Marco – prayer conference 2026 (in German)"),
    "Zuletzt: 1.–4. Oktober 2026, Gelsenkirchen": ("Dernièrement : du 1er au 4 octobre 2026, Gelsenkirchen", "Most recently: 1–4 October 2026, Gelsenkirchen"),
    "Gebetskonferenz „Gebet als Vorbereitung für die Mission“": ("Conférence de prière « La prière comme préparation à la mission »", "Prayer conference “Prayer as preparation for mission”"),
    "Verpasst? Das erste Plenum mit Marco kannst du hier in voller Länge ansehen.": (
        "Vous l’avez manquée ? Regardez ici la première plénière avec Marco en entier (en allemand).",
        "Missed it? Watch the first plenary session with Marco in full here (in German)."),
    "Rückblick auf unsere Konferenzen": ("Retour sur nos conférences", "Looking back at our conferences"),
    "Zurück": ("Précédent", "Previous"),
    "Weiter": ("Suivant", "Next"),
    "Oktober 2026": ("Octobre 2026", "October 2026"),
    "Gebetskonferenz, Gelsenkirchen": ("Conférence de prière, Gelsenkirchen", "Prayer conference, Gelsenkirchen"),
    "„Gebet als Vorbereitung für die Mission“": ("« La prière comme préparation à la mission »", "“Prayer as preparation for mission”"),
    "Plenum 1 ansehen": ("Voir la plénière 1", "Watch plenary 1"),
    "Regionale Retraite NRW, Bonn": ("Retraite régionale NRW, Bonn", "Regional retreat NRW, Bonn"),
    "„Que ta lumière brille et soit vue de tous“": ("« Que ta lumière brille et soit vue de tous »", "“Que ta lumière brille et soit vue de tous” – let your light shine"),
    "Beitrag auf Instagram": ("Publication sur Instagram", "Post on Instagram"),
    "April 2026": ("Avril 2026", "April 2026"),
    "Erweckungskonferenz, Gelsenkirchen": ("Conférence de réveil, Gelsenkirchen", "Revival conference, Gelsenkirchen"),
    "16.–19. April in der Kirche 62": ("Du 16 au 19 avril à la Kirche 62", "16–19 April at Kirche 62"),
    "Stimmen danach": ("Les témoignages", "The testimonies"),
    "Juni 2025": ("Juin 2025", "June 2025"),
    "Regionale Retraite NRW, Gelsenkirchen": ("Retraite régionale NRW, Gelsenkirchen", "Regional retreat NRW, Gelsenkirchen"),
    "„L’équilibre dans le service“": ("« L’équilibre dans le service »", "“L’équilibre dans le service” – balance in service"),
    "Regionalkonferenz NRW 2025 – Highlights": ("Conférence régionale NRW 2025 – temps forts", "Regional conference NRW 2025 – highlights"),
    "Highlights ansehen": ("Voir les temps forts", "Watch the highlights"),
    "Erweckungskonferenz, Fulda": ("Conférence de réveil, Fulda", "Revival conference, Fulda"),
    "„Feurig für sein Werk“": ("« Brûlants pour son œuvre »", "“On fire for his work”"),
    "Einladung: Feurig für sein Werk – Fulda 2025": ("Invitation : Brûlants pour son œuvre – Fulda 2025 (en allemand)", "Invitation: On fire for his work – Fulda 2025 (in German)"),
    "Einladungsvideo ansehen": ("Voir la vidéo d’invitation", "Watch the invitation video"),
    "Oktober 2024": ("Octobre 2024", "October 2024"),
    "„Sein Volk wird zusammengeführt“": ("« Son peuple est rassemblé »", "“His people are being gathered”"),
    "Erweckungskonferenz Fulda 2024 – Tag 3": ("Conférence de réveil Fulda 2024 – jour 3", "Revival conference Fulda 2024 – day 3"),
    "Tag 3 ansehen": ("Voir le jour 3", "Watch day 3"),
    "November 2023": ("Novembre 2023", "November 2023"),
    "„On Fire“": ("« On Fire »", "“On Fire”"),
    "Trailer ansehen": ("Voir la bande-annonce", "Watch the trailer"),
    "„Wonach Gott sucht“, Teil 2": ("« Ce que Dieu recherche », 2e partie", "“What God is looking for”, part 2"),
    "Wonach Gott sucht, Teil 2 – Rückblick": ("Ce que Dieu recherche, 2e partie – rétrospective (en allemand)", "What God is looking for, part 2 – recap (in German)"),
    "Rückblick ansehen": ("Voir la rétrospective", "Watch the recap"),
    "„Was hast du da in deiner Hand?“": ("« Qu’as-tu dans ta main ? »", "“What is that in your hand?”"),
    "Erweckungskonferenz Fulda 2019 – Rückblick": ("Conférence de réveil Fulda 2019 – rétrospective (en allemand)", "Revival conference Fulda 2019 – recap (in German)"),

    # Mediathek
    "Videos zum Anschauen": ("Vidéos à regarder", "Videos to watch"),
    "Lobpreis, Einsätze in den Städten, Gespräche und Predigten von unserem YouTube-Kanal „Licht in der Stadt“.": (
        "Louange, actions dans les villes, entretiens et prédications de notre chaîne YouTube « Licht in der Stadt » (Lumière dans la ville). Les vidéos sont en allemand.",
        "Worship, outreaches in the cities, conversations and sermons from our YouTube channel “Licht in der Stadt” (Light in the City). The videos are in German."),
    "Alle Videos auf YouTube": ("Toutes les vidéos sur YouTube", "All videos on YouTube"),
    "Videos nach Thema": ("Vidéos par thème", "Videos by topic"),
    "Lobpreis": ("Louange", "Worship"),
    "Licht in der Stadt": ("Lumière dans la ville", "Light in the City"),
    "Interviews": ("Entretiens", "Interviews"),
    "Lehre": ("Enseignement", "Teaching"),
    "My Light – Tanz": ("My Light – danse", "My Light – dance"),
    "Tanz": ("Danse", "Dance"),
    "Yahweh – Tanz von Wach Auf P.S.D": ("Yahweh – danse de Wach Auf P.S.D", "Yahweh – dance by Wach Auf P.S.D"),
    "Tanz von Wach Auf P.S.D": ("Danse de Wach Auf P.S.D", "Dance by Wach Auf P.S.D"),
    "Knocking Skit – Pantomime": ("Knocking Skit – mime", "Knocking Skit – mime"),
    "Pantomime auf der Straße": ("Mime dans la rue", "Street mime"),
    "Licht in der Stadt – Missionseinsatz Essen 2019": ("Lumière dans la ville – mission à Essen 2019 (en allemand)", "Light in the City – outreach in Essen 2019 (in German)"),
    "Missionseinsatz Essen 2019": ("Mission à Essen 2019", "Outreach in Essen 2019"),
    "Rückblick": ("Rétrospective", "Recap"),
    "Licht in der Stadt – Essen, Oktober 2018": ("Lumière dans la ville – Essen, octobre 2018 (en allemand)", "Light in the City – Essen, October 2018 (in German)"),
    "Essen, Oktober 2018": ("Essen, octobre 2018", "Essen, October 2018"),
    "Licht in der Stadt – Magdeburg": ("Lumière dans la ville – Magdebourg (en allemand)", "Light in the City – Magdeburg (in German)"),
    "Magdeburg": ("Magdebourg", "Magdeburg"),
    "Einsatz in der Gründungsstadt": ("Mission dans notre ville fondatrice", "Outreach in our founding city"),
    "Interview mit Arno Backhaus": ("Entretien avec Arno Backhaus (en allemand)", "Interview with Arno Backhaus (in German)"),
    "Licht in der Stadt, Essen 2019": ("Lumière dans la ville, Essen 2019", "Light in the City, Essen 2019"),
    "Interview mit Bastian Decker": ("Entretien avec Bastian Decker (en allemand)", "Interview with Bastian Decker (in German)"),
    "Interview mit Michael Sternkopf": ("Entretien avec Michael Sternkopf (en allemand)", "Interview with Michael Sternkopf (in German)"),
    "Muss jeder evangelisieren? Teil 1": ("Tout le monde doit-il évangéliser ? 1re partie (en allemand)", "Does everyone have to evangelise? Part 1 (in German)"),
    "Muss jeder evangelisieren?": ("Tout le monde doit-il évangéliser ?", "Does everyone have to evangelise?"),
    "Philippe K. und Pastor Daddi im Gespräch": ("Philippe K. et le pasteur Daddi en conversation", "Philippe K. and Pastor Daddi in conversation"),
    "Muss jeder evangelisieren? Teil 2": ("Tout le monde doit-il évangéliser ? 2e partie", "Does everyone have to evangelise? Part 2"),
    "Philippe Kamdem – Wonach Gott sucht": ("Philippe Kamdem – Ce que Dieu recherche (en allemand)", "Philippe Kamdem – What God is looking for (in German)"),
    "Wonach Gott sucht": ("Ce que Dieu recherche", "What God is looking for"),

    # Team
    "Das Leitungsteam": ("L’équipe dirigeante", "The leadership team"),
    "Ehrenamtlich, aus verschiedenen Gemeinden und Städten – und für deine Fragen erreichbar.": (
        "Bénévoles, venus de différentes Églises et villes – et disponibles pour vos questions.",
        "Volunteers from different churches and cities – and happy to answer your questions."),
    "Porträt von Cedric Poutong": ("Portrait de Cedric Poutong", "Portrait of Cedric Poutong"),
    "Porträt von Leonel Ketcha": ("Portrait de Leonel Ketcha", "Portrait of Leonel Ketcha"),
    "Porträt von Thierry Wouanang Yota": ("Portrait de Thierry Wouanang Yota", "Portrait of Thierry Wouanang Yota"),
    "Porträt von Ulrich Quentin Tchoudji": ("Portrait d’Ulrich Quentin Tchoudji", "Portrait of Ulrich Quentin Tchoudji"),
    "Porträt von Stéphane Tchangang": ("Portrait de Stéphane Tchangang", "Portrait of Stéphane Tchangang"),
    "1. Vorsitzender": ("Président", "Chairman"),
    "2. Vorsitzender": ("Vice-président", "Vice-chairman"),
    "Schriftführer": ("Secrétaire", "Secretary"),
    "Schatzmeister": ("Trésorier", "Treasurer"),
    "Berater für interkulturelle Fragen": ("Conseiller pour les questions interculturelles", "Adviser on intercultural questions"),
    "Mehr über Cedric": ("En savoir plus sur Cedric", "More about Cedric"),
    "Mehr über Leonel": ("En savoir plus sur Leonel", "More about Leonel"),
    "Mehr über Thierry": ("En savoir plus sur Thierry", "More about Thierry"),
    "Mehr über Ulrich": ("En savoir plus sur Ulrich", "More about Ulrich"),
    "Mehr über Stéphane": ("En savoir plus sur Stéphane", "More about Stéphane"),
    "E-Mail an Cedric": ("Écrire à Cedric", "Email Cedric"),
    "E-Mail an Leonel": ("Écrire à Leonel", "Email Leonel"),
    "E-Mail an Thierry": ("Écrire à Thierry", "Email Thierry"),
    "E-Mail an Ulrich": ("Écrire à Ulrich", "Email Ulrich"),
    "E-Mail an Stéphane": ("Écrire à Stéphane", "Email Stéphane"),
    "Ich bin mit Muriel verheiratet, wir wohnen mit unseren drei Kindern in Lehrte bei Hannover. Im Christlichen Zentrum Hannover leite ich das Evangelisationsteam und organisiere Outreaches mit anderen Gemeinden der Stadt. Beruflich arbeite ich im Bereich Künstliche Intelligenz.": (
        "Je suis marié à Muriel ; nous vivons avec nos trois enfants à Lehrte, près de Hanovre. Au Christliches Zentrum Hannover, je dirige l’équipe d’évangélisation et j’organise des actions avec d’autres Églises de la ville. Professionnellement, je travaille dans le domaine de l’intelligence artificielle.",
        "I am married to Muriel; we live with our three children in Lehrte near Hanover. At Christliches Zentrum Hannover I lead the evangelism team and organise outreaches with other churches in the city. Professionally I work in artificial intelligence."),
    "Ich bin mit Ariane verheiratet, wir wohnen mit unseren zwei Kindern in Königswinter. Unsere Gemeinde ist die Kirche für Bonn (KFB), und wir sind Teil der Erweckungszelle Bonn. Von Beruf bin ich Altenpfleger.": (
        "Je suis marié à Ariane ; nous vivons avec nos deux enfants à Königswinter. Notre Église est la Kirche für Bonn (KFB), et nous faisons partie de la cellule de réveil de Bonn. Je suis aide-soignant auprès des personnes âgées.",
        "I am married to Ariane; we live with our two children in Königswinter. Our church is Kirche für Bonn (KFB), and we are part of the Bonn revival cell. I work as a geriatric nurse."),
    "Ich wohne mit meiner Frau Elisabeth in Berlin und arbeite als Lehrkraft für DaF/DaZ, Grundbildung und Sprachdiagnostik. Unser geistliches Zuhause ist die Every Nation Kirche Berlin, und wir sind Teil der Erweckungszelle Berlin.": (
        "Je vis à Berlin avec mon épouse Elisabeth et je suis enseignant d’allemand langue étrangère et seconde, de formation de base et de diagnostic linguistique. Notre foyer spirituel est l’Église Every Nation de Berlin, et nous faisons partie de la cellule de réveil de Berlin.",
        "I live in Berlin with my wife Elisabeth and teach German as a foreign and second language, basic education and language assessment. Our spiritual home is Every Nation Church Berlin, and we are part of the Berlin revival cell."),
    "Ich arbeite als Softwareentwickler und bin mit Emerencienne verheiratet; wir haben einen Sohn. Wir wohnen in Sankt Augustin, unsere Gemeinde ist das Centrum Lebendiges Wort (CLW), und wir sind Teil der Erweckungszelle Bonn.": (
        "Je suis développeur de logiciels et marié à Emerencienne ; nous avons un fils. Nous vivons à Sankt Augustin, notre Église est le Centrum Lebendiges Wort (CLW), et nous faisons partie de la cellule de réveil de Bonn.",
        "I work as a software developer and am married to Emerencienne; we have a son. We live in Sankt Augustin, our church is Centrum Lebendiges Wort (CLW), and we are part of the Bonn revival cell."),
    "Stéphane ist Pastor der EFG Pforzheim und Gründer der Initiative Across Borders. Er beschäftigt sich mit interkulturellen Studien, Mission aus der Mehrheitswelt und der Transformation der Kirche. Als ehemaliger Vorsitzender von Wach Auf begleitet er das Leitungsteam in der aktuellen Phase der Neuausrichtung.": (
        "Stéphane est pasteur de l’EFG Pforzheim et fondateur de l’initiative Across Borders. Il travaille sur les études interculturelles, la mission venant du monde majoritaire et la transformation de l’Église. Ancien président de Wach Auf, il accompagne l’équipe dirigeante dans la phase actuelle de réorientation.",
        "Stéphane is pastor of EFG Pforzheim and founder of the Across Borders initiative. His work focuses on intercultural studies, mission from the Majority World and the transformation of the church. As a former chairman of Wach Auf, he advises the leadership team in the current phase of reorientation."),

    # Mitmachen
    "Als Mitglied trägst du die Bewegung mit. Der Antrag dauert nur ein paar Minuten.": (
        "En tant que membre, vous portez le mouvement avec nous. La demande ne prend que quelques minutes.",
        "As a member you help carry the movement. The application only takes a few minutes."),
    "Mitgliedsantrag ausfüllen": ("Remplir la demande d’adhésion", "Fill in the membership form"),
    "Spenden": ("Faire un don", "Donate"),
    "Deine Spende macht Gebetsabende, Einsätze und Konferenzen möglich.": (
        "Votre don rend possibles les soirées de prière, les actions et les conférences.",
        "Your gift makes prayer evenings, outreaches and conferences possible."),
    "Empfänger": ("Bénéficiaire", "Recipient"),
    "Bank": ("Banque", "Bank"),
    "Verwendungszweck": ("Référence", "Reference"),
    "Spende, gern mit deinem Namen oder Projekt": ("Don – avec votre nom ou le projet, si vous le souhaitez", "Donation – add your name or project if you like"),
    "IBAN kopieren": ("Copier l’IBAN", "Copy IBAN"),
    "Mit PayPal spenden": ("Donner avec PayPal", "Give with PayPal"),

    # Kontakt
    "Schreib uns": ("Écrivez-nous", "Write to us"),
    "Du möchtest eine Erweckungszelle besuchen, uns in deine Gemeinde einladen oder hast eine Frage? Schreib uns, wir melden uns bei dir.": (
        "Vous souhaitez visiter une cellule de réveil, nous inviter dans votre Église ou vous avez une question ? Écrivez-nous, en français si vous le souhaitez – nous vous répondrons.",
        "Would you like to visit a revival cell, invite us to your church or ask a question? Write to us and we’ll get back to you."),
    "Name": ("Nom", "Name"),
    "Betreff": ("Objet", "Subject"),
    "Nachricht": ("Message", "Message"),
    "Nachricht senden": ("Envoyer le message", "Send message"),

    # Instagram
    "Neues auf Instagram": ("Nouveautés sur Instagram", "Latest on Instagram"),
    "Auf Instagram folgen": ("Suivre sur Instagram", "Follow on Instagram"),
    "Einladung zur Gebetskonferenz vom 1. bis 4. Oktober 2026": ("Invitation à la conférence de prière du 1er au 4 octobre 2026", "Invitation to the prayer conference from 1 to 4 October 2026"),
    "Einladung zur regionalen Retraite NRW in Bonn 2026": ("Invitation à la retraite régionale NRW à Bonn 2026", "Invitation to the regional retreat NRW in Bonn 2026"),
    "Reel: Joel erzählt von seiner Erfahrung": ("Reel : Joel raconte son expérience", "Reel: Joel shares his story"),
    "Reel: Vulon eine Woche nach der Erweckungskonferenz": ("Reel : Vulon, une semaine après la conférence de réveil", "Reel: Vulon one week after the revival conference"),
    "Save the date: Erweckungskonferenz 16. bis 19. April 2026": ("Save the date : conférence de réveil du 16 au 19 avril 2026", "Save the date: revival conference 16 to 19 April 2026"),

    # Footer, Player
    "Stärke die Kirche, verändere das Land.": ("Fortifier l’Église, transformer le pays.", "Strengthen the church, change the nation."),
    "Seiten": ("Pages", "Pages"),
    "Rechtliches": ("Informations légales", "Legal"),
    "Impressum": ("Mentions légales", "Legal notice"),
    "Datenschutz": ("Protection des données", "Privacy policy"),
    "Soziale Medien": ("Réseaux sociaux", "Social media"),
    "Folge uns": ("Suivez-nous", "Follow us"),
    "Video schließen": ("Fermer la vidéo", "Close video"),
    "Video abspielen": ("Lire la vidéo", "Play video"),
}

# Bleiben in allen Sprachen gleich (Namen, Liedtitel, Zahlen …)
SAME = {
    "Wach Auf", "Wach Auf e.V.", "Deutsch", "DE", "Français", "FR", "English", "EN", "2:48", "2002", "2013", "9:50", "5:23",
    "Berlin", "Essen", "Dortmund", "Bonn", "Fulda", "Ludwigshafen", "NRW", "HRS", "1:02:35", "2026", "2025", "2023", "2019",
    "On Fire – Gelsenkirchen 2023", "Hörer des Gebets – Wach-Auf Worship", "7:12", "Hörer des Gebets", "Wach-Auf Worship (Cover)",
    "Sein Reich – Wach-Auf Worship", "4:17", "Sein Reich", "Wach-Auf Worship", "Was hast du da in deiner Hand? (feat. Cynthia Nya)", "7:43",
    "Was hast du da in deiner Hand?", "feat. Cynthia Nya, Fulda 2019", "4:55", "My Light", "4:56", "Yahweh", "4:46", "Knocking Skit",
    "3:32", "4:48", "1:26", "5:22", "Arno Backhaus", "6:04", "Bastian Decker", "2:47", "Michael Sternkopf", "16:32", "24:17", "39:52",
    "Philippe Kamdem, Fulda 2022", "Cedric Poutong", "Leonel Ketcha", "Thierry Wouanang Yota", "Ulrich Quentin Tchoudji",
    "Stéphane Tchangang", "IBAN", "DE36 5009 2100 0001 9959 01", "BIC", "GENODE51BH2", "Freikirchen.Bank eG", "@wach_auf_e.v",
    "Instagram", "YouTube", "Facebook", "©",
}

# ---------- Unterseiten: Mitgliedsantrag, Impressum, Datenschutz ----------
FRAGMENTS += [
    ('<p>Fragen zur Mitgliedschaft? Schreib uns an <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>',
     '<p>Des questions sur l’adhésion ? Écrivez-nous à <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>',
     '<p>Questions about membership? Write to us at <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>'),
    ('<span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und stimme ihr zu. *</span>',
     '<span>J’ai lu la <a href="datenschutz.html">politique de confidentialité</a> et je l’accepte. *</span>',
     '<span>I have read and accept the <a href="datenschutz.html">privacy policy</a>. *</span>'),
]

T.update({
    "Mitglied werden – Wach Auf e.V.": ("Devenir membre – Wach Auf e.V.", "Become a member – Wach Auf e.V."),
    "Werde Mitglied bei Wach Auf e.V. – der Antrag dauert nur ein paar Minuten.": ("Devenez membre de Wach Auf e.V. – la demande ne prend que quelques minutes.", "Become a member of Wach Auf e.V. – the application only takes a few minutes."),
    "Impressum – Wach Auf e.V.": ("Mentions légales – Wach Auf e.V.", "Legal notice – Wach Auf e.V."),
    "Impressum von Wach Auf e.V.": ("Mentions légales de Wach Auf e.V.", "Legal notice of Wach Auf e.V."),
    "Datenschutzerklärung – Wach Auf e.V.": ("Protection des données – Wach Auf e.V.", "Privacy policy – Wach Auf e.V."),
    "Datenschutzerklärung von Wach Auf e.V.": ("Déclaration de protection des données de Wach Auf e.V.", "Privacy policy of Wach Auf e.V."),

    "Als Mitglied trägst du Wach Auf mit: im Gebet, mit deinen Gaben und mit deinem Beitrag. Fülle den Antrag aus, dann melden wir uns per E-Mail bei dir.": (
        "En tant que membre, vous portez Wach Auf avec nous : dans la prière, avec vos dons et par votre contribution. Remplissez la demande, nous vous recontacterons par e-mail.",
        "As a member you help carry Wach Auf: in prayer, with your gifts and with your contribution. Fill in the application and we will get back to you by email."),
    "Was Mitglieder tun": ("Ce que font les membres", "What members do"),
    "Persönliche Angaben": ("Informations personnelles", "Personal details"),
    "Vorname *": ("Prénom *", "First name *"),
    "Nachname *": ("Nom *", "Last name *"),
    "E-Mail-Adresse *": ("Adresse e-mail *", "Email address *"),
    "Geburtstag (Tag und Monat)": ("Date d’anniversaire (jour et mois)", "Birthday (day and month)"),
    "TT.MM.": ("JJ/MM", "DD/MM"),
    "Anschrift": ("Adresse", "Address"),
    "Straße und Hausnummer *": ("Rue et numéro *", "Street and house number *"),
    "PLZ": ("Code postal", "Postcode"),
    "Ort *": ("Ville *", "Town or city *"),
    "Bundesland oder Region *": ("Land ou région *", "State or region *"),
    "Land *": ("Pays *", "Country *"),
    "Ich bin einverstanden, dass Wach Auf e.V. mich per E-Mail kontaktiert.": ("J’accepte que Wach Auf e.V. me contacte par e-mail.", "I agree that Wach Auf e.V. may contact me by email."),
    "Antrag absenden": ("Envoyer la demande", "Send application"),
    "* Pflichtfeld": ("* Champ obligatoire", "* Required field"),

    "Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)": ("Informations conformément au § 5 de la loi allemande sur les services numériques (DDG)", "Information pursuant to § 5 of the German Digital Services Act (DDG)"),
    "Entwurf: Gelb markierte Angaben fehlen noch oder müssen vom Vorstand bestätigt werden.": (
        "Projet : les informations surlignées en jaune manquent encore ou doivent être confirmées par le comité directeur. Traduction à titre informatif – seule la version allemande fait foi.",
        "Draft: details highlighted in yellow are still missing or must be confirmed by the board. Translation for information only – the German version is legally binding."),
    "Anbieter": ("Éditeur", "Provider"),
    "Deutschland": ("Allemagne", "Germany"),
    "Vertreten durch": ("Représentée par", "Represented by"),
    "Den Vorstand: Cedric Poutong (1. Vorsitzender) und Leonel Ketcha (2. Vorsitzender).": (
        "Le comité directeur : Cedric Poutong (président) et Leonel Ketcha (vice-président).",
        "The board: Cedric Poutong (chairman) and Leonel Ketcha (vice-chairman)."),
    "Vertretungsberechtigung laut Satzung prüfen.": ("Pouvoir de représentation à vérifier selon les statuts.", "Check the power of representation in the statutes."),
    "E-Mail:": ("E-mail :", "Email:"),
    "Registereintrag": ("Inscription au registre", "Register entry"),
    "Eingetragen im Vereinsregister.": ("Inscrite au registre des associations (Vereinsregister).", "Registered in the register of associations (Vereinsregister)."),
    "Registergericht:": ("Tribunal d’enregistrement :", "Register court:"),
    "[Amtsgericht eintragen]": ("[tribunal d’instance (Amtsgericht) à compléter]", "[enter local court (Amtsgericht)]"),
    "Registernummer:": ("Numéro d’inscription :", "Register number:"),
    "[VR-Nummer eintragen]": ("[numéro VR à compléter]", "[enter VR number]"),
    "Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV": (
        "Responsable du contenu selon le § 18, al. 2 du traité inter-États allemand sur les médias (MStV)",
        "Responsible for content pursuant to § 18 (2) of the German Interstate Media Treaty (MStV)"),

    "Datenschutzerklärung": ("Déclaration de protection des données", "Privacy policy"),
    "Wie Wach Auf e.V. mit deinen Daten umgeht.": ("Comment Wach Auf e.V. traite vos données.", "How Wach Auf e.V. handles your data."),
})

SAME |= {"Cedric Poutong,", "Prieskamp 1", "31275 Lehrte", "Prieskamp 1, 31275 Lehrte", "info@wach-auf.com"}

POLICY_NOTICE = {
    "fr": '<p class="notice">Traduction non officielle, fournie à titre informatif. Seule la <a href="../datenschutz.html">version allemande</a> fait foi.</p>',
    "en": '<p class="notice">Unofficial translation for information only. Only the <a href="../datenschutz.html">German version</a> is legally binding.</p>',
}
