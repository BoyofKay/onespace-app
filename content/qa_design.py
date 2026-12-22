"""Website navigation in the order of HomeDestination, with QA's unbadged assets.

Keep one feature index for the menu, homepage switcher and Features anchors.
The destination and illustration belong to the feature, not to its translated name.
"""

# Each row is English, Arabic, Spanish, French and German.
WORDS = {
    'Blue': ('Blue', 'أزرق', 'Azul', 'Bleu', 'Blau'),
    'Amber': ('Amber', 'كهرماني', 'Ámbar', 'Ambre', 'Bernstein'),
    'Ink': ('Ink', 'حبري', 'Tinta', 'Encre', 'Tinte'),
    'Paper': ('Paper', 'ورقي', 'Papel', 'Papier', 'Papier'),
    'Rose': ('Rose', 'وردي', 'Rosa', 'Rose', 'Rosa'),
    'Jade': ('Jade', 'يشمي', 'Jade', 'Jade', 'Jadegrün'),
    'today': ('Today','اليوم','Hoy','Aujourd’hui','Heute'),
    'plan': ('Plan','الخطة','Planificar','Planifier','Planen'),
    'connect': ('Connect','تواصل','Conectar','Échanger','Verbinden'),
    'library': ('Library','المكتبة','Biblioteca','Bibliothèque','Bibliothek'),
    'day': ('Your day','يومك','Tu día','Votre journée','Dein Tag'),
    'attention': ('Needs your attention','يحتاج انتباهك','Pendientes','À traiter','Offene Punkte'),
    'cities': ('Clocks & weather','التوقيت والطقس','Hora y clima','Heure et météo','Uhrzeit und Wetter'),
    'quick': ('Quick add','إضافة سريعة','Añadir rápido','Ajout rapide','Schnell hinzufügen'),
    'calendar': ('Calendar','التقويم','Calendario','Calendrier','Kalender'),
    'tasks': ('To-do lists','قوائم المهام','Listas de tareas','Listes de tâches','Aufgabenlisten'),
    'reminders': ('Reminders','التذكيرات','Recordatorios','Rappels','Erinnerungen'),
    'activities': ('Activities','الأنشطة','Actividades','Activités','Aktivitäten'),
    'trips': ('Trips','الرحلات','Viajes','Voyages','Reisen'),
    'occasions': ('Occasions','المناسبات','Celebraciones','Occasions','Anlässe'),
    'letters': ('Letters','الرسائل','Cartas','Lettres','Briefe'),
    'love': ('A little love','لمسة حب','Un poco de cariño','Un peu de tendresse','Ein bisschen Liebe'),
    'feelings': ('Feelings journal','يوميات المشاعر','Diario emocional','Journal émotionnel','Gefühlstagebuch'),
    'experiences': ('Shared experiences','التجارب المشتركة','Experiencias compartidas','Expériences à deux','Gemeinsame Erlebnisse'),
    'checkins': ('Daily check-ins','الاطمئنان اليومي','Cómo va el día','Nouvelles du jour','Täglicher Austausch'),
    'scrapbooks': ('Scrapbooks','ألبومات الذكريات','Álbumes','Albums souvenirs','Erinnerungsalben'),
    'selfies': ('Selfie calendar','تقويم الصور الشخصية','Calendario de selfies','Calendrier de selfies','Selfie-Kalender'),
    'memories': ('Memories','الذكريات','Recuerdos','Souvenirs','Erinnerungen in Bildern'),
    'notes': ('Notes','الملاحظات','Notas','Notes','Notizen'),
    'places': ('Our places','أماكننا','Nuestros lugares','Nos lieux','Unsere Orte'),
    'contacts': ('Contact cards','بطاقات جهات الاتصال','Tarjetas de contacto','Fiches de contact','Kontaktkarten'),
    'counters': ('Counters','العدّادات','Contadores','Compteurs','Zähler'),
    'inbox': ('Items to sort','عناصر للفرز','Por clasificar','À trier','Zum Sortieren'),
    'intro': ('Use your private space or share plans with a partner.', 'استخدم مساحتك الخاصة أو شارك خططك مع شريكك.', 'Usa tu espacio privado o comparte planes con tu pareja.', 'Gardez votre espace privé ou partagez vos projets à deux.', 'Nutze deinen privaten Bereich oder teilt eure Pläne zu zweit.'),
    'meta': ('Explore OneSpace in four tabs. See your day, plan activities and trips, stay connected and keep notes and memories in your library.',
             'استكشف تبويبات OneSpace الأربعة. تابع يومك وخطّط لأنشطتك ورحلاتك وتواصل واحتفظ بملاحظاتك وذكرياتك في المكتبة.',
             'Explora las cuatro pestañas de OneSpace. Organiza tu día, planifica actividades y viajes, mantén el contacto y guarda tus notas y recuerdos.',
             'Explorez les quatre onglets de OneSpace. Organisez vos journées et vos voyages, gardez le contact et retrouvez vos notes et souvenirs.',
             'Entdecke die vier Tabs von OneSpace. Organisiere deinen Tag, plane Aktivitäten und Reisen, bleib in Kontakt und sammle Notizen und Erinnerungen.'),
    'tour': ('Four tabs for everyday life', 'أربعة تبويبات لحياتك اليومية', 'Cuatro pestañas para tu día a día', 'Quatre onglets pour le quotidien', 'Vier Tabs für deinen Alltag'),
    'today-copy': ('Check what’s next, catch up on changes and add a reminder before it slips your mind.', 'راجع ما ينتظرك واطّلع على المستجدات وأضف تذكيرًا قبل أن تنسى.', 'Consulta lo que viene, revisa los cambios y añade un recordatorio antes de que se te olvide.', 'Consultez la suite de la journée, les nouveautés et ajoutez un rappel avant d’oublier.', 'Schau, was ansteht und was sich geändert hat, und leg gleich eine Erinnerung an.'),
    'plan-copy': ('Compare options for a purchase, plan a trip or break a busy week into smaller tasks.', 'قارن خيارات الشراء أو خطّط لرحلة أو قسّم مهام أسبوعك المزدحم إلى خطوات أصغر.', 'Compara opciones de compra, prepara un viaje o divide una semana ajetreada en pequeñas tareas.', 'Comparez vos options avant un achat, préparez un voyage ou décomposez la semaine en petites tâches.', 'Vergleiche Angebote, plane eine Reise oder teile eine volle Woche in kleine Aufgaben auf.'),
    'connect-copy': ('Keep a journal, make a scrapbook or write a letter for your partner to open on a special day.', 'دوّن مشاعرك أو صمّم ألبوم ذكريات أو اكتب رسالة يفتحها شريكك في يوم مميز.', 'Escribe un diario, crea un álbum o prepara una carta para que tu pareja la abra en un día especial.', 'Tenez un journal, créez un album ou écrivez une lettre à ouvrir à deux le jour venu.', 'Führe Tagebuch, gestalte ein Erinnerungsalbum oder schreibe einen Brief für einen besonderen Tag zu zweit.'),
    'library-copy': ('Find the place you saved, the note you wrote or the photo that tells the story.', 'اعثر على المكان الذي حفظته أو الملاحظة التي كتبتها أو الصورة التي تحكي قصتك.', 'Encuentra el lugar que guardaste, la nota que escribiste o la foto que cuenta la historia.', 'Retrouvez un lieu enregistré, une note ou la photo qui raconte toute une histoire.', 'Finde den gespeicherten Ort, deine Notiz oder das Foto, das die Geschichte erzählt.'),
    'appearance': ('Choose your background', 'اختر خلفيتك', 'Elige tu fondo', 'Choisissez votre fond', 'Wähle deinen Hintergrund'),
    'appearance-copy': ('Choose an illustrated or patterned background. Use light or dark mode, or let OneSpace follow your phone.',
                    'اختر خلفية مرسومة أو منقوشة، واستخدم الوضع الفاتح أو الداكن أو اتبع إعدادات هاتفك تلقائيًا.',
                    'Elige un fondo ilustrado o con motivos. Usa el modo claro u oscuro, o deja que OneSpace siga los ajustes de tu teléfono.',
                    'Choisissez un fond illustré ou à motifs. Utilisez le mode clair ou sombre ou suivez les réglages du téléphone.',
                    'Wähle einen illustrierten oder gemusterten Hintergrund. Nutze den hellen oder dunklen Modus oder folge deiner Telefoneinstellung.'),
    'light': ('Light','فاتح','Claro','Clair','Hell'),
    'dark': ('Dark','داكن','Oscuro','Sombre','Dunkel'),
    'illustrated': ('Illustrated','مرسومة','Ilustrado','Illustré','Illustriert'),
    'patterned': ('Patterned','منقوشة','Con motivos','À motifs','Gemustert'),
    'display': ('display modes','وضعا عرض','modos de pantalla','modes d’affichage','Anzeigemodi'),
    'profile': ('Open your account from the top bar for appearance, language, privacy and subscription settings.',
                'افتح حسابك من الشريط العلوي لضبط المظهر واللغة والخصوصية والاشتراك.',
                'Abre tu cuenta en la barra superior para configurar la apariencia, el idioma, la privacidad y la suscripción.',
                'Depuis la barre du haut, ouvrez votre compte pour gérer l’apparence, la langue, la confidentialité et l’abonnement.',
                'Öffne oben dein Konto, um Darstellung, Sprache, Datenschutz und Abo zu verwalten.'),
    'weather': ('When you live apart, see both local times and turn on the weather if you like.',
                'عند العيش في مدينتين مختلفتين، يمكنك رؤية التوقيت في كل منهما وتفعيل الطقس إن رغبت.',
                'Si vivís lejos, consulta la hora en ambas ciudades y activa el clima si quieres.',
                'À distance, consultez l’heure dans chaque ville et activez la météo si vous le souhaitez.',
                'Auf Distanz siehst du beide Ortszeiten und kannst bei Bedarf das Wetter einschalten.'),
    'overview': ('Your next plans and reminders in one view.', 'خططك وتذكيراتك القادمة في مكان واحد.', 'Tus próximos planes y recordatorios en una vista.', 'Vos prochains projets et rappels en un coup d’œil.', 'Deine nächsten Pläne und Erinnerungen auf einen Blick.'),
    'start': ('Use the plus button to add a task, note or reminder.', 'استخدم زر الإضافة لإنشاء مهمة أو ملاحظة أو تذكير.', 'Usa el botón más para añadir una tarea, nota o recordatorio.', 'Utilisez le bouton plus pour ajouter une tâche, une note ou un rappel.', 'Füge über das Plus eine Aufgabe, Notiz oder Erinnerung hinzu.'),
    'organise': ('Plan your week, your way.', 'خطّط لأسبوعك بطريقتك.', 'Organiza la semana a tu manera.', 'Organisez la semaine à votre façon.', 'Plane deine Woche, wie du willst.'),
    'saved': ('Keep what matters close.', 'احتفظ بما يهمّك.', 'Ten a mano lo que importa.', 'Gardez l’essentiel à portée de main.', 'Behalte Wichtiges griffbereit.'),
    'explore': ('Explore the four tabs', 'استكشف التبويبات الأربعة', 'Explora las cuatro pestañas', 'Explorez les quatre onglets', 'Entdecke die vier Tabs'),
}

