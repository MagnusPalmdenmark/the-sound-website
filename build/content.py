# All words on the site, English and Danish.
# Rule: never name a café, restaurant, shop, room, maker or any other place that is in the book.
# Only public landmarks, nature, history and transport are named.

SITE = 'https://thesound.dk'
DATE = '2026-12-05'

# page id -> (en path, da path)
PATHS = {
    'home':      ('/', '/da/'),
    'nz':        ('/north-zealand/', '/da/nordsjaelland/'),
    'hornbaek':  ('/north-zealand/hornbaek/', '/da/nordsjaelland/hornbaek/'),
    'gilleleje': ('/north-zealand/gilleleje/', '/da/nordsjaelland/gilleleje/'),
    'tisvilde':  ('/north-zealand/tisvildeleje/', '/da/nordsjaelland/tisvildeleje/'),
    'helsingor': ('/north-zealand/helsingor/', '/da/nordsjaelland/helsingor/'),
    'journal':   ('/journal/', '/da/journal/'),
    'car':       ('/journal/north-zealand-without-a-car/', '/da/journal/nordsjaelland-uden-bil/'),
    'choose':    ('/journal/how-we-choose-a-place/', '/da/journal/saadan-vaelger-vi-et-sted/'),
    'hosts':     ('/for-hosts/', '/da/til-vaerter/'),
}

UI = {
    'en': {
        'navMid': 'Vol I · North Zealand', 'join': 'Join the list', 'pill': 'Join the list +',
        'guides': 'Guides', 'journal': 'Journal', 'hosts': 'For hosts', 'home': 'Home',
        'nz': 'North Zealand', 'top': 'Back to top ↑', 'email': 'Email address', 'joinBtn': 'Join',
        'listLabel': 'The list', 'listTitle': 'Be the first to know.',
        'listCopy': 'THE SOUND, Vol I North Zealand, is in the making. The first edition will be 50 copies. Leave your email and you will hear first when it is ready.',
        'inBook': 'In the book',
        'inBookCopy': 'The cafés, tables, rooms and people we chose here are in the book. We keep the list for the book.',
        'read': 'Read', 'facts': 'Good to know', 'more': 'More of North Zealand',
        'lang': 'Dansk', 'langShort': 'DA', 'other': 'da',
        'crumbHome': 'THE SOUND',
        'foot': 'THE SOUND is a collection of printed guidebooks about places. Book one: North Zealand, Denmark.',
    },
    'da': {
        'navMid': 'Bind I · Nordsjælland', 'join': 'Skriv dig op', 'pill': 'Skriv dig op +',
        'guides': 'Guides', 'journal': 'Journal', 'hosts': 'Til værter', 'home': 'Forside',
        'nz': 'Nordsjælland', 'top': 'Til toppen ↑', 'email': 'E-mailadresse', 'joinBtn': 'Skriv mig op',
        'listLabel': 'Listen', 'listTitle': 'Hør det først.',
        'listCopy': 'THE SOUND, bind I Nordsjælland, er undervejs. Første oplag bliver på 50 eksemplarer. Skriv din e-mail, så hører du det først, når bogen er klar.',
        'inBook': 'I bogen',
        'inBookCopy': 'De caféer, borde, værelser og mennesker, vi har valgt her, står i bogen. Listen gemmer vi til bogen.',
        'read': 'Læs', 'facts': 'Godt at vide', 'more': 'Mere Nordsjælland',
        'lang': 'English', 'langShort': 'EN', 'other': 'en',
        'crumbHome': 'THE SOUND',
        'foot': 'THE SOUND er en samling trykte guidebøger om steder. Bog ét: Nordsjælland, Danmark.',
    },
}

