"""Localized feature destinations. Keep each public page, social preview and bookmark."""
from html import escape as e
import json
import re

from bs4 import BeautifulSoup

from feature_explorer import TABS
from focus_copy import copy_for, labels
from focus_demo import demo
from learn_pages import download_block, screen_alt

# Existing URL, its primary feature, illustration, walkthrough and two related pages.
FOCUS = {
    'everyday': ('lists', 'wave', 'repeat', 'smart-sharing', 'decide-together'),
    'decide-together': ('activities', 'orbit-small', 'options', 'trips', 'occasions'),
    'trips': ('trips', 'plan', 'trip', 'smart-sharing', 'memories'),
    'occasions': ('occasions', 'orbit-pip-small', 'occasion', 'decide-together', 'connect-care'),
    'connect-care': ('letters', 'connect', 'gesture', 'memories', 'watchlists'),
    'watchlists': ('experiences', 'orbit-small', None, 'connect-care', 'everyday'),
    'memories': ('memories', 'library', 'scrapbook', 'occasions', 'watchlists'),
    'smart-sharing': ('sort', 'wave', 'place', 'trips', 'watchlists'),
}
# Current demo captures. Show an in-page slice at native proportions, without a device frame.
SHOTS = {
    'lists': ('focus/checklist.png', 7), 'activities': ('focus/activity.webp', 5),
    'trips': ('focus/trip.webp', 19), 'occasions': ('focus/gift.webp', 20),
    'letters': ('en/home/connect.webp', 4), 'gestures': ('focus/gesture.webp', 18),
    'experiences': ('focus/shared.webp', 82), 'memories': ('en/home/library.webp', 4),
    'scrapbooks': ('en/home/scrapbook.webp', 63), 'counters': ('focus/counter.webp', 26), 'places': ('focus/place.webp', 40),
}
MOVIES = {
    'en': ('Open Connect → Shared experiences and choose Movie Watchlist.',
           'Add a title and its link. If you’re watching together, each of you can pick Interested, Maybe or Not now.',
           'After the movie, leave your own rating and a few words about it.'),
    'ar': ('افتح «تواصل» ← «تجارب مشتركة» واختر قائمة الأفلام.',
           'أضف اسم الفيلم ورابطه. إذا كنتما ستشاهدانه معًا، يمكن لكل منكما اختيار «مهتم» أو «ربما» أو «ليس الآن».',
           'بعد المشاهدة، قيّم الفيلم واكتب رأيك في بضع كلمات.'),
    'es': ('Abre Conectar → Experiencias compartidas y elige la lista de películas.',
           'Añade el título y el enlace. Si vais a verla juntos, cada uno puede elegir entre Me interesa, Quizás y Ahora no.',
           'Después de verla, puntúala y escribe tu opinión.'),
    'fr': ('Dans Connexion → Expériences partagées, ouvrez la liste de films.',
           'Ajoutez le titre et son lien. À deux, chacun peut choisir entre Ça m’intéresse, Peut-être et Pas maintenant.',
           'Après la séance, notez le film et laissez un petit commentaire.'),
    'de': ('Öffne unter Verbinden → Gemeinsame Erlebnisse die Filmliste.',
           'Füge den Titel und den Link hinzu. Wenn ihr zusammen schaut, könnt ihr jeweils Interesse, Vielleicht oder Jetzt nicht wählen.',
           'Gib dem Film nach dem Anschauen Sterne und schreib ein paar Worte dazu.'),
}
HEAD = """<link rel="stylesheet" href="/assets/orbit.css">
<link rel="stylesheet" href="/assets/learn.css">
<link rel="stylesheet" href="/assets/focus.css">
<link rel="stylesheet" href="/assets/focus-demo.css">
<script defer src="/assets/orbit.js"></script>
<script defer src="/assets/focus-demo.js"></script>"""


def metadata(header, title, intro):
    # Avoid reserializing CSP, analytics, translations or navigation.
    header = re.sub(r'<title\b[^>]*>.*?</title>', lambda _: f'<title>{e(title)}</title>', header)
    tags = {'name="description"': intro, 'property="og:title"': title, 'property="og:description"': intro}
    for attr, text in tags.items():
        result = f'<meta {attr} content="{e(text)}">'
        header, count = re.subn(r'<meta\b[^>]*' + attr + r'[^>]*>', lambda _: result, header)
        if count != 1:
            raise ValueError((attr, title))
    return header.replace('</head>', HEAD + '\n</head>')