# The public deep dives keep their canonical URLs. In-page IDs also remain
# addressable, including the pre-rename #coordinate and #remember links.
TABS = {
    'today': [
        ('day','event','features.html#day'), ('attention','bell','features.html#attention'),
        ('cities','apart','features.html#cities'), ('quick','plus','features.html#quick-add')],
    'plan': [
        ('calendar','event','features.html#calendar'), ('tasks','tasks','everyday.html'),
        ('reminders','reminders','features.html#reminders'), ('activities','activities','decide-together.html'),
        ('trips','trips','trips.html'), ('occasions','occasions','occasions.html')],
    'connect': [
        ('letters','letters','connect-care.html#letters'), ('love','love','connect-care.html#gestures'),
        ('feelings','feelings','connect-care.html#journal'), ('experiences','experiences','watchlists.html'),
        ('checkins','checkin','connect-care.html#checkins'), ('scrapbooks','scrapbook','features.html#scrapbooks'),
        ('selfies','selfie','features.html#selfies')],
    'library': [
        ('memories','memories','memories.html'), ('notes','notes','features.html#notes'),
        ('places','places','features.html#places'), ('contacts','contacts','features.html#contacts'),
        ('counters','counters','features.html#counters'), ('inbox','inbox','smart-sharing.html')],
}