# ---------------------------------------------------------------- home
HOME = {
    'en': {
        'title': 'THE SOUND — A guidebook to the best places in North Zealand, Denmark',
        'desc': 'THE SOUND, Vol I: a printed guidebook to the best places in North Zealand (Nordsjælland), Denmark. Over 70 places, bound in canvas. First edition of 50 copies. Join the list.',
        'tags': ['Places', 'Rooms', 'People'],
        'heroLine': 'A collection of books about places.',
        'heroSub': 'Book one · North Zealand',
        'coords': 'Kronborg · 56.04° N · 12.62° E', 'scroll': 'Scroll',
        'about': 'Every place has a sound of its own. Bread coming out of the oven at dawn, the harbour at dusk, waves turning the stones on the beach, the quiet inside an old house. THE SOUND is a collection of books that listens for it, one place at a time, and gathers the places worth knowing into a book to keep. The first book is North Zealand.',
        'firstBook': 'The first book', 'bookOne': 'Book one',
        'bookAlt': 'THE SOUND, book one, North Zealand: a canvas-bound guidebook standing on a stone block',
        'meta1': 'Canvas cover · first edition of 50', 'meta2': 'In the making',
        'bookCopy': 'We know where the good places are. The table worth the drive, the room by the water, the path through the beech forest. THE SOUND gathers them into one book, bound in canvas.',
        'places': 'Places', 'cloudTitle': 'Places worth knowing', 'cloudSub': 'Every one of them in the book. None of them here.',
        'idea': 'The idea',
        'ideas': [
            ('Curated', 'Not every place. Only the ones worth the trip, chosen for their quality, their character and the people behind them.'),
            ('One place, one spread', 'Every place gets a double page of its own: photographs, a drawing from the building archive, the story and the address.'),
            ('An object of the place', 'On the canvas cover sits one small object found along the way. For North Zealand, a flint.'),
            ('Made to keep', 'A book first, then the app and the digital edition. One place at a time, the collection grows.'),
        ],
        'archLabel': '04 — From the archive', 'archTitle': 'Every house has a first drawing.',
        'archAlt': 'An original building drawing from 1918: elevations, section and floor plans',
        'arch1': 'Building drawing · 1918', 'arch2': 'From the building archive',
        'chaptersLabel': 'The chapters',
        'coastLabel': '06 — The coast', 'coastTitle': 'North Zealand, town by town.',
        'coastCopy': 'The coast and forests north of Copenhagen, from Kronborg to the dunes. Our short guides to the towns are open to everyone. The places themselves are in the book.',
        'faqLabel': '07 — Questions', 'faqTitle': 'About the book',
        'faq': [
            ('What is THE SOUND?', 'THE SOUND is a collection of printed guidebooks about places. Each book gathers the places worth knowing in one region: cafés, tables, rooms to stay, makers, art and heritage, beaches and forest paths. The first book is North Zealand (Nordsjælland), the coast and forests north of Copenhagen in Denmark.'),
            ('Which places are in the book?', 'More than 70 places across North Zealand, from Helsingør and Hornbæk to Gilleleje and Tisvildeleje, in twelve chapters such as Café Culture, A Place to Stay and Between Forest &amp; Sea. We keep the list for the book.'),
            ('When can I get it?', 'Vol I is in the making. The first edition will be 50 copies, bound in canvas with a flint on the cover. <a href="#list">Join the list</a> and you will hear first when it is ready.'),
            ('Is there an app or a digital edition?', 'Yes, both follow the printed book.'),
            ('I host guests in North Zealand. Can the book be in my house?', 'That is what it is made for. We are putting together copies for holiday homes, hosts and hotels. <a href="{hosts}">Read more for hosts</a>.'),
            ('How do I get to North Zealand from Copenhagen?', 'By train: the coast line runs from Copenhagen to Helsingør in about 45 minutes, and local lines continue to Hornbæk, Gilleleje and Tisvildeleje. See <a href="{car}">North Zealand without a car</a>.'),
        ],
        'comingLabel': '08 — Coming soon', 'comingTitle': 'Vol I is in the making.',
        'comingCopy': 'The first edition will be 50 copies. The app and the digital edition follow. Leave your email and you will be the first to hear when it is ready.',
        'stackAlt': 'A stack of copies of THE SOUND, Vol I North Zealand',
    },
    'da': {
        'title': 'THE SOUND — Guidebogen til de bedste steder i Nordsjælland',
        'desc': 'THE SOUND, bind I: en trykt guidebog til de bedste steder i Nordsjælland. Over 70 steder, indbundet i lærred. Første oplag på 50 eksemplarer. Skriv dig op.',
        'tags': ['Steder', 'Rum', 'Mennesker'],
        'heroLine': 'En samling bøger om steder.',
        'heroSub': 'Bog ét · Nordsjælland',
        'coords': 'Kronborg · 56,04° N · 12,62° Ø', 'scroll': 'Rul',
        'about': 'Ethvert sted har sin egen lyd. Brød, der kommer ud af ovnen ved daggry, havnen i skumringen, bølgerne, der vender stenene på stranden, stilheden i et gammelt hus. THE SOUND er en samling bøger, der lytter efter den, ét sted ad gangen, og samler de steder, der er værd at kende, i en bog, man gemmer. Den første bog er Nordsjælland.',
        'firstBook': 'Den første bog', 'bookOne': 'Bog ét',
        'bookAlt': 'THE SOUND, bog ét, Nordsjælland: en guidebog indbundet i lærred, stillet på en stenblok',
        'meta1': 'Lærredsomslag · første oplag på 50', 'meta2': 'Undervejs',
        'bookCopy': 'Vi ved, hvor de gode steder er. Bordet, der er turen værd, værelset ved vandet, stien gennem bøgeskoven. THE SOUND samler dem i én bog, indbundet i lærred.',
        'places': 'Steder', 'cloudTitle': 'Steder værd at kende', 'cloudSub': 'Alle sammen i bogen. Ingen af dem her.',
        'idea': 'Idéen',
        'ideas': [
            ('Udvalgt', 'Ikke alle steder. Kun dem, der er turen værd, valgt for deres kvalitet, deres karakter og menneskene bag.'),
            ('Ét sted, ét opslag', 'Hvert sted får sit eget dobbeltopslag: fotografier, en tegning fra bygningsarkivet, historien og adressen.'),
            ('Et objekt fra stedet', 'På lærredsomslaget sidder en lille genstand, fundet undervejs. For Nordsjælland, en flintesten.'),
            ('Lavet til at gemme', 'Først en bog, siden appen og den digitale udgave. Ét sted ad gangen vokser samlingen.'),
        ],
        'archLabel': '04 — Fra arkivet', 'archTitle': 'Hvert hus har en første tegning.',
        'archAlt': 'En original bygningstegning fra 1918: facader, snit og plantegninger',
        'arch1': 'Bygningstegning · 1918', 'arch2': 'Fra bygningsarkivet',
        'chaptersLabel': 'Kapitlerne',
        'coastLabel': '06 — Kysten', 'coastTitle': 'Nordsjælland, by for by.',
        'coastCopy': 'Kysten og skovene nord for København, fra Kronborg til klitterne. Vores korte guides til byerne er åbne for alle. Selve stederne står i bogen.',
        'faqLabel': '07 — Spørgsmål', 'faqTitle': 'Om bogen',
        'faq': [
            ('Hvad er THE SOUND?', 'THE SOUND er en samling trykte guidebøger om steder. Hver bog samler de steder, der er værd at kende i én egn: caféer, borde, steder at bo, håndværkere, kunst og kulturarv, strande og skovstier. Den første bog er Nordsjælland, kysten og skovene nord for København.'),
            ('Hvilke steder er med i bogen?', 'Over 70 steder i hele Nordsjælland, fra Helsingør og Hornbæk til Gilleleje og Tisvildeleje, fordelt på tolv kapitler. Listen gemmer vi til bogen.'),
            ('Hvornår kan jeg få den?', 'Bind I er undervejs. Første oplag bliver på 50 eksemplarer, indbundet i lærred med en flintesten på omslaget. <a href="#list">Skriv dig op</a>, så hører du det først, når den er klar.'),
            ('Kommer der en app eller en digital udgave?', 'Ja, begge følger efter den trykte bog.'),
            ('Jeg har gæster i Nordsjælland. Kan bogen ligge i mit hus?', 'Det er den lavet til. Vi samler eksemplarer til sommerhuse, værter og hoteller. <a href="{hosts}">Læs mere for værter</a>.'),
            ('Hvordan kommer jeg til Nordsjælland fra København?', 'Med tog: Kystbanen kører fra København til Helsingør på omkring 45 minutter, og lokalbanerne fortsætter til Hornbæk, Gilleleje og Tisvildeleje. Se <a href="{car}">Nordsjælland uden bil</a>.'),
        ],
        'comingLabel': '08 — Kommer snart', 'comingTitle': 'Bind I er undervejs.',
        'comingCopy': 'Første oplag bliver på 50 eksemplarer. Appen og den digitale udgave følger efter. Skriv din e-mail, så hører du det først, når bogen er klar.',
        'stackAlt': 'En stak eksemplarer af THE SOUND, bind I Nordsjælland',
    },
}