def render_focus(root, languages):
    folder = root / 'content/features'
    directory = json.loads((folder/'directory.json').read_text(encoding='utf8'))
    for lang in languages:
        prefix = '' if lang == 'en' else lang + '/'
        base = '/' + prefix
        lib = json.loads((folder/(lang+'.json')).read_text(encoding='utf8'))
        ui, tools, words = lib['ui'], lib['tools'], labels(lang)
        steps = BeautifulSoup((root/prefix/'tutorials.html').read_text(encoding='utf8'), 'html.parser')

        def name(slug):
            primary = FOCUS[slug][0]
            if slug in ('decide-together', 'connect-care'):
                return tools[primary]['title'] if slug == 'decide-together' else ui['tabs'][2]
            return ui['links'][directory[primary]['link']]

        def icon(key):
            return f'<img alt="" src="/assets/space/{directory[key]["icon"]}.webp" width="64" height="64">'

        def article(key):
            tool, spec = tools[key], directory[key]
            app = e(ui['tabs'][TABS.index(spec['tab'])]) + ' <span aria-hidden="true">›</span> ' + e(tool['path'])
            shot = ''
            if key in SHOTS:
                asset, focus = SHOTS[key]
                shot = (f'<div class="fx-capture"><img loading="lazy" alt="{screen_alt(asset, lang)}" src="/assets/app/{asset}" '
                        f'style="object-position:50% {focus}%"></div>')
            return f"""<article id="{key}" class="fx-feature{'' if shot else ' fx-small'}">
                <div class="fx-text">
                  <div class="fx-path">{icon(key)}<span>{app}</span></div>
                  <h2>{e(tool['title'])}</h2><p>{e(tool['details'])}</p>
                  <blockquote>{e(tool['example'])}</blockquote>
                </div>{shot}</article>"""

        for slug, (primary, pose, task, first, second) in FOCUS.items():
            page = root / prefix / (slug + '.html')
            before, main = page.read_text(encoding='utf8').split('<main ', 1)
            main, after = main.split('</main>', 1)
            title, lead = copy_for(lang, slug)
            before = metadata(before, name(slug) + ' — OneSpace', lead)
            h, accent = map(e, title.split('|'))
            keys = [k for k, d in directory.items() if d['page'].startswith(slug+'/')]
            keys.sort(key=lambda k: (k != primary, k not in SHOTS))
            nav = ''.join(f'<a href="#{k}">{icon(k)}{e(tools[k]["title"])}</a>' for k in keys)
            if len(keys) < 2:
                nav = ''
            else:
                nav = f'<nav class="fx-jumps" aria-label="{e(name(slug))}">{nav}</nav>'
            hero = f"""<div class="ob-frame"><div class="ob-main lk-hero">
              <div class="lk-copy">
                <a class="lk-kicker" href="{base}features/">{e(name(slug))} <span aria-hidden="true">↗</span></a>
                <h1>{h} <span>{accent}</span></h1><p>{e(lead)}</p>
                <a class="lk-action" href="#practice">{e(words['try'])} <span aria-hidden="true">↓</span></a>
              </div>
              <div class="lk-stage" aria-hidden="true">
                <div class="fx-orbit"></div>
                <img class="lk-orbit" alt="" fetchpriority="high" src="/assets/orbit/{pose}.webp">
                <span class="lk-float">{icon(primary)}</span>
                <span class="lk-float">{icon(FOCUS[first][0])}</span>
              </div></div></div>"""
            how, more = words['how'], ''
            if slug == 'smart-sharing':
                how = BeautifulSoup('<main '+main, 'html.parser').select_one('#how h2').get_text(' ',strip=True)
            if task:
                lesson = steps.find(id='how-' + task)
                lines = [x.get_text(' ', strip=True) for x in lesson.select('li')]
                more = (f'<a class="fx-link" href="{base}tutorials/#how-{task}">'
                        f'{e(words["tutorial"])} <span aria-hidden="true">↗</span></a>')
            else:
                lines = MOVIES[lang]
            if len(lines) != 3:
                raise ValueError((slug, lang, 'steps'))
            items = ''.join(f'<li>{e(line)}</li>' for line in lines)
            related = ''.join(f'<a href="{base}{other}/">{icon(FOCUS[other][0])}'
                              f'<span>{e(name(other))}</span> ↗</a>' for other in (first, second))
            details_id = 'why' if slug == 'connect-care' else 'one-list'
            stories = ''.join(article(k) for k in keys)
            page.write_text(before + f"""<main id="main" class="focus-page learn-page" data-focus="{slug}">
              {hero}{nav}
              <section id="how" class="fx-lab">
                <div class="fx-steps"><h2>{e(how)}</h2><ol>{items}</ol>{more}</div>
                <div id="practice">{demo(slug, lang, ui, words)}</div>
              </section>
              <section id="{details_id}" class="fx-tools">{stories}</section>
              <section class="fx-related">
                <h2>{e(words['more'])}</h2><div>{related}</div>
                <a class="fx-link" href="{base}features/">{e(words['open'])} ↗</a>
              </section>
              {download_block(root, prefix)}
            </main>""" + after, encoding='utf8')
