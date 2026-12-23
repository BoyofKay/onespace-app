"""Offline discovery checks against generated clean routes, independent of build.py."""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://onespace.live/'
LANGS = ('en', 'ar', 'es', 'fr', 'de')
PAGE_COUNT = 180
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9', 'x': 'http://www.w3.org/1999/xhtml'}
APP = {'MobileApplication', 'SoftwareApplication'}


def localized(lang, slug=''):
    return SITE + ('' if lang == 'en' else lang + '/') + slug


def variants(url):
    """Derive every sibling from its path so two wrong reciprocal links cannot agree."""
    path = url[len(SITE):]
    first, _, rest = path.partition('/')
    lang, slug = (first, rest) if first in LANGS[1:] else ('en', path)
    siblings = {code: localized(code, slug) for code in LANGS}
    siblings['x-default'] = siblings['en']
    return lang, slug, siblings


def entities(value):
    if isinstance(value, dict):
        if '@type' in value:
            yield value
        for child in value.values():
            yield from entities(child)
    elif isinstance(value, list):
        for child in value:
            yield from entities(child)


def check_schema(page, url, lang, slug, errors):
    types = set()
    for script in page.find_all('script', type='application/ld+json'):
        try:
            data = json.loads(script.string or '')
        except ValueError as exc:
            errors.append(f'{url} invalid JSON-LD: {exc}')
            continue
        for root in data if isinstance(data, list) else [data]:
            if not isinstance(root, dict) or not root.get('@context'):
                errors.append(f'{url} missing JSON-LD context')
                continue
            for node in entities(root):
                kind = node['@type']
                names = kind if isinstance(kind, list) else [kind]
                if not names or not all(isinstance(name, str) and name for name in names):
                    errors.append(f'{url} invalid JSON-LD type {kind!r}')
                    continue
                kinds = set(names)
                types.update(kinds)
                language = node.get('inLanguage')
                if kinds & APP and language not in (['ar', 'en'], ['en', 'ar']):
                    errors.append(f'{url} app languages must be en and ar, got {language!r}')
                if kinds & {'WebPage', 'Article'} and language != lang:
                    errors.append(f'{url} wrong {kind} language: {language!r}')
                if 'Article' in kinds and (not node.get('headline') or node.get('mainEntityOfPage') != url):
                    errors.append(f'{url} missing article headline or incorrect mainEntityOfPage')
                if 'FAQPage' in kinds and not node.get('mainEntity'):
                    errors.append(f'{url} empty FAQPage')
    required = {'Organization', 'WebSite'}
    if not slug and not types & APP:
        errors.append(f'{url} missing application schema')
    if slug.startswith('guide-'):
        required.add('Article')
    if slug == 'faq/':
        required.add('FAQPage')
    if required - types:
        errors.append(f'{url} missing JSON-LD types {sorted(required - types)}')


def check_metadata(page, url, lang, seen, errors):
    if not page.html or page.html.get('lang') != lang:
        errors.append(f'{url} expected html lang={lang}')
    if [tag.get('href') for tag in page.find_all('link', rel='canonical')] != [url]:
        errors.append(f'{url} missing, duplicate or incorrect canonical')
    for tag in page.find_all('meta'):
        if tag.get('name', '').lower() in ('robots', 'googlebot', 'bingbot'):
            if re.search(r'\b(noindex|none)\b', tag.get('content', ''), re.I):
                errors.append(f'{url} excluded from indexing by {tag}')
    headings = page.find_all('h1')
    if len(headings) != 1 or not headings[0].get_text(strip=True):
        errors.append(f'{url} expected one nonempty H1')
    titles = [t.get_text(strip=True) for t in page.head.find_all('title')] if page.head else []
    descriptions = [t.get('content', '') for t in page.find_all('meta', attrs={'name': 'description'})]
    for field, values in [('title', titles), ('description', descriptions)]:
        if len(values) != 1 or not values[0].strip():
            errors.append(f'{url} expected one nonempty {field}')
            continue
        key = (lang, field, ' '.join(values[0].casefold().split()))
        if key in seen:
            errors.append(f'{url} duplicate {field} with {seen[key]}')
        seen[key] = url