CHAPTERS = ['Café Culture', 'Around the Table', 'A Place to Stay', 'The Art of Slowing Down', 'Art & Heritage', 'Between Forest & Sea', 'The Simple Pleasures', 'Objects & Essentials', 'The Local Pantry', 'A Life Outdoors', 'Little Adventures', 'Stories']

# ---------------------------------------------------------------- towns
# geo: lat, lon (town centre, approximate)
TOWNS = {
    'helsingor': {
        'geo': (56.036, 12.611), 'name': {'en': 'Helsingør', 'da': 'Helsingør'},
        'en': {
            'title': 'Helsingør (Elsinore) travel guide: Kronborg, the harbour and the ferry | THE SOUND',
            'desc': 'A short guide to Helsingør in North Zealand: Kronborg Castle, the 4 km crossing to Sweden, the old harbour town and how to get there from Copenhagen.',
            'kicker': 'North Zealand · Guide',
            'lede': 'Where the Øresund is narrowest, a castle on the point and Sweden on the other side.',
            'sections': [
                ('The town at the narrows', [
                    'Helsingør sits at the narrowest part of the Øresund, about four kilometres from Helsingborg in Sweden. For centuries that short stretch of water made the town one of the most important in Northern Europe: every ship sailing in or out of the Baltic passed close under its walls.',
                    'In English it is often called Elsinore, the name Shakespeare used for the setting of Hamlet.',
                ]),
                ('Kronborg', [
                    'Kronborg stands on the point just outside the town centre. The king built the fortress to enforce the Sound Dues, the toll paid by ships passing through the strait. Today it is one of the most important Renaissance castles in Northern Europe, and in 2000 it was inscribed on the UNESCO World Heritage List.',
                    'Our first book carries the castle\'s coordinates on its opening page: 56.04° N, 12.62° E. It is where North Zealand begins for us.',
                ]),
                ('Across the water', [
                    'Ferries leave the harbour for Helsingborg around the clock. The crossing takes about twenty minutes, which makes a morning in Sweden an easy detour.',
                ]),
                ('Getting there', [
                    'The coast line (Kystbanen) runs from Copenhagen to Helsingør in about 45 minutes, with trains every 20 minutes during the day. From Helsingør station the local Hornbæk line continues along the coast to Hornbæk and Gilleleje.',
                ]),
            ],
            'facts': [('Distance to Sweden', 'About 4 km'), ('From Copenhagen', 'About 45 min by train'), ('UNESCO', 'Kronborg, since 2000'), ('Next on the coast', 'Hornbæk')],
        },
        'da': {
            'title': 'Helsingør: guide til Kronborg, havnen og færgen | THE SOUND',
            'desc': 'En kort guide til Helsingør i Nordsjælland: Kronborg, de 4 km over Øresund til Sverige, den gamle havneby, og hvordan du kommer dertil fra København.',
            'kicker': 'Nordsjælland · Guide',
            'lede': 'Hvor Øresund er smallest, et slot på pynten og Sverige på den anden side.',
            'sections': [
                ('Byen ved det smalle sund', [
                    'Helsingør ligger ved det smalleste sted i Øresund, omkring fire kilometer fra Helsingborg i Sverige. I århundreder gjorde det korte stykke vand byen til en af de vigtigste i Nordeuropa: hvert skib på vej ind i eller ud af Østersøen sejlede tæt forbi.',
                    'På engelsk kaldes byen ofte Elsinore, navnet Shakespeare brugte som ramme om Hamlet.',
                ]),
                ('Kronborg', [
                    'Kronborg ligger på pynten lige uden for bymidten. Kongen byggede fæstningen for at håndhæve Øresundstolden, som skibene betalte for at passere sundet. I dag er det et af de vigtigste renæssanceslotte i Nordeuropa, og i 2000 kom det på UNESCOs verdensarvsliste.',
                    'Vores første bog har slottets koordinater på åbningssiden: 56,04° N, 12,62° Ø. Det er her, Nordsjælland begynder for os.',
                ]),
                ('Over vandet', [
                    'Færgerne sejler fra havnen til Helsingborg døgnet rundt. Overfarten tager omkring tyve minutter, så en formiddag i Sverige er en nem omvej.',
                ]),
                ('Sådan kommer du dertil', [
                    'Kystbanen kører fra København til Helsingør på omkring 45 minutter, med tog hvert 20. minut i dagtimerne. Fra Helsingør Station fortsætter Hornbækbanen langs kysten til Hornbæk og Gilleleje.',
                ]),
            ],
            'facts': [('Afstand til Sverige', 'Omkring 4 km'), ('Fra København', 'Omkring 45 min med tog'), ('UNESCO', 'Kronborg, siden 2000'), ('Næste by på kysten', 'Hornbæk')],
        },
    },
    'hornbaek': {
        'geo': (56.092, 12.457), 'name': {'en': 'Hornbæk', 'da': 'Hornbæk'},
        'en': {
            'title': 'Hornbæk travel guide: the beach, the plantation and the old fishing village | THE SOUND',
            'desc': 'A short guide to Hornbæk in North Zealand, Denmark: the former fishing village, the beach, Hornbæk Plantage, the painters who summered here, and how to get there.',
            'kicker': 'North Zealand · Guide',
            'lede': 'A fishing village that became a summer town, with the beach on one side and the plantation on the other.',
            'sections': [
                ('The village', [
                    'Hornbæk is first mentioned in 1497, as a fishing village on the north coast of Zealand. The low houses around the harbour still keep the scale of that village, even if most of the boats now are for pleasure.',
                    'In the 1870s the painter P.S. Krøyer spent his summers here, and Hornbæk became one of Denmark\'s first artists\' colonies, before Skagen. Painters came for the light over the water, and the town has drawn summer guests ever since.',
                ]),
                ('Beach and plantation', [
                    'The beach runs long and sandy along the coast, and on clear days you can see Sweden across the water.',
                    'Behind it lies Hornbæk Plantage, a coastal forest laid out in the 1700s to hold back the drifting sand. Today it is a place for long walks between the pines and the sea.',
                ]),
                ('Getting there', [
                    'Take the coast line from Copenhagen to Helsingør and change to the local Hornbæk line, which runs along the coast to Hornbæk and on to Gilleleje. By car it is roughly an hour north of Copenhagen.',
                ]),
                ('When to go', [
                    'Summer is when the town fills up. Spring and autumn are quieter, and the beach and the plantation are at their best when you have them almost to yourself.',
                ]),
            ],
            'facts': [('First mentioned', '1497'), ('Plantation', 'Laid out in the 1700s'), ('Painters', 'P.S. Krøyer, 1870s'), ('Train', 'Hornbæk line from Helsingør')],
        },
        'da': {
            'title': 'Hornbæk: guide til stranden, plantagen og det gamle fiskerleje | THE SOUND',
            'desc': 'En kort guide til Hornbæk i Nordsjælland: det gamle fiskerleje, stranden, Hornbæk Plantage, malerne der holdt sommer her, og hvordan du kommer dertil.',
            'kicker': 'Nordsjælland · Guide',
            'lede': 'Et fiskerleje, der blev en sommerby, med stranden på den ene side og plantagen på den anden.',
            'sections': [
                ('Fiskerlejet', [
                    'Hornbæk nævnes første gang i 1497, som et fiskerleje på Sjællands nordkyst. De lave huse omkring havnen har stadig lejets målestok, selv om de fleste både i dag er lystbåde.',
                    'I 1870\'erne holdt maleren P.S. Krøyer sommer her, og Hornbæk blev en af Danmarks første kunstnerkolonier, før Skagen. Malerne kom for lyset over vandet, og byen har trukket sommergæster lige siden.',
                ]),
                ('Strand og plantage', [
                    'Stranden er lang og sandet, og på klare dage kan man se Sverige på den anden side af vandet.',
                    'Bag den ligger Hornbæk Plantage, en kystskov anlagt i 1700-tallet for at dæmpe sandflugten. I dag er den et sted for lange ture mellem fyrretræerne og havet.',
                ]),
                ('Sådan kommer du dertil', [
                    'Tag Kystbanen fra København til Helsingør og skift til Hornbækbanen, der kører langs kysten til Hornbæk og videre til Gilleleje. I bil er det omkring en times kørsel nord for København.',
                ]),
                ('Hvornår', [
                    'Om sommeren fyldes byen. Forår og efterår er stillere, og stranden og plantagen er bedst, når man næsten har dem for sig selv.',
                ]),
            ],
            'facts': [('Nævnt første gang', '1497'), ('Plantagen', 'Anlagt i 1700-tallet'), ('Malerne', 'P.S. Krøyer, 1870\'erne'), ('Tog', 'Hornbækbanen fra Helsingør')],
        },
    },
    'gilleleje': {
        'geo': (56.122, 12.311), 'name': {'en': 'Gilleleje', 'da': 'Gilleleje'},
        'en': {
            'title': 'Gilleleje travel guide: the harbour, the cliffs and the northern tip of Zealand | THE SOUND',
            'desc': 'A short guide to Gilleleje in North Zealand: the working harbour, the Gilbjerg Hoved cliff, Kierkegaard\'s path, the lighthouse at Nakkehoved and how to get there.',
            'kicker': 'North Zealand · Guide',
            'lede': 'A harbour town at the top of Zealand, between two headlands, where the Øresund meets the Kattegat.',
            'sections': [
                ('The harbour', [
                    'Gilleleje lies close to the northernmost point of Zealand, sheltered by the headlands of Gilbjerg Hoved and Nakkehoved. It has been a fishing town for centuries, and the harbour is still the heart of it.',
                ]),
                ('Gilbjerg Hoved', [
                    'Just west of the town the coast rises into Gilbjerg Hoved, a protected moraine cliff of up to 33 metres. The line between the Øresund and the Kattegat runs from here across the water to Kullen in Sweden.',
                    'Søren Kierkegaard walked here in 1835, and a memorial stone stands on the path along the cliff. It is one of the best places on the coast to watch the light go.',
                ]),
                ('Nakkehoved', [
                    'About two kilometres east of the town, the lighthouse at Nakkehoved stands on the other headland, with a path along the coast between the two.',
                ]),
                ('Getting there', [
                    'Two local lines end in Gilleleje: the Hornbæk line along the coast from Helsingør, and the Gribskov line through the forest from Hillerød. Arrive one way and leave the other.',
                ]),
            ],
            'facts': [('Cliff', 'Gilbjerg Hoved, up to 33 m'), ('Kierkegaard', 'Visited in 1835'), ('Lighthouse', 'Nakkehoved, about 2 km east'), ('Trains', 'Hornbæk line and Gribskov line')],
        },
        'da': {
            'title': 'Gilleleje: guide til havnen, skrænterne og Sjællands nordspids | THE SOUND',
            'desc': 'En kort guide til Gilleleje i Nordsjælland: fiskerihavnen, Gilbjerg Hoved, Kierkegaards sti, fyret på Nakkehoved, og hvordan du kommer dertil.',
            'kicker': 'Nordsjælland · Guide',
            'lede': 'En havneby på toppen af Sjælland, mellem to pynter, hvor Øresund møder Kattegat.',
            'sections': [
                ('Havnen', [
                    'Gilleleje ligger tæt ved Sjællands nordligste punkt, i læ af pynterne Gilbjerg Hoved og Nakkehoved. Byen har været fiskerby i århundreder, og havnen er stadig dens hjerte.',
                ]),
                ('Gilbjerg Hoved', [
                    'Lige vest for byen rejser kysten sig til Gilbjerg Hoved, en fredet moræneskrænt på op til 33 meter. Grænsen mellem Øresund og Kattegat går herfra over vandet til Kullen i Sverige.',
                    'Søren Kierkegaard gik her i 1835, og en mindesten står ved stien langs skrænten. Det er et af de bedste steder på kysten at se lyset gå.',
                ]),
                ('Nakkehoved', [
                    'Omkring to kilometer øst for byen står fyret på Nakkehoved, på den anden pynt, med en sti langs kysten imellem.',
                ]),
                ('Sådan kommer du dertil', [
                    'To lokalbaner ender i Gilleleje: Hornbækbanen langs kysten fra Helsingør og Gribskovbanen gennem skoven fra Hillerød. Kom den ene vej og tag hjem den anden.',
                ]),
            ],
            'facts': [('Skrænten', 'Gilbjerg Hoved, op til 33 m'), ('Kierkegaard', 'Besøgte stedet i 1835'), ('Fyret', 'Nakkehoved, ca. 2 km mod øst'), ('Tog', 'Hornbækbanen og Gribskovbanen')],
        },
    },
    'tisvilde': {
        'geo': (56.054, 12.069), 'name': {'en': 'Tisvildeleje', 'da': 'Tisvildeleje'},
        'en': {
            'title': 'Tisvildeleje travel guide: the beach, the dunes and Tisvilde Hegn | THE SOUND',
            'desc': 'A short guide to Tisvildeleje in North Zealand: the beach on the Kattegat, Tisvilde Hegn, Denmark\'s oldest dune plantation, and how to get there by train.',
            'kicker': 'North Zealand · Guide',
            'lede': 'A small summer town between a wide beach and a forest planted to stop the sand.',
            'sections': [
                ('The town', [
                    'Tisvildeleje sits on the Kattegat coast at the western end of North Zealand. It is small and quiet for most of the year, and busy in high summer.',
                ]),
                ('Tisvilde Hegn', [
                    'West of the town, along the coast, lies Tisvilde Hegn, Denmark\'s oldest dune plantation, about 13 square kilometres of forest. From the 1500s to the 1700s drifting sand buried fields and farms here, and around 1800 the planting began that slowly held it in place.',
                    'Today the paths run through pine and heather down to the beach.',
                ]),
                ('The beach', [
                    'The beach faces north-west over the Kattegat, which makes it one of the places on the coast to watch the sun go down over the sea.',
                ]),
                ('Getting there', [
                    'Take the S-train from Copenhagen to Hillerød and change to the local Gribskov line, which splits on its way north: one branch to Tisvildeleje, one to Gilleleje.',
                ]),
            ],
            'facts': [('Forest', 'Tisvilde Hegn, about 13 km²'), ('Planted', 'From around 1800'), ('Coast', 'Kattegat, facing north-west'), ('Train', 'Gribskov line from Hillerød')],
        },
        'da': {
            'title': 'Tisvildeleje: guide til stranden, klitterne og Tisvilde Hegn | THE SOUND',
            'desc': 'En kort guide til Tisvildeleje i Nordsjælland: stranden ved Kattegat, Tisvilde Hegn, Danmarks ældste klitplantage, og hvordan du kommer dertil med tog.',
            'kicker': 'Nordsjælland · Guide',
            'lede': 'En lille sommerby mellem en bred strand og en skov, plantet for at standse sandet.',
            'sections': [
                ('Byen', [
                    'Tisvildeleje ligger ved Kattegatkysten i den vestlige ende af Nordsjælland. Den er lille og stille det meste af året, og travl i højsommeren.',
                ]),
                ('Tisvilde Hegn', [
                    'Vest for byen, langs kysten, ligger Tisvilde Hegn, Danmarks ældste klitplantage, omkring 13 kvadratkilometer skov. Fra 1500- til 1700-tallet begravede sandflugten marker og gårde her, og omkring 1800 begyndte den beplantning, der langsomt holdt sandet på plads.',
                    'I dag går stierne gennem fyr og lyng ned til stranden.',
                ]),
                ('Stranden', [
                    'Stranden vender mod nordvest ud over Kattegat, og det gør den til et af stederne på kysten, hvor man kan se solen gå ned i havet.',
                ]),
                ('Sådan kommer du dertil', [
                    'Tag S-toget fra København til Hillerød og skift til Gribskovbanen, der deler sig på vejen nordpå: én gren til Tisvildeleje, én til Gilleleje.',
                ]),
            ],
            'facts': [('Skoven', 'Tisvilde Hegn, ca. 13 km²'), ('Plantet', 'Fra omkring 1800'), ('Kysten', 'Kattegat, mod nordvest'), ('Tog', 'Gribskovbanen fra Hillerød')],
        },
    },
}
TOWN_ORDER = ['helsingor', 'hornbaek', 'gilleleje', 'tisvilde']

