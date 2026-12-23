"""Compose Learn after localization so original article copy and deep links remain authoritative."""
from functools import lru_cache
from html import escape
import json

from bs4 import BeautifulSoup
from guide_examples import EXAMPLES
from learn_copy import LOCALES, labels
from tutorial_refresh import refresh_tutorials

# Page, directory icon, Orbit pose, floating objects.
PAGES = {
    'tutorials': ('checklist', 'plan', 'tick', 'notes'),
    'guides': ('book', 'orbit-pip-small', 'letter', 'places'),
    'scenarios': ('filmnight', 'pip-scenes', 'photo', 'airmail'),
    'faq': ('support', 'orbit-small', 'message', 'lock'),
    'whats-new': ('bell', 'wave', 'plane', 'medal'),
}
SCRIPTS = """<link rel="stylesheet" href="/assets/orbit.css">
<link rel="stylesheet" href="/assets/learn.css">
<script src="/assets/orbit.js" defer></script>
<script src="/assets/learn.js" defer></script>"""
TUTORIALS = """invite solo living appearance updates living-mode quick-add calendar gesture
repeat contacts reminder activity trip occasion options photo documents counter place scrapbook
collaborate surprise anniversary privacy data sign-in sharing reunion furniture""".split()
TOOL_ICONS = """invite profile counters display bell together plus calendar gestures tasks contacts
reminders activities trips occasions compare photo documents counters places scrapbook scrapbook
sealed event lock privacy support decision flight checklist""".split()
# Permanent tutorial anchors associated with the 13 guide slugs.
FOLLOW = {
    'long-distance-ideas': 'gesture', 'mental-load': 'repeat', 'one-place-for-everything': 'quick-add',
    'anniversary-planning': 'anniversary', 'reunion-trip-checklist': 'reunion',
    'time-zone-routines': 'calendar', 'difficult-conversations-apart': 'gesture',
    'family-moments-across-distance': 'collaborate', 'recurring-home-checklists': 'repeat',
    'choose-big-purchases-together': 'furniture', 'date-night-at-home': 'activity',
    'surprise-budgets': 'occasion', 'photo-scrapbook-story': 'scrapbook',
}
GUIDE_GROUPS = ('apart', 'together', 'solo', 'together', 'apart', 'apart', 'apart',
                'apart', 'together', 'together', 'together', 'together', 'together')
GUIDE_ICONS = 'letters checklist inbox event trips time hug photo tasks compare filmnight budget scrapbook'.split()

