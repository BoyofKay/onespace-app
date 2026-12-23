"""Check the generated Features pages, including their no-JavaScript fallbacks."""
import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'content' / 'features'
GROUPS = {
    'today': 'day attention cities quick-add',
    'plan': 'calendar lists reminders activities trips occasions',
    'connect': 'letters gestures checkins journal experiences scrapbooks selfies',
    'library': 'memories notes places contacts counters sort',
}
ALIASES = {
    'remember': 'library', 'coordinate': 'plan', 'connect-care-showcase': 'connect',
    'tasks': 'lists', 'inbox': 'sort', 'plan-trips': 'trips', 'plan-occasions': 'occasions',
}
SEARCH = {
    'en': ('gifts', 'flights', 'photos'),
    'ar': ('هدايا', 'رحلات', 'صور'),
    'es': ('regalos', 'vuelos', 'fotos'),
    'fr': ('cadeaux', 'vols', 'photos'),
    'de': ('Geschenke', 'Flüge', 'Fotos'),
}


@lru_cache(None)
def document(path):
    return BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')


def asset_url(name):
    contents = (ROOT / 'assets' / name).read_bytes()
    assert contents.strip(), (name, 'empty asset')
    digest = hashlib.sha256(contents).hexdigest()[:10]
    return f'/assets/{name}?v={digest}'