# ---------------------------------------------------------------- hub
HUB = {
    'en': {
        'title': 'North Zealand travel guide: the coast north of Copenhagen | THE SOUND',
        'desc': 'North Zealand (Nordsjælland) is the coast and forest north of Copenhagen: Kronborg, beaches, harbour towns and dune forests. Short guides to Helsingør, Hornbæk, Gilleleje and Tisvildeleje.',
        'kicker': 'Guides',
        'h1': 'North Zealand',
        'lede': 'The coast and the forests north of Copenhagen. A castle at the narrows, fishing villages turned summer towns, cliffs at the top of the island and dune forests on the Kattegat.',
        'body': [
            'North Zealand (Nordsjælland in Danish) is the northern part of the island of Zealand, between Copenhagen and the sea. To the east lies the Øresund and Sweden, to the north and west the Kattegat. Along the coast run beaches and small harbour towns; inland lie lakes and some of the largest forests in Denmark.',
            'It is close enough to Copenhagen for a day, and better for a week. Trains reach every town on these pages.',
            'These short guides are open to everyone. The places we chose, the cafés, tables, rooms and people, are in the book.',
        ],
        'townsTitle': 'The towns',
    },
    'da': {
        'title': 'Nordsjælland: guide til kysten nord for København | THE SOUND',
        'desc': 'Nordsjælland er kysten og skovene nord for København: Kronborg, strande, havnebyer og klitplantager. Korte guides til Helsingør, Hornbæk, Gilleleje og Tisvildeleje.',
        'kicker': 'Guides',
        'h1': 'Nordsjælland',
        'lede': 'Kysten og skovene nord for København. Et slot ved det smalle sund, fiskerlejer, der blev sommerbyer, skrænter på toppen af øen og klitplantager ved Kattegat.',
        'body': [
            'Nordsjælland er den nordlige del af Sjælland, mellem København og havet. Mod øst ligger Øresund og Sverige, mod nord og vest Kattegat. Langs kysten ligger strande og små havnebyer; inde i landet søer og nogle af Danmarks største skove.',
            'Det er tæt nok på København til en dag, og bedre til en uge. Toget når alle byerne på disse sider.',
            'Guiderne her er åbne for alle. De steder, vi har valgt, caféerne, bordene, værelserne og menneskene, står i bogen.',
        ],
        'townsTitle': 'Byerne',
    },
}

