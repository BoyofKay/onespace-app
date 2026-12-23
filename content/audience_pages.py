"""Render the three audience routes and their local, progressively enhanced story reader."""
import json
import re
from html import escape

from bs4 import BeautifulSoup
from feature_explorer import validate

PAGES = {
    'apart': ('long-distance', 'apart', 'story-different-time-zone-missed-call',
              ('letters', 'checkins', 'trips', 'counters')),
    'together': ('living-together', 'together', 'story-the-birthday-she-never-saw-coming',
                 ('lists', 'occasions', 'experiences', 'scrapbooks')),
    'solo': ('on-my-own', 'profile', 'story-a-move-without-forty-tabs',
             ('activities', 'places', 'notes', 'reminders')),
}
ICONS = {'checkins': 'checkin', 'lists': 'tasks', 'scrapbooks': 'scrapbook'}
TINTS = [('d5e5ff','4e8bfa'), ('ffe3bf','f49c39'), ('ffddeb','f7769c'), ('d0f5eb','25b899')]
DOODLES = (
    'M-5 175C28 100 73 103 72 140C70 162 21 122 148 83S307 130 355 26M244 27l12-18m0 24 19-8',
    'M-13 25C63 109 69 24 91 69S45 145 139 129C220 115 292 31 375 174M274 44l10-7m-9 15 14 1',
    'M-4 95Q49 138 86 75C98 39 52 52 86 94C107 45 73 43 86 75C102 119 243 167 294 83Q312 58 375 71',
)
ASSETS = """<link rel="stylesheet" href="/assets/orbit.css">
<link rel="stylesheet" href="/assets/audiences.css">
<script src="/assets/orbit.js" defer></script>
<script src="/assets/audiences.js" defer></script>"""


def svg(name):
    return f'<svg aria-hidden="true"><use href="#i-{name}"/></svg>'


def image(icon, cls=''):
    return f'<img src="/assets/space/{icon}.webp" alt="" loading="lazy" class="{cls}">'


def render_audiences(root, languages, journeys):
    folder = root / 'content' / 'audiences'
    template = (folder.parent / 'audiences.html.in').read_text(encoding='utf-8')

    def read(key):
        return json.loads((folder / (key + '.json')).read_text(encoding='utf-8'))

    directory, reference = read('directory'), read('en')
    for key in PAGES:
        expected = {'story-' + j['slug'] for j in journeys if j['mode'] == key}
        if expected != directory[key].keys() or PAGES[key][2] not in expected:
            raise ValueError('Inconsistent audience stories for ' + key)

    for lang in languages:
        prefix = '' if lang == 'en' else lang + '/'
        base = '/' + prefix
        localized = read(lang)
        validate(reference, localized, lang)
        ui, stories = localized['ui'], localized['stories']
        records = {}
        names = {key: scene['name'] for key, scene in zip(PAGES, ui['scenes'])}
        for key, group in directory.items():
            for slug, spec in group.items():
                records[slug] = dict(**stories[slug], icon=spec['icon'], group=key,
                                     link=base+spec['link'].lstrip('/'))
        if len(records) != 30 or records.keys() != stories.keys():
            raise ValueError('Incomplete story directory ' + lang)
        # Share the badge localization, store destinations and tracking IDs with Features.
        features = (root / prefix / 'features.html').read_text(encoding='utf-8')
        badges = BeautifulSoup(features, 'html.parser').select('#get-the-app .store-badge')
        if len(badges) != 2:
            raise ValueError('Missing audience store badges for ' + lang)

        def render(key, index):
            page, _, highlight, tools = PAGES[key]
            scene = ui['scenes'][index]
            path = root / prefix / (page + '.html')
            source = path.read_text(encoding='utf-8')
            before, rest = source.split('<main ', 1)
            _, after = rest.split('</main>', 1)
            before = before.replace('</head>', ASSETS + '\n</head>')
            tabs, others, filters, related, cards, catalog = [], [], [], [], [], []
            tab_icons = [svg('globe'), svg('house'), svg('solo')]
            for i, (mode, (route, icon, _, _)) in enumerate(PAGES.items()):
                href, label = base + route + '/', escape(names[mode])
                current = ' aria-current="page"' if mode == key else ''
                tabs.append(f'<a data-group="{mode}" href="{href}"{current}>{tab_icons[i]}{label}</a>')
                if mode != key:
                    others.append(f'<a href="{href}">{image(icon)}{label}{svg("arr")}</a>')
            for mode, name in {'all': ui['all'], **names}.items():
                filters.append(f'<button data-filter="{mode}">{escape(name)}</button>')
            for tool, (name, note) in zip(tools, scene['tools']):
                icon = image(ICONS.get(tool, tool))
                related.append(f'<a href="{base}features/#{tool}">{icon}<span>{escape(name)}'
                               f'{svg("ext")}<small>{escape(note)}</small></span></a>')

            def reader_link(slug, cls, inner, hidden=False):
                return (f'<a class="{cls}" data-story="{slug}" href="{base}scenarios/#{slug}"'
                        + (' hidden' if hidden else '') + '>' + inner + '</a>')

            for i, (slug, spec) in enumerate(directory[key].items()):
                story = stories[slug]
                color, accent = TINTS[(i % 3 + i // 3 + index) % len(TINTS)]
                art = (f'<span class="cover" style="--tile:#{color};--accent:#{accent}">'
                       '<svg class="doodle" viewBox="0 0 360 185" aria-hidden="true">'
                       f'<path stroke-dasharray="5 7" d="{DOODLES[i%3]}"/></svg>'
                       f'{image(spec["icon"], "stamp")}<span class="round">{svg("arr")}</span></span>'
                       f'<span class="story-title">{escape(story["title"])}</span>'
                       f'<span class="hook">{escape(story["hook"])}</span>')
                cards.append(reader_link(slug, 'book journey-preview', art, i >= 3))
            for slug, record in records.items():
                inner = (image(record['icon']) + '<span><small>' + escape(names[record['group']])
                         + '</small><b>' + escape(record['title']) + '</b></span>' + svg('next'))
                catalog.append(reader_link(slug, 'entry', inner))
            action = reader_link(highlight, 'story-link', escape(ui['read'][index]) + svg('arr'))
            if key == 'apart':
                action += f'<button class="story-link" id="overlap" hidden>{escape(ui["overlap"])}{svg("arr")}</button>'
            dynamic = ('am pm people sun asleep work free busy out durations early late tasks '
                       'shared private done visibility homes outcome results result browse hide full').split()
            payload = dict(ui={k: ui[k] for k in dynamic}, stories=records, names=names)
            slots = dict(tabs=''.join(tabs), others=''.join(others), related=''.join(related),
                         cards='\n'.join(cards), catalog='\n'.join(catalog), filters=''.join(filters),
                         action=action, badges=''.join(map(str, badges)),
                         data=json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c'))
            strings = {**ui, **scene, 'jump': scene['cta'], 'cta': ui['cta']}

            def label(match):
                value = strings[match[1]]
                return escape(value[int(match[2])] if match[2] else value)

            body = re.sub(r'<!-- (\w+) -->(.*?)<!-- end -->',
                          lambda m: m[2] if m[1] == key else '', template, flags=re.S)
            body = re.sub(r'{{(\w+)(?:\.(\d+))?}}', label, body)
            body = re.sub(r'%%(\w+)%%', lambda m: slots[m[1]], body)
            path.write_text(before + f'<main id="main" class="audience-page" data-for="{key}">\n'
                            + body + '</main>' + after, encoding='utf-8')

        for idx, mode in enumerate(PAGES):
            render(mode, idx)
