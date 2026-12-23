"""Landing-page search and social snippets. Navigation labels stay compact."""
import re
from html import escape
from guide_examples import EXAMPLES

LANGS = ('en', 'ar', 'es', 'fr', 'de')
# Keep the names of real tasks in search results, especially for abstract tab names.
TITLES = {
    'index': ('OneSpace — Life organizer for individuals and couples',
              'OneSpace — تطبيق لتنظيم حياتك بمفردك أو مع شريك حياتك',
              'OneSpace — Organiza tu vida a solas o en pareja',
              'OneSpace — Organisez votre quotidien en solo ou à deux',
              'OneSpace — Den Alltag allein oder zu zweit organisieren'),
    'features': ('Calendar, trip planner, shared lists and memories', 'التقويم وتخطيط الرحلات والقوائم المشتركة والذكريات',
                 'Calendario, viajes, listas compartidas y recuerdos', 'Agenda, voyages, listes partagées et souvenirs',
                 'Kalender, Reiseplaner, gemeinsame Listen und Erinnerungen'),
    'on-my-own': ('Personal planner for tasks, trips and notes', 'مخطط شخصي للمهام والرحلات والملاحظات',
                  'Organizador personal de tareas, viajes y notas', 'Organiseur personnel pour vos tâches, voyages et notes',
                  'Persönlicher Planer für Aufgaben, Reisen und Notizen'),
    'guides': ('Planning guides for individuals and couples', 'أدلة لتنظيم يومك بمفردك أو مع شريك حياتك',
               'Guías para organizarte por tu cuenta o en pareja', 'Guides pour s’organiser en solo ou à deux',
               'Ratgeber für die Alltagsplanung allein und zu zweit'),
    'trips': ('Trip planner for flights, itineraries and bookings', 'مخطط الرحلات للطيران والحجوزات والبرنامج اليومي',
              'Planificador de viajes, vuelos, itinerarios y reservas', 'Planifier un voyage, ses vols et ses réservations',
              'Reiseplaner für Flüge, Reiserouten und Buchungen'),
    'occasions': ('Gift ideas and budgets for special occasions', 'أفكار الهدايا وتخطيط ميزانية المناسبات',
                  'Ideas de regalos y presupuestos para celebraciones', 'Idées de cadeaux et budget de fête',
                  'Geschenkideen und Budget für besondere Anlässe'),
    'watchlists': ('Shared movie watchlists and music playlists', 'قوائم مشتركة للأفلام والموسيقى',
                   'Listas compartidas de películas y música', 'Listes partagées de films et de musique',
                   'Gemeinsame Film- und Musiklisten'),
    'decide-together': ('Compare options and plan activities together', 'مقارنة الخيارات والتخطيط للأنشطة معًا',
                        'Comparar opciones y planear actividades en pareja', 'Comparer ses options et organiser des activités à deux',
                        'Optionen vergleichen und Aktivitäten zu zweit planen'),
    'smart-sharing': ('Save links, places and gift ideas with Smart Share', 'احفظ الروابط والأماكن وأفكار الهدايا بالمشاركة الذكية',
                      'Guarda enlaces, lugares e ideas de regalos', 'Enregistrer des liens, des lieux et des idées cadeaux',
                      'Links, Orte und Geschenkideen speichern'),
    'connect-care': ('Letters, daily check-ins and a feelings journal', 'رسائل وتواصل يومي ويوميات المشاعر',
                     'Cartas, conversaciones diarias y diario emocional', 'Lettres, échanges quotidiens et journal des émotions',
                     'Briefe, täglicher Austausch und Gefühlstagebuch'),
    'memories': ('Photo scrapbooks and shared memories', 'ألبومات الصور والذكريات المشتركة',
                 'Álbumes de fotos y recuerdos compartidos', 'Albums photo et souvenirs partagés',
                 'Fotoalben und gemeinsame Erinnerungen'),
    'everyday': ('Calendar, reminders and shared to-do lists', 'التقويم والتذكيرات وقوائم المهام المشتركة',
                 'Calendario, recordatorios y tareas compartidas', 'Agenda, rappels et listes de tâches partagées',
                 'Kalender, Erinnerungen und gemeinsame Aufgabenlisten'),
}

DESCRIPTIONS = {
    'guides': (
        'Find a system for your notes and saved links, plan a trip, or split the weekly chores. Get practical ideas for living on your own, together or apart.',
        'رتّب ملاحظاتك وروابطك، وخطّط لسفرك أو تقاسم مهام البيت. أفكار عملية ليومك بمفردك أو مع شريك حياتك، حتى لو فرّقتكما المسافات.',
        'Organiza notas y enlaces, prepara un viaje o reparte las tareas de casa. Ideas para tu día a día a solas, en pareja o a distancia.',
        'Classez vos notes et vos liens, préparez un voyage ou répartissez les tâches. Des idées pratiques en solo, à deux ou à distance.',
        'Ordne Notizen und Links, plane eine Reise oder teile die Hausarbeit auf. Praktische Tipps für deinen Alltag allein, zu zweit oder auf Distanz.'),
    'on-my-own': (
        'Organize your own calendar, save places for your next trip and keep photos with the notes behind them. Start using OneSpace without a partner.',
        'نظّم مواعيدك واحفظ الأماكن لرحلتك القادمة ودوّن حكاية كل صورة. ابدأ باستخدام OneSpace بمفردك من دون الحاجة إلى دعوة شريك.',
        'Organiza tu calendario, guarda lugares para tu próximo viaje y anota la historia de cada foto. Puedes usar OneSpace sin invitar a nadie.',
        'Gérez votre agenda, enregistrez des lieux pour votre prochain voyage et racontez vos photos. Utilisez OneSpace sans inviter de partenaire.',
        'Plane deine Termine, merke dir Orte für deine nächste Reise und halte die Geschichte zu jedem Foto fest. Du kannst OneSpace allein nutzen.'),
}


for article, (_, variants) in EXAMPLES.items():
    TITLES[article] = tuple(variants[lang].title for lang in LANGS)
    DESCRIPTIONS[article] = tuple(variants[lang].description for lang in LANGS)


def optimize(root, languages):
    for lang in languages:
        folder = root if lang == 'en' else root / lang
        i = LANGS.index(lang)
        for slug, titles in TITLES.items():
            file = folder / (slug + '.html')
            header, sep, body = file.read_text(encoding='utf-8').partition('</head>')
            title = titles[i] + ('' if slug == 'index' else ' — OneSpace')
            header, count = re.subn(r'<title\b[^>]*>.*?</title>', lambda _: f'<title>{escape(title)}</title>', header)
            if not sep or count != 1:
                raise ValueError((file, 'title'))
            fields = {'property="og:title"': title}
            if slug in DESCRIPTIONS:
                fields['name="description"'] = fields['property="og:description"'] = DESCRIPTIONS[slug][i]
            for attr, value in fields.items():
                header, count = re.subn(r'<meta\b[^>]*' + attr + r'[^>]*>',
                                        lambda _: f'<meta {attr} content="{escape(value)}">', header)
                if count != 1:
                    raise ValueError((file, attr))
            file.write_text(header + sep + body, encoding='utf-8')