# ---------------------------------------------------------------- journal
JOURNAL_HUB = {
    'en': {'title': 'Journal | THE SOUND', 'desc': 'Notes from the making of THE SOUND, a printed guidebook to North Zealand: how we travel the coast and how we choose a place.', 'kicker': 'Journal', 'h1': 'Journal', 'lede': 'Notes from the making of the book.'},
    'da': {'title': 'Journal | THE SOUND', 'desc': 'Noter fra arbejdet med THE SOUND, en trykt guidebog til Nordsjælland: hvordan vi rejser langs kysten, og hvordan vi vælger et sted.', 'kicker': 'Journal', 'h1': 'Journal', 'lede': 'Noter fra arbejdet med bogen.'},
}

ARTICLES = {
    'car': {
        'en': {
            'title': 'North Zealand without a car: the coast and forest by train | THE SOUND',
            'desc': 'How to travel North Zealand by train from Copenhagen: the coast line to Helsingør, the Hornbæk line along the coast to Gilleleje, and the Gribskov line through the forest to Tisvildeleje and Hillerød.',
            'kicker': 'Journal', 'h1': 'North Zealand without a car',
            'lede': 'Three railway lines and a loop around the top of Zealand.',
            'sections': [
                (None, ['You do not need a car to see North Zealand. Three lines cover almost the whole region, and together they make a loop: up the coast, across the top and back through the forest.']),
                ('Copenhagen to Helsingør', ['The coast line (Kystbanen) leaves Copenhagen and follows the Øresund north to Helsingør in about 45 minutes. Sit on the right-hand side going north for the water.']),
                ('Helsingør to Gilleleje', ['At Helsingør, change to the Hornbæk line. It runs along the coast through small stations and summer houses to Hornbæk, and on to Gilleleje. The first stretch to Hornbæk opened in 1906, the line to Gilleleje ten years later.']),
                ('Gilleleje to Hillerød, or to Tisvildeleje', ['From Gilleleje the Gribskov line turns inland through the forest towards Hillerød. On the way the line splits, with one branch running out to Tisvildeleje on the Kattegat. From Hillerød, the S-train takes you back to Copenhagen.', 'Both local lines are run by Lokaltog. Check the timetable before you go, especially outside the summer.']),
                ('How long', ['The whole loop fits in a day, but it is better slow. Stay a night or two on the coast and let the trains do the rest.']),
            ],
        },
        'da': {
            'title': 'Nordsjælland uden bil: kysten og skoven med tog | THE SOUND',
            'desc': 'Sådan rejser du rundt i Nordsjælland med tog fra København: Kystbanen til Helsingør, Hornbækbanen langs kysten til Gilleleje og Gribskovbanen gennem skoven til Tisvildeleje og Hillerød.',
            'kicker': 'Journal', 'h1': 'Nordsjælland uden bil',
            'lede': 'Tre jernbaner og en tur rundt om toppen af Sjælland.',
            'sections': [
                (None, ['Man behøver ikke en bil for at se Nordsjælland. Tre baner dækker næsten hele egnen, og tilsammen bliver de en rundtur: op langs kysten, hen over toppen og tilbage gennem skoven.']),
                ('København til Helsingør', ['Kystbanen kører fra København langs Øresund til Helsingør på omkring 45 minutter. Sid i højre side på vej nordpå, så har du vandet.']),
                ('Helsingør til Gilleleje', ['I Helsingør skifter du til Hornbækbanen. Den kører langs kysten forbi små stationer og sommerhuse til Hornbæk og videre til Gilleleje. Strækningen til Hornbæk åbnede i 1906, banen til Gilleleje ti år senere.']),
                ('Gilleleje til Hillerød, eller til Tisvildeleje', ['Fra Gilleleje drejer Gribskovbanen ind i landet gennem skoven mod Hillerød. Undervejs deler banen sig, og den ene gren kører ud til Tisvildeleje ved Kattegat. Fra Hillerød tager S-toget dig tilbage til København.', 'Begge lokalbaner køres af Lokaltog. Tjek køreplanen, før du tager af sted, især uden for sommeren.']),
                ('Hvor lang tid', ['Hele turen kan klares på en dag, men den er bedre langsomt. Bliv en nat eller to ved kysten, og lad togene klare resten.']),
            ],
        },
    },
    'choose': {
        'en': {
            'title': 'How we choose a place for THE SOUND | Journal',
            'desc': 'THE SOUND is a curated guidebook to North Zealand. Not every place is in it. This is how we choose the ones that are, and why each one gets a spread of its own.',
            'kicker': 'Journal', 'h1': 'How we choose a place',
            'lede': 'Not every place. Only the ones worth the trip.',
            'sections': [
                (None, ['A guide that lists everything helps no one choose. THE SOUND does the opposite: it leaves most places out, so that the ones inside can be trusted.']),
                ('Worth the trip', ['The first question is simple. Would we drive across the region for it, and would we go back? A place has to be good at what it does, whether it is bread, a bed or a forest path.']),
                ('Character and people', ['Then we look for character: a place that could only be where it is, made by people who care about it.']),
                ('One place, one spread', ['Every place that makes it in gets a double page of its own: photographs, a drawing from the building archive, the story and the address. That is why the book holds more than 70 places and not 700.']),
                ('Why we keep the list', ['The places are in the book and not on this website. A good place deserves to be found by someone who went looking for it.']),
            ],
        },
        'da': {
            'title': 'Sådan vælger vi et sted til THE SOUND | Journal',
            'desc': 'THE SOUND er en udvalgt guidebog til Nordsjælland. Ikke alle steder er med. Sådan vælger vi dem, der er, og derfor får hvert sted sit eget opslag.',
            'kicker': 'Journal', 'h1': 'Sådan vælger vi et sted',
            'lede': 'Ikke alle steder. Kun dem, der er turen værd.',
            'sections': [
                (None, ['En guide, der nævner alt, hjælper ingen med at vælge. THE SOUND gør det modsatte: den lader de fleste steder ude, så man kan stole på dem, der er med.']),
                ('Turen værd', ['Det første spørgsmål er enkelt. Ville vi køre tværs over egnen for det, og ville vi komme igen? Et sted skal være godt til det, det gør, hvad enten det er brød, en seng eller en skovsti.']),
                ('Karakter og mennesker', ['Så leder vi efter karakter: et sted, der kun kunne ligge, hvor det ligger, lavet af mennesker, der holder af det.']),
                ('Ét sted, ét opslag', ['Hvert sted, der kommer med, får sit eget dobbeltopslag: fotografier, en tegning fra bygningsarkivet, historien og adressen. Derfor rummer bogen over 70 steder og ikke 700.']),
                ('Hvorfor vi gemmer listen', ['Stederne står i bogen og ikke på denne hjemmeside. Et godt sted fortjener at blive fundet af en, der ledte efter det.']),
            ],
        },
    },
}

