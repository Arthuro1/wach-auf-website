# German -> (French, English). Whole text nodes or attribute values.
# French: "vous", Bible Louis Segond 1910. English: King James Version (both public domain).

FRAGMENTS = [
    # Elemente mit gemischtem Inhalt – als HTML-Stück ersetzen
    ('<p>Unsere Mitglieder gehören zu vielen verschiedenen Gemeinden in ganz Deutschland. Hier nur einige Beispiele: die Gemeinden unseres <a href="#team">Leitungsteams</a>.</p>',
     '<p>Nos membres font partie de nombreuses Églises différentes dans toute l’Allemagne. Voici seulement quelques exemples : les Églises de notre <a href="#team">équipe dirigeante</a>.</p>',
     '<p>Our members belong to many different churches all over Germany. Here are just a few examples: the churches of our <a href="#team">leadership team</a>.</p>'),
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
    "Wir unterstützen Ortsgemeinden vor allem in Fürbitte und Evangelisation – denn wir glauben, dass Erweckung in Deutschland in der Kirche beginnt.": (
        "Nous soutenons les Églises locales surtout dans l’intercession et l’évangélisation – car nous croyons que le réveil en Allemagne commence dans l’Église.",
        "We support local churches above all in intercession and evangelism – because we believe that revival in Germany begins in the church."),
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
    "Wir vertrauen Gott für einen mächtigen Wind der Erweckung, der über ganz Deutschland weht.": (
        "Nous comptons sur Dieu pour un puissant vent de réveil qui souffle sur toute l’Allemagne.",
        "We trust God for a mighty wind of revival blowing across all of Germany."),
    "Unser Motto": ("Notre devise", "Our motto"),
    "„Stärke die Kirche, verändere das Land!“": ("« Fortifier l’Église, transformer le pays ! »", "“Strengthen the church, change the nation!”"),
    "Eine nachhaltige Erweckung braucht eine erweckte Kirche. In unserer Gesellschaft steht die Kirche vor der Herausforderung, ihre Identität bibeltreu zu leben. Wir wollen, dass sie ihren Platz wieder einnimmt und den Missionsbefehl ausführt.": (
        "Un réveil durable a besoin d’une Église réveillée. Dans notre société, l’Église est confrontée au défi de vivre son identité dans la fidélité à la Bible. Nous voulons qu’elle reprenne sa place et accomplisse le mandat missionnaire.",
        "Lasting revival needs an awakened church. In our society the church faces the challenge of living out its identity faithful to the Bible. We want it to take its place again and carry out the Great Commission."),
    "Unser Ziel": ("Notre but", "Our goal"),
    "Dass Gott seine Herrschaft in Deutschland aufrichtet.": ("Que Dieu établisse son règne en Allemagne.", "That God would establish his reign in Germany."),
    "Dieses eine Ziel haben wir vor Augen – in allem, was wir tun.": (
        "C’est le seul but que nous avons devant les yeux, dans tout ce que nous faisons.",
        "This one goal is before our eyes in everything we do."),
    "Drei Säulen tragen unsere Arbeit": ("Trois piliers portent notre travail", "Three pillars carry our work"),
    "Wir geben unser Ja zum Ruf Gottes – so wie die Gründer in der ersten Gebetsnacht:": (
        "Nous disons oui à l’appel de Dieu – comme les fondateurs lors de la première nuit de prière :",
        "We say yes to God’s call – just as the founders did on that first night of prayer:"),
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
    "„Und ich hörte die Stimme des Herrn, der sprach: Wen soll ich senden, und wer wird für uns gehen? Da sprach ich: Hier bin ich, sende mich!“": (
        "« J’entendis la voix du Seigneur, disant : Qui enverrai-je, et qui marchera pour nous ? Je répondis : Me voici, envoie-moi. »",
        "“Also I heard the voice of the Lord, saying, Whom shall I send, and who will go for us? Then said I, Here am I; send me.”"),
    "Jesaja 6,8 (Elberfelder Bibel)": (
        "Ésaïe 6.8 (Louis Segond)",
        "Isaiah 6:8 (King James Version)"),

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
    "In einer Erweckungszelle treffen sich Christen aus verschiedenen Gemeinden. Sie befassen sich gründlich mit der geistlichen Lage ihrer Stadt, beten für sie und suchen gemeinsam Wege, ihre Ortsgemeinden neu zu beleben. Und sie erreichen Menschen mit dem Evangelium. Je nach Stadt trifft sich eine Zelle ein- bis viermal im Monat.": (
        "Dans une cellule de réveil, des chrétiens de différentes Églises se retrouvent. Ils examinent attentivement la situation spirituelle de leur ville, prient pour elle et cherchent ensemble des moyens de redonner vie à leurs Églises locales. Et ils atteignent les gens avec l’Évangile. Selon la ville, une cellule se réunit d’une à quatre fois par mois.",
        "In a revival cell, Christians from different churches meet. They take a close look at the spiritual condition of their city, pray for it and look together for ways to bring new life to their local churches. And they reach people with the gospel. Depending on the city, a cell meets one to four times a month."),
    "Ein Wächter für deinen Ort.": ("Un veilleur pour votre ville.", "A watchman for where you live."),
    "Jede und jeder ist gefragt: Fühl dich verantwortlich für die geistliche Lage deines Wohnorts, sei ein Wächter für deine Ortsgemeinde und lass dich von Gott gebrauchen, um Menschen zu Christus zu führen.": (
        "Chacun est concerné : sentez-vous responsable de la situation spirituelle de votre lieu de vie, soyez un veilleur pour votre Église locale et laissez Dieu vous utiliser pour conduire des personnes à Christ.",
        "Everyone is needed: feel responsible for the spiritual condition of the place where you live, be a watchman for your local church and let God use you to lead people to Christ."),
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
    "Lobpreis, Einsätze in den Städten, Gespräche und Predigten – von unserem YouTube-Kanal „Licht in der Stadt“ und vom Kanal unserer Region NRW.": (
        "Louange, actions dans les villes, entretiens et prédications – de notre chaîne YouTube « Licht in der Stadt » (Lumière dans la ville) et de celle de notre région NRW. La plupart des vidéos sont en allemand.",
        "Worship, outreaches in the cities, conversations and sermons – from our YouTube channel “Licht in der Stadt” (Light in the City) and the channel of our NRW region. Most of the videos are in German."),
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
    # Kanal der Region NRW (youtube.com/@nrwwach-auf3115), Aufnahmen 2017/2018
    "Der Einzige, dem meine Anbetung gilt – Band der Region NRW": (
        "Der Einzige, dem meine Anbetung gilt – groupe de louange de la région NRW",
        "Der Einzige, dem meine Anbetung gilt – worship band of the NRW region"),
    "Band der Region NRW in Düsseldorf": ("Groupe de louange de la région NRW à Düsseldorf", "NRW region worship band in Düsseldorf"),
    "L’Éternel est bon – Zelle Essen": ("L’Éternel est bon – cellule de réveil d’Essen", "L’Éternel est bon – Essen revival cell"),
    "Zelle Essen, Regionaltreffen NRW 2018": ("Cellule de réveil d’Essen, rencontre régionale NRW 2018", "Essen revival cell, NRW regional meeting 2018"),
    "Lifehouse-Pantomime – Straßeneinsatz in Essen 2017": ("Mime « Lifehouse » – évangélisation de rue à Essen, 2017", "Lifehouse mime – street outreach in Essen, 2017"),
    "Lifehouse-Pantomime": ("Mime « Lifehouse »", "Lifehouse mime"),
    "Straßeneinsatz in Essen 2017": ("Évangélisation de rue à Essen, 2017", "Street outreach in Essen, 2017"),
    "Warum vergisst man Jesus? – Pantomime, Essen 2017": ("Pourquoi oublie-t-on Jésus ? – mime, Essen 2017", "Why do people forget Jesus? – mime, Essen 2017"),
    "Warum vergisst man Jesus?": ("Pourquoi oublie-t-on Jésus ?", "Why do people forget Jesus?"),
    "Pantomime, Straßeneinsatz in Essen 2017": ("Mime, évangélisation de rue à Essen, 2017", "Mime, street outreach in Essen, 2017"),
    "Break Every Chain – Tanz der Zelle Dortmund": ("Break Every Chain – danse de la cellule de réveil de Dortmund", "Break Every Chain – dance by the Dortmund revival cell"),
    "Tanz der Zelle Dortmund, Regionaltreffen NRW 2018": ("Danse de la cellule de réveil de Dortmund, rencontre régionale NRW 2018", "Dance by the Dortmund revival cell, NRW regional meeting 2018"),
    # Erweckungszellen: Video im Kasten der Stadt (data-title am Stadt-Knopf)
    "Lobpreis der Zelle Essen beim Regionaltreffen NRW 2018": (
        "Louange de la cellule de réveil d’Essen à la rencontre régionale NRW 2018",
        "Worship by the Essen revival cell at the NRW regional meeting 2018"),
    "Tanz der Zelle Dortmund beim Regionaltreffen NRW 2018": (
        "Danse de la cellule de réveil de Dortmund à la rencontre régionale NRW 2018",
        "Dance by the Dortmund revival cell at the NRW regional meeting 2018"),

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
    "Ich bin mit Ariane verheiratet, wir wohnen mit unseren drei Kindern in Königswinter. Unsere Gemeinde ist die Kirche für Bonn (KFB), und wir sind Teil der Erweckungszelle Bonn. Von Beruf bin ich Altenpfleger.": (
        "Je suis marié à Ariane ; nous vivons avec nos trois enfants à Königswinter. Notre Église est la Kirche für Bonn (KFB), et nous faisons partie de la cellule de réveil de Bonn. Je suis aide-soignant auprès des personnes âgées.",
        "I am married to Ariane; we live with our three children in Königswinter. Our church is Kirche für Bonn (KFB), and we are part of the Bonn revival cell. I work as a geriatric nurse."),
    "Ich wohne mit meiner Frau Elisabeth in Berlin und arbeite als Lehrkraft für DaF/DaZ, Grundbildung und Sprachdiagnostik. Unser geistliches Zuhause ist die Every Nation Kirche Berlin, und wir sind Teil der Erweckungszelle Berlin.": (
        "Je vis à Berlin avec mon épouse Elisabeth et je suis enseignant d’allemand langue étrangère et seconde, de formation de base et de diagnostic linguistique. Notre foyer spirituel est l’Every Nation Kirche Berlin, et nous faisons partie de la cellule de réveil de Berlin.",
        "I live in Berlin with my wife Elisabeth and teach German as a foreign and second language, basic education and language assessment. Our spiritual home is Every Nation Kirche Berlin, and we are part of the Berlin revival cell."),
    "Ich arbeite als Softwareentwickler und bin mit Emerencienne verheiratet; wir haben drei Kinder. Wir wohnen in Sankt Augustin, unsere Gemeinde ist das Centrum Lebendiges Wort (CLW), und wir sind Teil der Erweckungszelle Bonn.": (
        "Je suis développeur de logiciels et marié à Emerencienne ; nous avons trois enfants. Nous vivons à Sankt Augustin, notre Église est le Centrum Lebendiges Wort (CLW), et nous faisons partie de la cellule de réveil de Bonn.",
        "I work as a software developer and am married to Emerencienne; we have three children. We live in Sankt Augustin, our church is Centrum Lebendiges Wort (CLW), and we are part of the Bonn revival cell."),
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

    # Gemeinsam mit Gemeinden (Quellen: siehe UEBERGABE.md)
    "So arbeiten wir mit Gemeinden zusammen": ("Comment nous travaillons avec les Églises", "How we work with churches"),
    "Mit Gemeinden": ("Avec les Églises", "With churches"),
    "Gemeinsam mit Gemeinden vor Ort": ("Avec les Églises locales", "Together with local churches"),
    "Wach Auf ist keine eigene Gemeinde. Wir sind in deutschen Ortsgemeinden zu Hause, beten und evangelisieren mit ihnen – und Gemeinden öffnen uns ihre Türen für Konferenzen und Einsätze.": (
        "Wach Auf n’est pas une Église à part. Nous sommes membres d’Églises locales allemandes, nous prions et évangélisons avec elles – et des Églises nous ouvrent leurs portes pour des conférences et des actions.",
        "Wach Auf is not a church of its own. We belong to local German churches, pray and share the gospel with them – and churches open their doors to us for conferences and outreaches."),
    "Lobpreisteam auf einer Bühne, auf der Leinwand der deutsche Liedtext „Alle Ehre, König Jesus“": (
        "Équipe de louange sur scène ; sur l’écran, les paroles du chant allemand « Alle Ehre, König Jesus »",
        "Worship team on a stage; on the screen the German lyrics “Alle Ehre, König Jesus”"),
    "Lobpreis auf Deutsch – mit Christen aus vielen Nationen.": ("Louange en allemand – avec des chrétiens de nombreuses nations.", "Worship in German – with Christians from many nations."),
    "Gastgeberin 2026": ("Hôte en 2026", "Host in 2026"),
    "Die evangelische Freikirche im Mülheimer Verband hat uns 2026 zweimal ihre Türen geöffnet: im April für die Erweckungskonferenz und im Oktober für die Gebetskonferenz. Ihr eigener Rückblick auf Instagram: „Abschluss einer wunderbaren Gebetskonferenz mit @wach_auf_e.v“.": (
        "Cette Église évangélique libre, membre du Mülheimer Verband, nous a ouvert ses portes deux fois en 2026 : en avril pour la conférence de réveil et en octobre pour la conférence de prière. Son propre bilan sur Instagram : « Clôture d’une merveilleuse conférence de prière avec @wach_auf_e.v ».",
        "This evangelical free church in the Mülheimer Verband opened its doors to us twice in 2026: in April for the revival conference and in October for the prayer conference. Their own look back on Instagram: “Closing a wonderful prayer conference with @wach_auf_e.v”."),
    "Gastgeberin 2025": ("Hôte en 2025", "Host in 2025"),
    "Die evangelisch-charismatische Freikirche aus dem Bund Freikirchlicher Pfingstgemeinden (BFP) war Gastgeberin unserer Erweckungskonferenz „Feurig für sein Werk“ vom 27. Februar bis 2. März 2025.": (
        "Cette Église libre évangélique et charismatique, membre de la Fédération des Églises pentecôtistes libres (BFP), a accueilli notre conférence de réveil « Brûlants pour son œuvre » du 27 février au 2 mars 2025.",
        "This evangelical charismatic free church, a member of the Federation of Free Pentecostal Churches (BFP), hosted our revival conference “On fire for his work” from 27 February to 2 March 2025."),
    "Einladungsvideo": ("Vidéo d’invitation", "Invitation video"),
    "Gemeinsame Konferenz 2026": ("Conférence commune 2026", "Joint conference 2026"),
    "Im Juli 2026 hat die Gemeinde in Heilbronn eine Erweckungskonferenz in Zusammenarbeit mit unseren Regionen Süd und HRS veranstaltet – mit Lobpreis, Predigten, Workshops und gemeinsamen Straßeneinsätzen.": (
        "En juillet 2026, cette Église de Heilbronn a organisé une conférence de réveil en collaboration avec nos régions Sud et HRS – avec louange, prédications, ateliers et actions d’évangélisation communes dans la rue.",
        "In July 2026 this church in Heilbronn held a revival conference in cooperation with our South and HRS regions – with worship, preaching, workshops and joint street outreaches."),
    "Gemeinsame Einsätze 2018 und 2019": (
        "Actions communes 2018 et 2019",
        "Joint outreaches 2018 and 2019"),
    "Licht in der Stadt auf Instagram": ("Licht in der Stadt sur Instagram", "Licht in der Stadt on Instagram"),
    "Trailer": ("Bande-annonce", "Trailer"),
    "Licht in der Stadt – Essen 2019, Trailer": ("Licht in der Stadt – Essen 2019, bande-annonce (en allemand)", "Licht in der Stadt – Essen 2019, trailer (in German)"),
    "Schulung in der Gemeinde 2021": (
        "Formation dans une Église en 2021",
        "Training in a local church, 2021"),
    "Hier leitet unser Vorsitzender Cedric Poutong das Evangelisationsteam. Mit Geschwistern von Wach Auf hat er einen Workshop gegeben, wie man den Glauben im Alltag weitergibt – mit anschließendem Einsatz auf der Straße.": (
        "Notre président Cedric Poutong y dirige l’équipe d’évangélisation. Avec des frères et sœurs de Wach Auf, il a animé un atelier pour apprendre à partager sa foi au quotidien – suivi d’une action dans la rue.",
        "Our chairman Cedric Poutong leads the evangelism team here. Together with brothers and sisters from Wach Auf he ran a workshop on sharing your faith in everyday life – followed by an outreach on the streets."),
    "Ankündigung auf czh.de": ("Annonce sur czh.de (en allemand)", "Announcement on czh.de (in German)"),
    "Zu Hause in Ortsgemeinden": ("Enracinés dans des Églises locales", "At home in local churches"),
    "Gemeinden unserer Mitglieder": ("Les Églises de nos membres", "Our members’ churches"),
    "(früher Kirche für Bonn)": ("(anciennement Kirche für Bonn)", "(formerly Kirche für Bonn)"),
    "Rückblick auf Instagram": ("Leur bilan sur Instagram", "Their recap on Instagram"),
    "Kirche 62: Abschluss der Gebetskonferenz 2026": (
        "Kirche 62 : clôture de la conférence de prière 2026",
        "Kirche 62: closing of the 2026 prayer conference"),
    "Lade uns in deine Gemeinde ein": ("Invitez-nous dans votre Église", "Invite us to your church"),
    "Du möchtest mit deiner Gemeinde für eure Stadt beten, einen Einsatz planen oder eine Konferenz ausrichten? Wir kommen gern zu euch.": (
        "Votre Église souhaite prier pour sa ville, préparer une action d’évangélisation ou accueillir une conférence ? Nous venons volontiers chez vous.",
        "Would your church like to pray for your city, plan an outreach or host a conference? We’d love to come to you."),
    "Einladung schicken": ("Envoyer une invitation", "Send an invitation"),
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
    "Der Einzige, dem meine Anbetung gilt", "L’Éternel est bon", "Break Every Chain", "4:26", "4:05", "5:36", "5:41", "3:38",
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

SAME |= {"Cedric Poutong,", "Cedric Poutong, Prieskamp 1, 31275 Lehrte", "Prieskamp 1", "31275 Lehrte", "Prieskamp 1, 31275 Lehrte", "info@wach-auf.com"}

POLICY_NOTICE = {
    "fr": '<p class="notice">Traduction non officielle, fournie à titre informatif. Seule la <a href="../datenschutz.html">version allemande</a> fait foi.</p>',
    "en": '<p class="notice">Unofficial translation for information only. Only the <a href="../datenschutz.html">German version</a> is legally binding.</p>',
}
SAME |= {"Kirche 62, Gelsenkirchen", "kirche62.de", "Jesus Haus Gemeinde, Fulda", "jhg-fulda.de",
         "Revival Church Germany, Heilbronn", "Licht in der Stadt, Essen", "Christliches Zentrum Hannover",
         "revival-church.de", "VitaKirche Bonn", "Every Nation Kirche Berlin", "Centrum Lebendiges Wort, Bonn",
         "EFG Pforzheim"}

# Karte „Licht in der Stadt, Essen“: Absatz mit Links zu Gemeinsam für Essen und zur Ev. Allianz Essen
# (beide Websites nur auf Deutsch, darum hreflang="de" in FR/EN)
FRAGMENTS += [
    ('<p>Im Oktober 2018 beteten wir in Essen-Kettwig gemeinsam mit der Evangelisch-Freikirchlichen und der Freien evangelischen Gemeinde für die Stadt. Den Einsatz im Mai 2019 haben wir mit dem Netzwerk „<a href="https://gemeinsam-fuer-essen.jimdosite.com/" target="_blank" rel="noopener">Gemeinsam für Essen</a>“ und der <a href="https://ev-allianz-essen.de/" target="_blank" rel="noopener">Evangelischen Allianz</a> gestaltet – Interviews gaben uns damals der Liedermacher Arno Backhaus und Pastor Bastian Decker.</p>',
     '<p>En octobre 2018, nous avons prié pour la ville à Essen-Kettwig avec deux Églises libres du quartier, l’EFG et la FeG. Nous avons mené l’action de mai 2019 avec le réseau « <a href="https://gemeinsam-fuer-essen.jimdosite.com/" target="_blank" rel="noopener" hreflang="de">Gemeinsam für Essen</a> » et l’<a href="https://ev-allianz-essen.de/" target="_blank" rel="noopener" hreflang="de">Alliance évangélique</a> – le chanteur Arno Backhaus et le pasteur Bastian Decker nous ont alors accordé des entretiens.</p>',
     '<p>In October 2018 we prayed for the city in Essen-Kettwig together with two free churches there, the EFG and the FeG. We held the outreach in May 2019 with the network “<a href="https://gemeinsam-fuer-essen.jimdosite.com/" target="_blank" rel="noopener" hreflang="de">Gemeinsam für Essen</a>” and the <a href="https://ev-allianz-essen.de/" target="_blank" rel="noopener" hreflang="de">Evangelical Alliance</a> – songwriter Arno Backhaus and pastor Bastian Decker gave us interviews at the time.</p>'),
]
SAME |= {"Gemeinsam für Essen"}

# ---------- NEW FIRE Essen 2024 (Fotobetrachter im Abschnitt „Gemeinsam mit Gemeinden vor Ort“) ----------
T.update({
    "Lobpreis im Endspurt 2024": ("Louange pour le final en 2024", "Worship in the final stretch, 2024"),
    "Vom 5. bis 6. Januar 2024 lud NEW FIRE zu 24 Stunden Lobpreis, Anbetung und Gebet ins Lighthouse Essen ein – veranstaltet unter dem Dach von „Gemeinsam für Essen“, dem Netzwerk, mit dem wir schon den Einsatz 2019 gestaltet haben. Im Endspurt stand unser Lobpreisteam auf der Bühne.": (
        "Du 5 au 6 janvier 2024, NEW FIRE a invité à 24 heures de louange, d’adoration et de prière au Lighthouse d’Essen – sous l’égide de « Gemeinsam für Essen », le réseau avec lequel nous avions déjà mené l’action de 2019. Dans la dernière ligne droite, c’est notre équipe de louange qui était sur scène.",
        "From 5 to 6 January 2024, NEW FIRE invited people to 24 hours of worship, adoration and prayer at Lighthouse Essen – run under the umbrella of “Gemeinsam für Essen”, the network we had already worked with on the 2019 outreach. In the final stretch, our worship team was on stage."),
    "Die Veranstalter schrieben dazu auf Instagram: „Endspurt – @wach_auf_e.v reißt die Hütte ab“.": (
        "Les organisateurs ont écrit sur Instagram : « Dernière ligne droite – @wach_auf_e.v met le feu ».",
        "The organisers wrote on Instagram: “Final stretch – @wach_auf_e.v is raising the roof”."),
    "Ankündigung auf lighthouse-essen.de": ("Annonce sur lighthouse-essen.de (en allemand)", "Announcement on lighthouse-essen.de (in German)"),
    "Voriges Foto": ("Photo précédente", "Previous photo"),
    "Nächstes Foto": ("Photo suivante", "Next photo"),
    "Fotos: @julialthoff und @holgerkayser": ("Photos : @julialthoff et @holgerkayser", "Photos: @julialthoff and @holgerkayser"),
    "Blick über die Besucher zur Bühne: Lichtstrahlen, die Band und erhobene Hände": (
        "Vue sur les participants et la scène : faisceaux lumineux, le groupe et des mains levées",
        "View over the attendees to the stage: beams of light, the band and raised hands"),
    "Gitarrist im gemusterten Mantel im Gegenlicht": ("Guitariste en manteau à motifs, à contre-jour", "Guitarist in a patterned coat, backlit"),
    "Sänger mit Gitarre am Mikrofon, hinter ihm eine Sängerin": (
        "Chanteur à la guitare au micro, derrière lui une chanteuse",
        "Singer with a guitar at the microphone, a singer behind him"),
    "Bassist mit Kopfhörern breitet im Lobpreis die Arme aus": (
        "Bassiste avec un casque, les bras ouverts dans la louange",
        "Bass player wearing headphones spreads his arms in worship"),
    "Sängerin mit Mikrofon im roten Bühnenlicht": ("Chanteuse au micro dans la lumière rouge de la scène", "Singer with a microphone in red stage light"),
    "Schlagzeuger am Schlagzeug": ("Batteur à la batterie", "Drummer at the drum kit"),
    "Sängerin mit Mikrofon, hinter ihr zwei Sängerinnen und die Band": (
        "Chanteuse au micro, derrière elle deux autres chanteuses et le groupe",
        "Singer with a microphone, two other singers and the band behind her"),
    "Eine Frau streckt im Lobpreis den Arm nach oben, um sie herum Besucher mit erhobenen Händen": (
        "Une femme lève le bras dans la louange, autour d’elle des participants les mains levées",
        "A woman raises her arm in worship, surrounded by attendees with hands lifted"),
    "Sängerin kniet singend auf der Bühne, hinter ihr die Band": (
        "Une chanteuse chante à genoux sur la scène, derrière elle le groupe",
        "A singer kneels on stage as she sings, the band behind her"),
    "Zwei Gitarristen im roten Bühnenlicht": ("Deux guitaristes dans la lumière rouge de la scène", "Two guitarists in red stage light"),
})
SAME |= {"NEW FIRE, Essen"}