def register(glossary):
    for row in WORDS.values():
        for idx, lang in enumerate(('es', 'fr', 'de'), 2):
            glossary[lang][row[0]] = row[idx]


def art(name, size=40, eager=False):
    load = '' if eager else ' loading="lazy"'
    return (f'<img class="qa-art" aria-hidden="true" alt="" src="assets/space/{name}.webp"'
            f' width="{size}" height="{size}"{load} decoding="async">')


def nav_groups(T):
    return ''.join(
        f'<section class="mega-section" data-tab="{key}"><h3 class="mega-section-label">'
        f'<a href="features.html#{key}">{art("tab-"+key,26)}{T(*WORDS[key][:2])}</a></h3>'
        '<div class="mega-links">' +
        ''.join(f'<a class="mega-link" href="{href}">{art(pic,36)}<b>{T(*WORDS[label][:2])}</b></a>'
                for label, pic, href in items)
        + '</div></section>' for key, items in TABS.items())


# Description copy is shared across the exploration view and feature chapters.
WORDS.update({
    'attention-info': ('Review decisions and tasks waiting for your response.', 'راجع القرارات والمهام التي تنتظر ردّك.', 'Revisa las decisiones y tareas que esperan tu respuesta.', 'Retrouvez les décisions et les tâches qui attendent votre réponse.', 'Sieh nach, welche Entscheidungen und Aufgaben auf dich warten.'),
    'calendar-info': ('Keep events, days off and holidays on the same calendar.', 'اجمع المواعيد وأيام الراحة والعطلات في تقويم واحد.', 'Reúne citas, días libres y festivos en un calendario.', 'Réunissez rendez-vous, jours de repos et jours fériés.', 'Sieh Termine, freie Tage und Feiertage in einem Kalender.'),
    'tasks-info': ('Divide a project into checklists and mark each step as you go.', 'قسّم مشروعك إلى قوائم مهام وحدّد كل خطوة عند إنجازها.', 'Divide un proyecto en listas y marca cada paso al terminar.', 'Décomposez un projet en listes et cochez les étapes terminées.', 'Teile ein Projekt in Listen auf und hake jeden Schritt ab.'),
    'reminders-info': ('Set a due date or repeat a reminder for a routine.', 'حدّد موعدًا أو كرّر التذكير لمهمة معتادة.', 'Elige una fecha o repite un recordatorio para una rutina.', 'Fixez une échéance ou répétez un rappel pour une habitude.', 'Lege einen Termin fest oder wiederhole eine Erinnerung regelmäßig.'),
    'activities-info': ('Compare prices, details and preferences before choosing.', 'قارن الأسعار والتفاصيل والتفضيلات قبل الاختيار.', 'Compara precios, detalles y preferencias antes de elegir.', 'Comparez prix, détails et préférences avant de choisir.', 'Vergleiche Preise, Details und Vorlieben vor der Entscheidung.'),
    'trips-info': ('Keep bookings, travel documents and packing lists together.', 'اجمع الحجوزات ووثائق السفر وقوائم الأمتعة.', 'Reúne reservas, documentos y listas de equipaje.', 'Regroupez réservations, documents et listes de bagages.', 'Bewahre Buchungen, Reisedokumente und Packlisten zusammen auf.'),
    'occasions-info': ('Track gift ideas and see how much of your budget is left.', 'سجّل أفكار الهدايا وتابع المتبقي من ميزانيتك.', 'Apunta ideas de regalo y consulta el presupuesto restante.', 'Notez vos idées de cadeaux et suivez le budget restant.', 'Sammle Geschenkideen und behalte das übrige Budget im Blick.'),
    'memories-info': ('Keep a photo with the story behind it.', 'احفظ الصورة ومعها قصّتها.', 'Guarda una foto con su historia.', 'Associez une photo à son histoire.', 'Bewahre ein Foto zusammen mit seiner Geschichte auf.'),
    'notes-info': ('Save a thought, a reference or the start of a plan.', 'احفظ فكرة أو مرجعًا أو بداية خطة.', 'Guarda una idea, una referencia o un primer plan.', 'Gardez une idée, une référence ou un premier projet.', 'Halte Ideen, Informationen oder erste Pläne fest.'),
    'places-info': ('Pin places you loved and places you still want to go.', 'ثبّت على الخريطة أماكن أحببتها وأخرى تود زيارتها.', 'Marca lugares que te gustaron y otros por descubrir.', 'Épinglez les lieux aimés et ceux à découvrir.', 'Markiere Lieblingsorte und Orte, die du besuchen möchtest.'),
    'contacts-info': ('Find the details of a person or a service you use.', 'اعثر على بيانات شخص أو مقدّم خدمة تتعامل معه.', 'Consulta los datos de una persona o un servicio.', 'Retrouvez les coordonnées d’une personne ou d’un service.', 'Finde die Kontaktdaten von Personen oder Dienstleistern.'),
    'counters-info': ('Count down to a date or see how long it’s been.', 'تابع الوقت المتبقي حتى تاريخ مهم أو ما مضى عليه.', 'Consulta cuánto falta para una fecha o cuánto ha pasado.', 'Comptez les jours avant ou depuis une date.', 'Zähle die Tage bis zu einem Datum oder seitdem.'),
    'inbox-info': ('Save something from another app and choose where it belongs later.', 'احفظ محتوى من تطبيق آخر ثم اختر مكانه لاحقًا.', 'Guarda algo de otra app y clasifícalo más tarde.', 'Gardez un élément d’une autre application et classez-le plus tard.', 'Speichere Inhalte aus anderen Apps und sortiere sie später.'),
    'stories': ('Photos, stories and things to try', 'صور وحكايات وتجارب جديدة', 'Fotos, historias y nuevas experiencias', 'Photos, histoires et nouvelles expériences', 'Fotos, Geschichten und neue Erlebnisse'),
    'experiences-info': ('Keep a list of books, films and music to explore.', 'اجمع الكتب والأفلام والموسيقى التي تود اكتشافها.', 'Reúne libros, películas y música por descubrir.', 'Listez les livres, films et morceaux à découvrir.', 'Sammle Bücher, Filme und Musik zum Entdecken.'),
    'scrapbooks-info': ('Choose a layout, add photos and captions, then export a PDF.', 'اختر تصميمًا وأضف الصور والنصوص ثم صدّر الألبوم بصيغة PDF.', 'Elige un diseño, añade fotos y textos y crea un PDF.', 'Choisissez une mise en page, ajoutez photos et légendes, puis exportez en PDF.', 'Wähle ein Layout, füge Fotos und Texte hinzu und exportiere ein PDF.'),
    'selfies-info': ('Revisit a day through the photos you took.', 'استرجع تفاصيل يومك من خلال الصور التي التقطتها.', 'Revive un día a través de tus fotos.', 'Revivez une journée à travers vos photos.', 'Erlebe einen Tag mit deinen Fotos noch einmal.'),
})


