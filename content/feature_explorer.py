"""Build crawlable feature links and localized, browser-only examples."""
import json
import re
from html import escape
from bs4 import BeautifulSoup

TABS = ('today', 'plan', 'connect', 'library')
ALIASES = {'remember': 'library', 'coordinate': 'plan', 'connect-care-showcase': 'connect',
           'tasks': 'lists', 'inbox': 'sort', 'plan-trips': 'trips', 'plan-occasions': 'occasions'}


def validate(reference, value, key):
    """Do not publish a partial translation or an invalid interpolation."""
    if type(value) is not type(reference):
        raise ValueError(key)
    if isinstance(reference, dict):
        if reference.keys() != value.keys():
            raise ValueError(key)
        for name, item in reference.items():
            validate(item, value[name], f'{key}.{name}')
    elif isinstance(reference, list):
        if len(reference) != len(value):
            raise ValueError(key)
        for pos, item in enumerate(reference):
            validate(item, value[pos], f'{key}[{pos}]')
    else:
        tokens = re.compile(r'{\w+}|<br>')
        if not value.strip() or sorted(tokens.findall(reference)) != sorted(tokens.findall(value)):
            raise ValueError(key)


def render_features(root, languages):
    folder = root / 'content' / 'features'
    template = (folder.parent / 'features.html.in').read_text(encoding='utf-8')

    def read(key):
        return json.loads((folder / (key + '.json')).read_text(encoding='utf-8'))

    directory, reference = read('directory'), read('en')
    for lang in languages:
        prefix = '' if lang == 'en' else lang + '/'
        path = root / prefix / 'features.html'
        source = path.read_text(encoding='utf-8')
        translated = read(lang)
        validate(reference, translated, lang)
        ui, tools = translated['ui'], translated['tools']
        if tools.keys() != directory.keys() or 'OneSpace' not in ui['title']:
            raise ValueError('Incomplete Features page: ' + lang)
        # Reuse the site's localized header, footer, store artwork and account help.
        before, main = source.split('<main ', 1)
        opening, main = main.split('>', 1)
        main, after = main.split('</main>', 1)
        localized = BeautifulSoup(main, 'html.parser')
        badges = localized.select('.store-badge')
        if len(badges) != 2:
            raise ValueError('Missing store badges: ' + lang)
        extras = []
        for anchor in ['smart-details', 'me']:
            section = localized.select_one('#' + anchor)
            summary = escape(section.h2.get_text(' ', strip=True))
            prose = ''.join(f'<{el.name}>{escape(el.get_text(" ", strip=True))}</{el.name}>'
                            for el in section.select('h3,p'))
            extras.append(f'<details id="{anchor}"><summary>{summary}</summary>{prose}</details>')

        def aliases(key):
            return ''.join(f'<span id="{old}" aria-hidden="true"></span>'
                           for old, dest in ALIASES.items() if dest == key)

        tabs, cards, records = [], [], []
        for i, key in enumerate(TABS):
            tabs.append(f'<a role="tab" id="{key}" href="#{key}" data-tab="{key}" '
                        f'aria-controls="stage" aria-selected="{str(i == 0).lower()}">'
                        f'{aliases(key)}<img alt="" src="/assets/space/tab-{key}.webp" '
                        f'width="24" height="24">{escape(ui["tabs"][i])}</a>')
        for key, spec in directory.items():
            tool, tab, icon = tools[key], spec['tab'], spec['icon']
            link = '/' + prefix + spec['page']
            title, summary = escape(tool['title']), escape(tool['summary'])
            group = escape(ui['tabs'][TABS.index(tab)])
            cards.append(f'<a class="tool" id="{key}" href="{link}" data-tool="{key}">'
                         f'{aliases(key)}<span class="art {tab}"><img class="{icon}" alt="" '
                         f'width="56" height="56" src="/assets/space/{icon}.webp"></span>'
                         f'<span><em>{group}</em><strong>{title}</strong>'
                         f'<span class="desc">{summary}</span></span>'
                         '<svg aria-hidden="true"><use href="#i-next"/></svg></a>')
            records.append(dict(id=key, **tool, **spec))

        headline, intro = ui['headings']['today'][0]
        rays = ('<svg viewBox="0 0 50 44" aria-hidden="true">'
                '<path d="m6 22 6-17m6 23 19-16m-10 26 17-2"/></svg>')
        title = escape(ui['title']).replace('OneSpace.', f'<span dir="ltr">OneSpace.{rays}</span>')
        strings = {k: v for k, v in ui.items() if '{{'+k+'}}' not in template
                   and k not in ('title', 'orbit', 'mapAlt', 'friends')}
        data = json.dumps(dict(ui=strings, tools=records, aliases=ALIASES), ensure_ascii=False,
                          separators=(',', ':')).replace('<', r'\u003c')
        slots = dict(title=title, tabs='\n'.join(tabs), solo=escape(ui['modes'][0]),
                     duo=escape(ui['modes'][1]), headline=escape(headline).replace('&lt;br&gt;', '<br>'),
                     intro=escape(intro), cta=escape(ui['explore'][0]), tools='\n'.join(cards),
                     root='/' + prefix, utilities='<div class="utilities">'+''.join(extras)+'</div>',
                     badges=''.join(map(str, badges)), data=data)
        body = re.sub(r'{{(\w+)}}', lambda m: escape(ui[m[1]]).replace('&lt;br&gt;', '<br>'), template)
        body = re.sub(r'%%(\w+)%%', lambda m: slots[m[1]], body)
        path.write_text(before + '<main ' + opening + '>\n' + body + '</main>' + after, encoding='utf-8')