def check_all():
    errors = []
    entries = ET.parse(ROOT / 'sitemap.xml').findall('s:url', NS)
    urls = {entry.findtext('s:loc', namespaces=NS) for entry in entries}
    if len(entries) != PAGE_COUNT or len(urls) != PAGE_COUNT:
        errors.append(f'Expected {PAGE_COUNT} unique sitemap pages, got {len(urls)} from {len(entries)} entries')
    seen, ids, links, fragments = {}, {}, {}, []
    for entry in entries:
        url = entry.findtext('s:loc', namespaces=NS)
        if not url or not re.fullmatch(re.escape(SITE) + r'(?:[a-z0-9-]+/)*', url):
            errors.append(f'Invalid sitemap URL {url!r}')
            continue
        lang, slug, expected = variants(url)
        file = ROOT / url[len(SITE):] / 'index.html'
        if not file.is_file():
            errors.append(f'{url} missing index.html')
            continue
        page = BeautifulSoup(file.read_text(encoding='utf-8'), 'html.parser')
        if not urls.issuperset(expected.values()):
            errors.append(f'{url} missing sitemap siblings {set(expected.values()) - urls}')
        for source, tags in [('HTML', page.find_all('link', rel='alternate', hreflang=True)),
                             ('XML', entry.findall('x:link[@rel="alternate"]', NS))]:
            actual = {tag.get('hreflang'): tag.get('href') for tag in tags}
            if len(tags) != len(expected) or actual != expected:
                errors.append(f'{url} {source} hreflang mismatch or duplicate: {actual}')

        check_metadata(page, url, lang, seen, errors)
        check_schema(page, url, lang, slug, errors)

        if not slug:
            redirect = page.find('script', id='legacy-pricing')
            if not redirect or not all(x in (redirect.string or '') for x in ('#plans', 'faq/', 'location.search', '#subscriptions-price')):
                errors.append(f'{url} missing pricing campaign recovery')
        if slug == 'faq/' and not page.select_one('details[data-faq]#subscriptions-price'):
            errors.append(f'{url} missing pricing campaign answer')
        if slug in ('', 'features/', 'guides/', 'on-my-own/', 'trips/', 'occasions/', 'watchlists/', 'decide-together/',
                    'smart-sharing/', 'connect-care/', 'memories/', 'everyday/'):
            for name, field in [('title', page.title), ('description', page.find('meta', attrs={'name':'description'}))]:
                social = page.find('meta', property='og:' + name)
                expected_text = (field.get('content') or field.get_text(strip=True)) if field else None
                if not social or not expected_text or social.get('content') != expected_text:
                    errors.append(f'{url} search and social {name} differ')
        named = page.find_all(id=True)
        ids[url] = {tag['id'] for tag in named}
        if len(ids[url]) != len(named):
            errors.append(f'{url} duplicate id')
        links[url] = set()
        for a in page.find_all('a', href=True):
            target = urlsplit(urljoin(url, a['href']))
            if target.netloc != 'onespace.live' or target.path.startswith('/assets/'):
                continue
            dest = target._replace(query='', fragment='').geturl()
            if dest not in urls:
                errors.append(f'{url} unexpected internal destination {a["href"]}')
            elif 'data-language-switch' in a.attrs:
                if expected.get(a['data-language-switch']) != dest:
                    errors.append(f'{url} incorrect language switch to {dest}')
            elif variants(dest)[0] != lang:
                errors.append(f'{url} content link changes language to {dest}')
            else:
                links[url].add(dest)
            if target.fragment:
                fragments.append((url, dest, unquote(target.fragment)))

    for url, dest, fragment in fragments:
        if fragment not in ids.get(dest, ()):
            errors.append(f'{url} broken anchor {dest}#{fragment}')
    pending = [localized(lang) for lang in LANGS]
    reached = set()
    while pending:
        url = pending.pop()
        if url not in reached:
            reached.add(url)
            pending.extend(links.get(url, ()))
    if urls - reached:
        errors.append(f'Unreachable pages: {urls - reached}')
    text = (ROOT / 'llms.txt').read_text(encoding='utf-8')
    refs = set(re.findall(r'https?://onespace\.live/[^\s)<>]*', text))
    if SITE not in refs:
        errors.append('llms.txt missing canonical homepage')
    invalid = sorted(refs - urls)
    if invalid:
        errors.append(f'llms.txt has {len(invalid)} noncanonical URLs including {invalid[:3]}')
    if errors:
        raise AssertionError('\n'.join(errors))
    print(f'PASS: {len(urls)} pages, {len(fragments)} anchors, localized discovery and structured data.')


if __name__ == '__main__':
    check_all()