def text(T, key, *args):
    return T(*WORDS[key][:2], *args)


def jump_links(T):
    return '<div class="qa-jump">' + ''.join(
        f'<a class="chip" href="#{key}">{art("tab-"+key,23,True)}{text(T,key)}</a>'
        for key in TABS) + '</div>'


def tour(T):
    controls, panels = [], []
    for i, (key, features) in enumerate(TABS.items()):
        controls.append(f'<button id="choose-{key}" type="button" role="tab" aria-selected="{str(i==0).lower()}"'
                        f' data-view="{key}" aria-controls="panel-{key}">{art("tab-"+key,28)}{text(T,key)}</button>')
        entries = ''.join(
            f'<a href="{href}">{art(pic,66)}{text(T,title)}</a>' for title, pic, href in features)
        panels.append(f'<div role="tabpanel" id="panel-{key}" aria-labelledby="choose-{key}" data-paper="{key}" '
                      f'data-view-of="tabs" data-view-name="{key}"{"" if not i else " hidden"}>'
                      f'<div class="qa-caption">{text(T,key,"h3")}{text(T,key+"-copy","p")}'
                      f'<a href="features.html#{key}">{text(T,"explore")} <span aria-hidden="true">↗</span></a></div>'
                      f'<div class="qa-tools">{entries}</div></div>')
    return (f'<section id="tour"><div class="wrap"><div class="sec-head center">{text(T,"tour","h2")}</div>'
            f'<div class="qa-switch" role="tablist" data-views="tabs">{"".join(controls)}</div>'
            f'<div class="qa-samples">{"".join(panels)}</div></div></section>')


