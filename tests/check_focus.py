"""Follow the public Features paths, including links when JavaScript is off."""
from functools import lru_cache
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from check_features import asset_url


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'content'))
from focus_copy import copy_for

SITE = 'https://onespace.live'
LANGS = ('en', 'ar', 'es', 'fr', 'de')
# Existing inbound links from articles, stories, and earlier campaigns.
BOOKMARKS = {
    'everyday': (), 'decide-together': (), 'trips': ('one-list',),
    'occasions': (), 'watchlists': ('one-list',), 'memories': (),
    'smart-sharing': ('one-list',),
    'connect-care': ('letters', 'gestures', 'checkins', 'journal', 'why'),
}
STORES = {'https://apps.apple.com/app/id6848156579',
          'https://play.google.com/store/apps/details?id=live.onespace.app'}


def prefix(lang):
    return '/' if lang == 'en' else f'/{lang}/'


def html(path):
    return BeautifulSoup((ROOT / path.lstrip('/')).read_text(encoding='utf8'), 'html.parser')


@lru_cache(None)
def ids(path):
    return {node['id'] for node in html(path + 'index.html').find_all(id=True)}


def internal(link, source, lang):
    """Resolve links as a browser would, including relative legacy-page navigation."""
    assert link and link != '#', (source, 'empty link')
    url = urlsplit(urljoin(SITE + source.removesuffix('index.html'), link))
    assert url.scheme == 'https' and url.netloc == 'onespace.live', (source, link)
    path = url.path.removesuffix('.html') + '/' if url.path.endswith('.html') else url.path
    assert path.startswith(prefix(lang)) and path.endswith('/'), (source, link)
    if lang == 'en':
        assert not path.startswith(tuple(map(prefix, LANGS[1:]))), (source, link)
    assert (ROOT / path.lstrip('/') / 'index.html').is_file(), (source, link)
    if url.fragment:
        assert url.fragment in ids(path), (source, link, 'missing anchor')
    return path + ('#' + url.fragment if url.fragment else '')


def menu_links(page, source, lang):
    rows = page.select('#mega-features a.mega-link')
    assert len(rows) == 23, (source, 'feature menu size')
    return [internal(a['href'], source, lang) for a in rows]


def check_demo(main, source, slug, lang):
    demo = main.select_one(f'.fd-demo[data-example="{slug}"][lang="{lang}"]')
    assert demo and demo.h2.get_text(strip=True) and demo.select_one('[role=status]'), source
    assert demo.select_one('.fd-reset') and not demo.select('form, [formaction]'), source
    if slug == 'smart-sharing':
        assert len(demo.select('ol li')) == 3 and len(demo.select('.fd-action')) == 2, source
    elif slug in ('trips', 'occasions', 'everyday'):
        assert len(demo.select('label input[type=checkbox]')) == 3 and demo.progress, source
    else:
        count = {'decide-together': 2, 'watchlists': 5, 'memories': 3, 'connect-care': 5}[slug]
        assert len(demo.select('button[aria-pressed]')) == count, source


def check_all():
    directory = json.loads((ROOT / 'content/features/directory.json').read_text(encoding='utf8'))
    assert len(directory) == 23
    assert {r['page'].split('/')[0] for r in directory.values()} == {
        *BOOKMARKS, 'long-distance', 'tutorials'}
    styles = [asset_url(s + '.css') for s in ('orbit', 'focus', 'focus-demo')]
    script = asset_url('focus-demo.js')
    js = (ROOT / 'assets/focus-demo.js').read_text(encoding='utf8')
    assert not re.search(r'\b(localStorage|sessionStorage|indexedDB|document\.cookie|fetch|sendBeacon|'
                         r'XMLHttpRequest|WebSocket|EventSource)\b', js), 'Examples must remain local'
    for lang in LANGS:
        base = prefix(lang)
        texts = json.loads((ROOT / 'content/features' / (lang + '.json')).read_text(encoding='utf8'))['tools']
        menu = menu_links(html(base + 'index.html'), base, lang)
        assert len(set(menu)) == 23
        assert {base + s + '/' for s in BOOKMARKS} <= {l.split('#')[0] for l in menu}, lang
        explorer = html(base + 'features/index.html')
        assert menu_links(explorer, base + 'features/', lang) == menu
        cards = explorer.select('#results a[data-tool]')
        assert len(cards) == 23 and {a['data-tool'] for a in cards} == directory.keys()
        for a in cards:
            key = a['data-tool']
            href = internal(a['href'], base + 'features/', lang)
            assert href == base + directory[key]['page'], (lang, key, href)
        for slug, bookmarks in BOOKMARKS.items():
            route = base + slug + '/'
            tools = [k for k, r in directory.items() if r['page'].startswith(slug + '/')]
            for source in (route + 'index.html', base + slug + '.html'):
                page = html(source)
                assert page.html['lang'] == lang and page.html['dir'] == ('rtl' if lang == 'ar' else 'ltr'), source
                assert page.select_one('link[rel=canonical]')['href'] == SITE + route, source
                if not source.endswith('/index.html'):
                    bridge = f'location.replace({route!r}+location.search+location.hash)'
                    assert any(bridge in s.get_text() for s in page.head.find_all('script')), source
                assert page.select_one('body.orbit-home.orbit-focus'), source
                assert menu_links(page, source, lang) == menu, source
                main = page.select_one(f'main.focus-page[data-focus="{slug}"]')
                assert main and len(page.select('h1')) == 1, source
                heading, intro = copy_for(lang, slug)
                assert ''.join(main.h1.text.split()) == ''.join(heading.replace('|', '').split()), source
                assert page.select_one('meta[name=description]')['content'] == intro, source
                assert page.select_one('meta[property="og:description"]')['content'] == intro, source
                assert page.select_one('meta[property="og:title"]')['content'] == page.title.text, source
                assert not re.search(r'%%\w+%%|{{\w+}}', str(main)), (source, 'unfilled template')
                anchors = [node['id'] for node in main.find_all(id=True)]
                for key in ('how', 'get-the-app', *bookmarks, *tools):
                    assert anchors.count(key) == 1, (source, key, 'missing or ambiguous anchor')
                for key in tools:
                    entry = main.find(id=key)
                    assert all(texts[key][field] in entry.get_text(' ', strip=True)
                               for field in ('title', 'details', 'example')), (source, key, 'untranslated tool')
                assert len(main.select('#how .fx-steps ol li')) == 3, source
                for href in styles:
                    assert page.find('link', rel='stylesheet', href=href), (source, href)
                assert page.find('script', src=script, defer=True), source
                check_demo(main, source, slug, lang)
                badges = main.select('#get-the-app a.store-badge')
                assert len(badges) == 2 and {a['href'] for a in badges} == STORES, source
                for img in main.select('img'):
                    target = ROOT / urlsplit(img['src']).path.lstrip('/')
                    assert target.is_file() and target.stat().st_size, (source, img['src'])
                for link in main.select('a[href]'):
                    if link['href'] not in STORES:
                        internal(link['href'], source, lang)
    print('PASS: 23 feature links and 23 menu entries in five locales, 40 detail pages and 40 legacy URLs.')


if __name__ == '__main__':
    check_all()
