"""Offline checks for Learn, including the content behind legacy bookmarks."""
import hashlib
import sys
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'content'))
from faq_master import web_groups

SITE = 'https://onespace.live/'
SECTIONS = ('tutorials', 'guides', 'scenarios', 'faq', 'whats-new')
ARTICLES = sorted(p.stem for p in ROOT.glob('guide-*.html'))
FAQ_IDS = {g['id'] + '-' + item['id'] for g in web_groups() for item in g['items']}
STORES = {
    'https://apps.apple.com/app/id6848156579',
    'https://play.google.com/store/apps/details?id=live.onespace.app',
}


def asset(name):
    content = (ROOT / 'assets' / name).read_bytes()
    assert content.strip(), (name, 'empty asset')
    return f'/assets/{name}?v={hashlib.sha256(content).hexdigest()[:10]}'


def check_page(locale, slug, legacy, css, js):
    prefix = '' if locale == 'en' else locale + '/'
    file = prefix + slug + ('.html' if legacy else '/index.html')
    source = (ROOT / file).read_text(encoding='utf-8')
    page = BeautifulSoup(source, 'html.parser')
    route = '/' + prefix + slug + '/'
    if legacy:
        assert f'location.replace({route!r}+location.search+location.hash)' in source, file
    assert page.select_one('link[rel=canonical]')['href'] == SITE.rstrip('/') + route, file
    assert page.html['lang'] == locale and page.html['dir'] == ('rtl' if locale == 'ar' else 'ltr'), file
    assert page.find('link', rel='stylesheet', href=css) and page.find('script', src=js), file
    main = page.select_one('main.learn-page')
    assert main and main.h1 and len(page.select('h1')) == 1 and main.h1.get_text(strip=True), file
    ids = [node['id'] for node in main.select('[id]')]
    assert all(ids) and len(ids) == len(set(ids)), (file, 'ambiguous bookmarks')

    def target(link):
        url = urljoin(SITE + file, link['href'])
        return url.replace('.html', '/') if legacy else url

    nav = page.select('.learn-nav a[href]')
    expected = {SITE + prefix + name + '/' for name in SECTIONS}
    assert len(nav) == 5 and {target(a) for a in nav} == expected, (file, 'Learn links')
    current = 'guides' if slug in ARTICLES else slug
    active = [target(a) for a in nav if a.get('aria-current') == 'page']
    assert active == [SITE + prefix + current + '/'], (file, 'active section')
    badges = page.select('#get-the-app a.store-badge')
    assert len(badges) == 2 and {a['href'] for a in badges} == STORES, (file, 'store links')
    if slug in SECTIONS and slug != 'whats-new':
        assert main.select_one('input#learn-search'), (file, 'search')

    if slug in ('tutorials', 'faq') or slug in ARTICLES:
        headings = main.select('.article h2' if slug in ARTICLES else '.faq-group')
        links = main.select('.toc a[href]' if slug in ARTICLES else '.with-toc .toc a[href]')
        assert headings and [a['href'] for a in links] == ['#' + h['id'] for h in headings], (file, 'contents')
    if slug in ('tutorials', 'faq'):
        items = main.select('details[data-faq]')
        if slug == 'tutorials':
            assert len(items) == 30, (file, 'tutorial count')
            assert len(main.select('.lk-show img[src^="/assets/app/focus/"]')) == 6, file
            assert not main.select('video, .device'), (file, 'outdated tutorial captures')
            assert all(d.select_one('ol li') for d in items), (file, 'missing steps')
        else:
            assert {item['id'] for item in items} == FAQ_IDS and 'subscriptions-price' in FAQ_IDS, file
        return {d['id'] for d in items}
    if slug == 'guides':
        cards = main.select('a.art-card')
        assert len(cards) == 13 and {target(a) for a in cards} == {SITE + prefix + s + '/' for s in ARTICLES}, file
        assert len(main.select('details.guide-show-more a.art-card')) == 10, file
    if slug == 'scenarios':
        stories = main.select('details.journey-episode')
        assert len(stories) == 30 and all(d['id'].startswith('story-') for d in stories), file
        return {d['id'] for d in stories}
    if slug == 'whats-new':
        assert main.select_one('#status') and main.select('.timeline article'), file
        assert SITE + prefix + 'faq/#subscriptions-price' in {target(a) for a in main.select('a[href]')}, file


def check_learn():
    assert len(ARTICLES) == 13, 'Expected 13 guides'
    css, js = asset('learn.css'), asset('learn.js')
    bookmarks = {}
    for locale in ('en', 'ar', 'es', 'fr', 'de'):
        for slug in (*SECTIONS, *ARTICLES):
            for legacy in (False, True):
                ids = check_page(locale, slug, legacy, css, js)
                if ids is not None:
                    bookmarks.setdefault(slug, ids)
                    assert ids == bookmarks[slug], (locale, slug, 'bookmark mismatch')
    print('PASS: Learn navigation, tutorials, guides, stories, FAQs and updates on 90 pages and 90 legacy routes.')


if __name__ == '__main__':
    check_learn()