# Shared by tutorials and feature details. Describe the actual capture in the reader's language.
SCREEN_TEXT = {
    'quick-add': (
        'Quick add offers reminders, tasks, events, notes and letters.',
        'تتيح الإضافة السريعة إنشاء تذكيرات ومهام ومواعيد وملاحظات ورسائل.',
        'El menú rápido permite añadir recordatorios, tareas, eventos, notas y cartas.',
        'Le menu d’ajout rapide propose des rappels, des tâches, des événements, des notes et des lettres.',
        'Über die Schnellauswahl lassen sich Erinnerungen, Aufgaben, Termine, Notizen und Briefe anlegen.'),
    'checklist': (
        'Three of five items are checked off the shopping list.',
        'شُطبت ثلاثة أصناف من أصل خمسة في قائمة التسوق.',
        'Tres de los cinco artículos de la lista de la compra están marcados.',
        'Trois articles sur cinq sont cochés sur la liste de courses.',
        'Drei von fünf Einträgen auf der Einkaufsliste sind abgehakt.'),
    'activity': (
        'Two weekend classes to compare and two steps left to complete.',
        'خياران لدورة في عطلة نهاية الأسبوع وخطوتان متبقيتان.',
        'Dos cursos de fin de semana para comparar y dos pasos pendientes.',
        'Deux ateliers du week-end à comparer et deux étapes à terminer.',
        'Zwei Wochenendkurse zum Vergleichen und zwei offene Schritte.'),
    'trip': (
        'Lisbon bookings include flights, a guesthouse and dinner by the river.',
        'حجوزات رحلة لشبونة تشمل الطيران وبيت ضيافة وعشاءً على ضفة النهر.',
        'Las reservas de Lisboa incluyen vuelos, alojamiento y una cena junto al río.',
        'Les réservations à Lisbonne incluent les vols, une maison d’hôtes et un dîner au bord du fleuve.',
        'Buchungen für Lissabon mit Flügen, Pension und Abendessen am Fluss.'),
    'gift': (
        'A dinner budget with two gift ideas, flowers for $18 or a printed keepsake for $12.',
        'ميزانية عشاء مع فكرتين لهدية، زهور بسعر ١٨ دولارًا أو تذكار مطبوع بسعر ١٢ دولارًا.',
        'Presupuesto para una cena con dos ideas de regalo, flores por 18 dólares o un recuerdo impreso por 12.',
        'Budget du dîner avec deux idées de cadeau, des fleurs à 18 dollars ou un souvenir imprimé à 12 dollars.',
        'Budget fürs Abendessen mit zwei Geschenkideen, Blumen für 18 Dollar oder ein Andenken für 12 Dollar.'),
    'connect': (
        'Connect shows the letter inbox, drafts and five mood choices.',
        'يعرض تبويب «تواصل» الرسائل الواردة والمسودات وخمسة خيارات للتعبير عن المشاعر.',
        'Conectar muestra las cartas recibidas, los borradores y cinco estados de ánimo.',
        'Connexion affiche les lettres reçues, les brouillons et cinq choix d’humeur.',
        'Posteingang für Briefe, Entwürfe und fünf Stimmungen zur Auswahl.'),
    'gesture': (
        'A heart with a love note about languages and time zones.',
        'قلب مع رسالة حب عن اختلاف اللغات والمناطق الزمنية.',
        'Un corazón con una nota de amor sobre idiomas y husos horarios.',
        'Un cœur et un mot d’amour sur les langues et les fuseaux horaires.',
        'Ein Herz mit einer Liebesbotschaft über Sprachen und Zeitzonen.'),
    'shared': (
        'Shared collections for films, TV shows, music, books and games.',
        'مجموعات مشتركة للأفلام والمسلسلات والموسيقى والكتب والألعاب.',
        'Colecciones compartidas de películas, series, música, libros y juegos.',
        'Collections partagées de films, séries, musique, livres et jeux.',
        'Gemeinsame Sammlungen für Filme, Serien, Musik, Bücher und Spiele.'),
    'library': (
        'The Library groups memories, notes, places, contact cards, counters and items to sort.',
        'تضم المكتبة الذكريات والملاحظات والأماكن وبطاقات التواصل والعدّادات وعناصر للفرز.',
        'La biblioteca reúne recuerdos, notas, lugares, contactos, contadores y elementos por clasificar.',
        'La bibliothèque regroupe souvenirs, notes, lieux, fiches de contact, compteurs et éléments à trier.',
        'Die Bibliothek zeigt Erinnerungen, Notizen, Orte, Kontaktkarten, Zähler und unsortierte Einträge.'),
    'scrapbook': (
        'Scrapbook layouts for love letters, a first date and a night out.',
        'قوالب ألبوم لرسائل الحب واللقاء الأول وأمسية لشخصين.',
        'Plantillas de álbum para cartas de amor, una primera cita y una noche en pareja.',
        'Modèles d’album pour des lettres d’amour, un premier rendez-vous et une soirée à deux.',
        'Albumvorlagen für Liebesbriefe, das erste Date und einen Abend zu zweit.'),
    'counter': (
        'A shared countdown shows two days until Lisbon.',
        'عدّاد مشترك يبيّن أن يومين يفصلانكما عن رحلة لشبونة.',
        'La cuenta atrás compartida indica que faltan dos días para viajar a Lisboa.',
        'Le compte à rebours partagé affiche deux jours avant le départ pour Lisbonne.',
        'Der gemeinsame Countdown zeigt noch zwei Tage bis zur Reise nach Lissabon.'),
    'place': (
        'A lookout in Lisbon is selected from the wish list for a trip.',
        'اختيرت نقطة تَطلّ على لشبونة من قائمة الأمنيات للتخطيط لرحلة.',
        'Un mirador de Lisboa seleccionado de la lista de deseos para un viaje.',
        'Un belvédère de Lisbonne choisi dans la liste d’envies pour un voyage.',
        'Ein Aussichtspunkt in Lissabon ist von der Wunschliste für eine Reise ausgewählt.'),
}