def check_page(lang, words):
    prefix = '/' if lang == 'en' else f'/{lang}/'
    folder = ROOT / prefix.lstrip('/')
    route = prefix + 'features/'
    page = document(folder / 'features/index.html')
    main = page.main
    assert page.html['lang'] == lang and page.html['dir'] == ('rtl' if lang == 'ar' else 'ltr'), lang
    assert page.select_one('link[rel=canonical]')['href'] == 'https://onespace.live' + route, lang
    legacy = (folder / 'features.html').read_text(encoding='utf-8')
    assert f'location.replace({route!r}+location.search+location.hash)' in legacy, lang
    assert len(main.select('h1')) == 1 and 'OneSpace' in main.h1.get_text(), lang
    assert not re.search(r'%%\w+%%|{{\w+}}', str(main)), (lang, 'unfilled template')
    for name in ('features', 'orbit'):
        assert page.find('link', rel='stylesheet', href=asset_url(name + '.css')), (lang, name)
        assert page.find('script', src=asset_url(name + '.js'), defer=True), (lang, name)

    data = json.loads(main.select_one('script#explorer-data[type="application/json"]').string)
    source = json.loads((CONTENT / f'{lang}.json').read_text(encoding='utf-8'))
    ui = source['ui']
    assert all(ui[key] == val for key, val in data['ui'].items()), (lang, 'interactive copy')
    assert data['aliases'] == ALIASES, lang
    ids = [el['id'] for el in page.select('[id]')]
    for alias, dest in ALIASES.items():
        assert main.select_one(f'#{dest} #{alias}'), (lang, alias, dest)
    tabs = main.select('[role=tablist] a[role=tab]')
    assert [t['href'] for t in tabs] == ['#' + name for name in GROUPS], lang
    assert [t.get_text(strip=True) for t in tabs] == ui['tabs'], lang
    for name, tab in zip(GROUPS, tabs):
        assert tab['id'] == tab['data-tab'] == name and tab['aria-controls'] == 'stage', (lang, name)
        assert tab.img['src'] == f'/assets/space/tab-{name}.webp', (lang, name)
    assert [t['id'] for t in tabs if t['aria-selected'] == 'true'] == ['today'], lang
    assert [b['data-mode'] for b in main.select('#stage [data-mode]')] == ['0', '1'], lang
    assert main.select_one('#go[href="#directory"]') and main.select_one('#filters[role=group]'), lang
    cards = main.select('#results a[data-tool]')
    tools = data['tools']
    expected = [(key, tab) for tab, keys in GROUPS.items() for key in keys.split()]
    assert [(r['id'], r['tab']) for r in tools] == expected, (lang, 'filter groups')
    assert [a['data-tool'] for a in cards] == [key for key, _ in expected], lang
    for target in [*GROUPS, *ALIASES, *source['tools'], 'smart-details', 'me', 'get-the-app']:
        assert ids.count(target) == 1, (lang, target, 'missing or ambiguous bookmark')
    for row, card in zip(tools, cards):
        key = row['id']
        assert all(row[k] == value for k, value in source['tools'][key].items()), (lang, key)
        assert card.em.get_text(strip=True) == ui['tabs'][list(GROUPS).index(row['tab'])], (lang, key)
        assert card['id'] == key and card.strong.get_text(strip=True) == row['title'], (lang, key)
        assert card.select_one('.desc').get_text(strip=True) == row['summary'], (lang, key)
        assert card.img['src'] == f"/assets/space/{row['icon']}.webp", (lang, key)
        assert card['href'] == prefix + row['page'] and data['ui']['links'][row['link']], (lang, key)

    query = main.select_one('#lookup input[type=search]')
    assert query['aria-label'] == ui['search'] and query['placeholder'] == ui['placeholder'], lang
    assert query.get('autocomplete') == 'off' and not query.get('name'), (lang, 'search privacy')
    assert not main.select('form[action], input[formaction], button[formaction]'), lang
    for key, word in zip(('occasions', 'trips', 'memories'), words):
        assert word.casefold() in query['placeholder'].casefold(), (lang, word)
        tool = source['tools'][key]
        searchable = ' '.join(tool[k] for k in ('title', 'summary', 'keywords')).casefold()
        assert word.casefold() in searchable, (lang, key, word)

    badges = main.select('#get-the-app a.store-badge')
    assert {a['href']: a.img['src'] for a in badges} == {
        'https://apps.apple.com/app/id6848156579': f'/assets/badges/app-store-{lang}.svg',
        'https://play.google.com/store/apps/details?id=live.onespace.app': f'/assets/badges/google-play-{lang}.png',
    }, (lang, 'localized stores')
    assert len(badges) == 2 and all(a.img.get('alt') for a in badges), lang
    for image in main.select('img'):
        path = urlsplit(image['src']).path
        assert (ROOT / path.lstrip('/')).is_file(), (lang, path)
    for link in main.select('a[href]'):
        if link in badges:
            continue
        dest = urlsplit(link['href'])
        assert not dest.netloc and not dest.scheme, (lang, link['href'])
        assert not dest.path or dest.path.startswith(prefix), (lang, dest.path)
        target = page if not dest.path else document(ROOT / dest.path.lstrip('/') / 'index.html')
        if dest.fragment:
            assert target.find(id=dest.fragment), (lang, link['href'])


def check_all():
    for locale, terms in SEARCH.items():
        check_page(locale, terms)
    # The example and search text must stay transient in the explorer.
    js = (ROOT / 'assets/features.js').read_text(encoding='utf-8')
    assert 'explorer-data' in js, 'Explorer does not load the localized payload'
    storage = r'\b(localStorage|sessionStorage|indexedDB|document\.cookie)\b'
    network = r'\b(fetch|sendBeacon|XMLHttpRequest|WebSocket|EventSource)\s*\('
    assert not re.search(storage + '|' + network, js), 'Explorer added network or persistent storage access'
    # Form values with names can leak into the URL on native GET submission.
    assert not re.search(r'<(?:form|input|button)\b[^>]*\s(?:form)?action\s*=', js, re.I)
    for control in re.findall(r'<(?:input|textarea)\b[^>]*>', js, re.I):
        assert not re.search(r'\sname\s*=', control, re.I), ('Unexpected serialized field', control)
    print('PASS: Features in five languages, 23 tools, bookmarks, localized search, links and store badges.')


if __name__ == '__main__':
    check_all()