def appearance(T):
    controls = ''.join(f'<button type="button" data-theme-pick="{key}" aria-pressed="{str(key=="light").lower()}">{text(T,key)}</button>'
                       for key in ('light','dark'))
    backgrounds = ''.join(f'<button type="button" data-paper-pick="{key}" aria-pressed="{str(key=="illustrated").lower()}">{text(T,key)}</button>'
                          for key in ('illustrated','patterned'))
    tiles = ''.join(f'<figure><div class="qa-sheet" data-paper="{tab}"></div><figcaption>{art("tab-"+tab,21)}{text(T,tab)}</figcaption></figure>'
                    for tab in TABS)
    return (f'<section data-theme-scope class="qa-appearance"><div class="wrap"><div class="playground" data-pg="light" data-style="illustrated">'
            f'<div class="sec-head center">{text(T,"appearance","h2")}{text(T,"appearance-copy","p","lead")}'
            f'<div class="qa-controls"><div class="qa-switch">{backgrounds}</div><div class="qa-switch">{controls}</div></div></div><div class="qa-gallery">{tiles}</div>'
            f'<p class="center"><a href="features.html#me">{T("Set it up your way.", "اضبطه على طريقتك.")} ↗</a></p>'
            '</div></div></section>')


def items(T, tab, names=None):
    notes={'day':'overview','attention':'attention-info','cities':'weather','quick':'start'}
    rows = []
    for key, pic, href in TABS[tab]:
        if names and key not in names:
            continue
        title = text(T, key, 'b')
        if not href.startswith('features.'):
            title = f'<a href="{href}">{title}</a>'
        target = 'quick-add' if key=='quick' else key
        if tab=='plan' and target in ('trips','occasions'):
            target = 'plan-' + key
        rows.append(f'<li id="{target}">{art(pic,52)}<div>{title}{text(T,notes.get(key,key+"-info"),"p")}</div></li>')
    return '<ul class="qa-features">' + ''.join(rows) + '</ul>'


def chapter(T, tab, headline, media, rev=False):
    legacy={'library':'remember','plan':'coordinate'}
    alias = f'<span id="{legacy[tab]}" class="qa-alias"></span>' if tab in legacy else ''
    return (f'<section class="qa-chapter" id="{tab}" data-paper="{tab}">{alias}'
            f'<div class="wrap split{" rev" if rev else ""}"><div class="stage">{media}</div>'
            f'<div>{text(T,tab,"span","eyebrow")}<h2>{headline}</h2>{text(T,tab+"-copy","p","lead")}'
            f'{items(T,tab)}</div></div></section>')


def paper_for(page):
    if page in ('decide-together.html','trips.html','everyday.html','occasions.html') or any(
            term in page for term in ('-anniversary','-purchase','-trip-','-checklist','-surprise','-mental-load')):
        return 'plan'
    if page in ('connect-care.html','watchlists.html','long-distance.html','living-together.html') or any(
            term in page for term in ('-conversation','-distance','-routines','-scrapbook','-moments','-date-night')):
        return 'connect'
    if page in ('memories.html','smart-sharing.html','guides.html','tutorials.html','faq.html','scenarios.html','share-kit.html') or page.startswith('guide-'):
        return 'library'
    return 'today'