def screen_alt(asset, lang):
    key = asset.rsplit('/', 1)[-1].split('.')[0]
    return escape(SCREEN_TEXT[key][LOCALES.index(lang)])


def art(icon, cls=''):
    return f'<img class="{cls}" alt="" src="/assets/space/{icon}.webp" loading="lazy">'


@lru_cache(maxsize=5)
def download_block(root, prefix):
    feature = BeautifulSoup((root/prefix/'features.html').read_text(encoding='utf-8'), 'html.parser')
    block = feature.select_one('#get-the-app')
    block['class'] = 'learn-download'
    block.select_one('.friend img')['src'] = '/assets/orbit/library.webp'
    block.select_one('.friend img')['alt'] = ''
    if len(block.select('a.store-badge')) != 2:
        raise ValueError('Incomplete store links')
    return str(block)


def navbar(ui, base, page):
    links = []
    for slug, (icon, *_) in PAGES.items():
        active = ' aria-current="page"' if page == slug else ''
        links.append(f'<a href="{base}{slug}/"{active}>{art(icon)}<span>{ui[slug]}</span></a>')
    return f'<nav class="learn-nav" aria-label="{ui["learn"]}">' + ''.join(links) + '</nav>'


def hero(ui, page, base):
    _, pose, a, b = PAGES[page]
    h, accent = map(escape, ui[page+'_title'].split('|'))
    if page == 'whats-new':
        control = f'<a class="lk-action" href="{base}features/#smart-share">{ui["share"]} <span aria-hidden="true">↗</span></a>'
    else:
        search = escape(ui[page+'_search'])
        control = f"""<div class="lk-find" role="search" hidden>
            <svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>
            <input id="learn-search" type="search" autocomplete="off" placeholder="{search}" aria-label="{search}">
            <button type="button" id="lk-clear" aria-label="{ui['clear']}" hidden>×</button>
            <button type="button" id="lk-submit" aria-label="{search}"><span aria-hidden="true">↓</span></button>
        </div><p id="lk-count" aria-live="polite"></p>"""
    scene = ('<div class="lk-cinema"></div>' if page == 'scenarios' else
             f'<img class="lk-orbit" alt="" src="/assets/orbit/{pose}.webp" fetchpriority="high">')
    return f"""<div class="ob-frame"><div class="ob-main lk-hero">
        <div class="lk-copy"><div class="lk-kicker">{ui[page]}</div>
        <h1>{h} <span>{accent}</span></h1><p>{escape(ui[page+'_intro'])}</p>{control}</div>
        <div class="lk-stage" aria-hidden="true">
          <svg class="lk-track" viewBox="0 0 540 390" fill="none">
            <ellipse cx="270" cy="206" rx="277" ry="121" transform="rotate(-21 270 206)"/>
            <path d="M51 122q16-1 16-17 1 16 16 17-16 1-16 17 0-16-16-17M453 290q21 0 21-23 1 23 22 23-22 2-22 24 0-22-21-24"/>
          </svg>{scene}{art(a,'lk-float')}{art(b,'lk-float')}
        </div></div></div>"""


def contents(ui, headings):
    links = ''.join(f'<a href="#{h["id"]}">{escape(h.get_text(" ", strip=True))}</a>' for h in headings)
    return f'<nav class="toc" aria-label="{ui["contents"]}">{links}</nav>'


def action(ui, title, href):
    return (f'<a class="lk-next" href="{href}">{art("checklist")}<span><small>{ui["try"]}</small>'
            f'<b>{escape(title)}</b></span><span aria-hidden="true">↗</span></a>')