# ---------------------------------------------------------------- hosts
HOSTS = {
    'en': {
        'title': 'For hosts, holiday homes and hotels in North Zealand | THE SOUND',
        'desc': 'Give your guests the best of North Zealand. THE SOUND is a printed, curated guidebook made to sit in holiday homes, Airbnbs, B&Bs and hotels. Register your interest.',
        'kicker': 'For hosts', 'h1': 'A book for the house',
        'lede': 'The first thing guests ask is where to go. THE SOUND answers it, on the table, in print.',
        'sections': [
            (None, ['Many hosts in North Zealand keep a folder of tips or answer the same messages every week. THE SOUND is made to replace that with something guests will actually pick up: a canvas-bound guidebook to the best places in the region, from the coast to the forest.']),
            ('For whom', ['Holiday homes, Airbnb and summer house hosts, B&Bs and small hotels in North Zealand. Anywhere guests arrive and want to know where the good places are.']),
            ('What happens next', ['Vol I is in the making. Leave your details and tell us a little about your place. We will be in touch before the book is out.']),
        ],
        'formTitle': 'Register your interest',
        'f_name': 'Name', 'f_email': 'Email address', 'f_place': 'Your place and town', 'f_type': 'Type of place',
        'types': ['Holiday home or Airbnb', 'B&B', 'Hotel', 'Other'], 'f_msg': 'Anything else (optional)', 'f_send': 'Send',
    },
    'da': {
        'title': 'Til værter, sommerhuse og hoteller i Nordsjælland | THE SOUND',
        'desc': 'Giv dine gæster det bedste af Nordsjælland. THE SOUND er en trykt, udvalgt guidebog lavet til sommerhuse, Airbnb, B&B og hoteller. Skriv dig op som vært.',
        'kicker': 'Til værter', 'h1': 'En bog til huset',
        'lede': 'Det første, gæster spørger om, er hvor de skal tage hen. THE SOUND svarer, på bordet, på tryk.',
        'sections': [
            (None, ['Mange værter i Nordsjælland har en mappe med tips eller svarer på de samme beskeder hver uge. THE SOUND er lavet til at afløse det med noget, gæsterne faktisk tager op: en guidebog i lærred til de bedste steder i egnen, fra kysten til skoven.']),
            ('For hvem', ['Sommerhuse, Airbnb-værter, B&B og små hoteller i Nordsjælland. Alle steder, hvor gæster ankommer og gerne vil vide, hvor de gode steder er.']),
            ('Hvad sker der nu', ['Bind I er undervejs. Skriv dine oplysninger og fortæl lidt om dit sted. Vi kontakter dig, før bogen udkommer.']),
        ],
        'formTitle': 'Skriv dig op som vært',
        'f_name': 'Navn', 'f_email': 'E-mailadresse', 'f_place': 'Dit sted og by', 'f_type': 'Type sted',
        'types': ['Sommerhus eller Airbnb', 'B&B', 'Hotel', 'Andet'], 'f_msg': 'Andet, du vil fortælle (valgfrit)', 'f_send': 'Send',
    },
}

NOTFOUND = {
    'en': {'title': 'Page not found | THE SOUND', 'h1': 'Not here.', 'lede': 'This page does not exist. Maybe it is in the book.', 'back': 'Back to THE SOUND'},
    'da': {'title': 'Siden findes ikke | THE SOUND', 'h1': 'Ikke her.', 'lede': 'Siden findes ikke. Måske står den i bogen.', 'back': 'Tilbage til THE SOUND'},
}