def references(soup, ui, tutorials, lang):
    groups = soup.main.select('.faq-group')
    if tutorials:
        for heading in groups:
            label = heading.get_text(' ',strip=True)
            if heading.span:
                label = heading.span.get_text(' ',strip=True)
            heading.clear()
            heading.string = label
        entries = soup.main.select('details[data-faq]')
        for entry, key, icon in zip(entries, TUTORIALS, TOOL_ICONS, strict=True):
            entry['id'] = 'how-'+key
            summary = entry.summary
            summary.attrs.pop('data-i18n', None)
            summary.insert(0, BeautifulSoup(art(icon), 'html.parser').img)
            # The earlier recordings show retired navigation. Match these steps to the current app.
            if key in ('quick-add', 'gesture', 'activity', 'trip', 'counter', 'place'):
                frame = entry.select_one('.device')
                block = frame.parent
                block.attrs = {'class': 'lk-show'}
                block.ol.attrs.pop('style', None)
                img = f'<img src="/assets/app/focus/{key}.webp" alt="{screen_alt(key, lang)}" loading="lazy">'
                frame.replace_with(BeautifulSoup(img, 'html.parser').img)
    body = ''.join(str(h) + str(h.find_next_sibling()) for h in groups)
    output = ('<div class="with-toc lk-references">' + contents(ui, groups)
              + f'<div class="faq-sections">{body}</div></div>')
    if tutorials:
        strip = soup.main.select_one('.story-case-strip')
        for i, a in enumerate(strip.select('a.journey-preview')):
            a['class'] = 'lk-case'
            a.select_one('.journey-preview-number').replace_with(BeautifulSoup(art(('trips','activities')[i%2]), 'html.parser').img)
        output += f'<div class="lk-cases">{strip.h2}{strip.select_one(".story-cases")}</div>'
    return output


def filters(ui, audiences):
    names = {'all': ui['all'], **audiences}
    buttons = ''.join(f'<button data-lk-filter="{k}" aria-pressed="{str(k=="all").lower()}">{escape(v)}</button>'
                      for k, v in names.items())
    return ('<div class="lk-tools" hidden><div class="lk-filters">' + buttons + '</div>'
            f'<button class="lk-random" type="button">{art("great")}{ui["pick"]}</button></div>')


def stories(soup, ui, audiences, directory):
    parts = [filters(ui, audiences)]
    for section, mode in zip(soup.select('.journey-season'), audiences, strict=True):
        section['data-lk-section'] = mode
        for item in section.select('details.journey-episode'):
            item['data-lk-group'] = mode
            icon = directory[mode][item['id']]['icon']
            item.select_one('.journey-number').replace_with(BeautifulSoup(art(icon, 'lk-story-icon'), 'html.parser').img)
        parts.append(str(section))
    return ''.join(parts) + f'<p class="lk-fiction">{ui["fiction"]}</p>'


def guide_index(soup, ui, audiences, lang):
    cards = []
    for i, (card, icon, group) in enumerate(zip(soup.main.select('a.art-card'), GUIDE_ICONS, GUIDE_GROUPS, strict=True)):
        # Use the full article destination even when scripting is disabled.
        minute = card.select_one('.muted').get_text(' ', strip=True)
        page = card['href'].rsplit('/', 1)[-1].removesuffix('.html')
        summary = str(card.p)
        if page in EXAMPLES:
            # The directory search matches visible text, including each practical example.
            summary = f'<p>{escape(EXAMPLES[page][1][lang].description)}</p>'
        cards.append(f"""<a class="art-card" data-lk-group="{group}" href="{escape(card['href'])}">
            <div class="lk-cover lk-c{i%4}"><span>{escape(audiences[group])}</span>{art(icon)}
              <span class="lk-go" aria-hidden="true">↗</span></div>
            {card.h3}{summary}<small>{escape(minute)}</small></a>""")
    return (filters(ui, audiences) + '<div class="lk-grid">' + ''.join(cards[:3]) + '</div>'
            + f'<details class="guide-show-more"><summary>{ui["more"]}</summary><div class="lk-grid">'
            + ''.join(cards[3:]) + '</div></details>')


def article(soup, page, ui, base, titles, lang):
    section = soup.main.select_one('.article')
    headings = section.select('h2')
    for i, h in enumerate(headings, 1):
        h['id'] = f'part-{i}'
    if page in EXAMPLES:
        # Number the original headings first so published bookmarks remain stable.
        feature, variants = EXAMPLES[page]
        example = variants[lang]
        steps = ''.join(f'<li>{escape(step)}</li>' for step in example.steps)
        markup = (f'<h2 id="worked-example">{escape(example.heading)}</h2><ol>{steps}</ol>'
                  f'<p><a href="{base}{feature}/">{escape(example.link)}</a></p>')
        section.select_one('.tip').insert_before(BeautifulSoup(markup, 'html.parser'))
        headings = section.select('h2')
        schema = soup.main.select_one('script[type="application/ld+json"]')
        data = json.loads(schema.string)
        data['description'] = example.description
        schema.string = json.dumps(data, ensure_ascii=False)
    follow = FOLLOW[page[len('guide-'):]]
    headings[-1].insert_before(BeautifulSoup(action(ui, titles[follow], base+'tutorials/#how-'+follow), 'html.parser'))
    banner = f"""<div class="ob-frame"><div class="ob-main lk-article-top">
       <div><a href="{base}guides/" class="lk-back"><span aria-hidden="true">←</span> {ui['guides']}</a>
       {soup.h1}{soup.select_one('.page-hero .muted')}</div>{soup.select_one('.page-hero img')}</div></div>"""
    return (banner + navbar(ui, base, 'guides')
            + '<div class="lk-body with-toc lk-reading">' + contents(ui, headings) + str(section)
            + '</div><progress class="lk-progress" max="100" value="0" aria-hidden="true"></progress>')


def updates(soup, ui, base):
    timeline = soup.main.select_one('.timeline')
    for entry, icon in zip(timeline.select('article'), ('plane','profile','places','gestures','calendar')):
        entry['class'] = 'lk-update'
        entry.insert(0, BeautifulSoup(art(icon), 'html.parser').img)
    return (f'<div id="status" class="lk-updates"><h2>{ui["timeline"]}</h2>{timeline}'
            f'<div class="lk-actions"><a href="{base}faq/#subscriptions-price">{ui["price"]} ↗</a>'
            f'<a href="{base}support/?topic=idea">{ui["feedback"]} ↗</a></div></div>')


def render_learn(root, languages, guides):
    folder = root / 'content' / 'audiences'
    directory = json.loads((folder/'directory.json').read_text(encoding='utf8'))
    for lang in languages:
        prefix = '' if lang == 'en' else lang + '/'
        base, ui = '/' + prefix, labels(lang)
        modes = json.loads((folder/(lang+'.json')).read_text(encoding='utf8'))['ui']['scenes']
        names = dict(zip(directory, (m['name'] for m in modes), strict=True))
        js = {k: ui[k] for k in ('all', 'results', 'none', 'copy', 'copied', 'steps', 'reset', 'more', 'less')}
        for page in [*PAGES, *(g['slug'][:-5] for g in guides)]:
            path = root / prefix / (page+'.html')
            source = path.read_text(encoding='utf8')
            before, main = source.split('<main ', 1)
            main, after = main.split('</main>', 1)
            soup = BeautifulSoup('<main '+main+'</main>', 'html.parser')
            before = before.replace('</head>', SCRIPTS + '\n</head>')
            if page.startswith('guide-'):
                body = article(soup, page, ui, base, titles, lang)
                body += str(soup.main.select_one('script[type="application/ld+json"]'))
                kind = 'article'
            else:
                kind = page
                if page == 'tutorials':
                    refresh_tutorials(soup, lang)
                    titles = {key: d.summary.get_text(' ', strip=True) for key, d in
                              zip(TUTORIALS, soup.select('details[data-faq]'), strict=True)}
                    content = references(soup, ui, True, lang)
                elif page == 'faq':
                    content = references(soup, ui, False, lang) + str(soup.main.select_one('script[type="application/ld+json"]'))
                elif page == 'scenarios':
                    content = stories(soup, ui, names, directory)
                elif page == 'guides':
                    content = guide_index(soup, ui, names, lang)
                else:
                    content = updates(soup, ui, base)
                empty = (f'<p id="lk-empty" hidden>{ui["none"]} <a href="{base}support/">{ui["support"]} ↗</a></p>'
                         if page != 'whats-new' else '')
                body = (hero(ui, page, base) + navbar(ui, base, page)
                        + f'<div class="lk-body" id="lk-results">{empty}{content}</div>')
            payload = json.dumps(js, ensure_ascii=False).replace('<', r'\u003c')
            path.write_text(before + f'<main id="main" class="learn-page" data-learn="{kind}">' + body
                            + download_block(root, prefix) + f'<script type="application/json" id="lk-ui">{payload}</script>'
                            + '</main>' + after, encoding='utf8')
