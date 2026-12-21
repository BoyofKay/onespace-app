"""Non-destructive website security and search-discovery regression checks."""
from pathlib import Path
from bs4 import BeautifulSoup
import json
import re
from xml.etree import ElementTree

ROOT=Path(__file__).resolve().parents[1]
MAIN=['index.html','support.html','faq.html','scenarios.html',
      'living-together.html','long-distance.html','compare.html','tutorials.html']
LANGS=('en','ar','es','fr','de')
for lang in LANGS:
    prefix='' if lang=='en' else lang+'/'
    for page in MAIN:
        html=(ROOT/prefix/page).read_text(encoding='utf-8')
        soup=BeautifulSoup(html,'html.parser')
        title=soup.title
        assert title and title.get_text(strip=True), (lang,page,'title')
        canonical=soup.find('link',rel='canonical')
        assert canonical and canonical.get('href','').startswith('https://onespace.live/'), (lang,page,'canonical')
        alternate={a.get('hreflang') for a in soup.find_all('link',rel='alternate')}
        assert set(LANGS).issubset(alternate), (lang,page,'hreflang parity')
        assert soup.html.get('lang')==lang, (lang,page,'wrong locale')
        assert soup.find('meta',attrs={'name':'referrer'}), (lang,page,'referrer policy')
        csp=soup.find('meta',attrs={'http-equiv':'Content-Security-Policy'})
        assert csp and "object-src 'none'" in csp.get('content',''), (lang,page,'CSP')
        for a in soup.select('a[target="_blank"]'):
            assert 'noopener' in a.get('rel',[]), (lang,page,'external link opener access')
        assert not re.search(r'(?i)sb_secret_|SUPABASE_SERVICE_ROLE_KEY',html), (lang,page,'privileged key reference')
    home=(ROOT/prefix/'index.html').read_text(encoding='utf-8')
    assert 'id="reviews-preview"' not in home and 'data-testimonial-carousel' not in home, (lang,'fake reviews exposed')
    for sensitive in ('confirm.html','unsubscribe.html'):
        txt=(ROOT/prefix/sensitive).read_text(encoding='utf-8')
        assert 'noindex' in txt, (lang,sensitive,'indexing')
# Founder backend (Turnstile server checks) moved to the private app repository on
# 26 Nov 2026: BoyofKay/OneSpace supabase/founders/, test/founders_backend_security_test.dart.
js=(ROOT/'assets/os.js').read_text(encoding='utf-8')
assert "turnstile_unavailable: true" not in js, 'frontend captcha bypass'
assert "$$('form[data-form]').forEach" in js, 'multi-form handler missing'
index=(ROOT/'index.html').read_text(encoding='utf-8')
assert '"aggregateRating"' not in index and 'class="store-rating-row"' not in index
assert '"price": "0"' not in index and "'price': '0'" not in index, 'unconfirmed pricing in structured data'
sitemap=(ROOT/'sitemap.xml').read_text(encoding='utf-8')
published = {item.text for item in ElementTree.fromstring(sitemap).findall('.//{*}loc')}
links = re.findall(r'\]\((https://onespace\.live/[^)]*)\)', (ROOT/'llms.txt').read_text(encoding='utf-8'))
assert links and set(links) <= published, ('llms.txt must link directly to canonical pages', set(links) - published)
for old, target in (('v4.html', '/'), ('v4-tutorial.html', '/how-it-works/')):
    page = BeautifulSoup((ROOT/old).read_text(encoding='utf-8'), 'html.parser')
    assert page.script.string == f"location.replace('{target}'+location.search+location.hash)", old
    assert page.select_one('link[rel="canonical"]')['href'] == 'https://onespace.live' + target, old
topics = ('smart-sharing', 'decide-together', 'trips', 'occasions', 'watchlists', 'memories', 'everyday')
for lang in LANGS:
    prefix='' if lang=='en' else lang+'/'
    assert '<loc>https://onespace.live/'+prefix+'scenarios/</loc>' in sitemap, (lang,'missing scenarios')
    for slug in ('', 'features', *topics):
        route = prefix + (slug + '/' if slug else '')
        page = BeautifulSoup((ROOT/route/'index.html').read_text(encoding='utf-8'), 'html.parser')
        for img in page.select('img'):
            assert int(img.get('width', 0)) > 0 and int(img.get('height', 0)) > 0, (route, img['src'])
        if slug == 'features':
            continue
        records = [json.loads(tag.string) for tag in page.select('script[type="application/ld+json"]')]
        kind = 'WebPage' if slug else 'MobileApplication'
        [entry] = [record for record in records if record.get('@type') == kind]
        assert entry['url'] == page.select_one('link[rel="canonical"]')['href'] == 'https://onespace.live/' + route, route
        assert entry['description'] == page.select_one('meta[name="description"]')['content'], route
        if slug:
            assert entry['inLanguage'] == lang, route
            if lang != 'en':
                assert entry['name'] == page.h1.get_text(' ', strip=True), route
        else:
            assert entry['name'] == 'OneSpace' and set(entry['inLanguage']) == {'en', 'ar'}, route
            [website] = [item for record in records for item in record.get('@graph', []) if item['@type'] == 'WebSite']
            assert set(website['inLanguage']) == set(LANGS), route
    for old in ('join.html', 'join/index.html'):
        page = BeautifulSoup((ROOT/prefix/old).read_text(encoding='utf-8'), 'html.parser')
        assert page.select_one('link[rel="canonical"]')['href'] == 'https://onespace.live/' + prefix, (lang, old)
        assert page.script.string == f"location.replace('/{prefix}'+location.search+'#get-the-app')", (lang, old)
        assert page.noscript.meta['content'] == '0; url=/' + prefix + '#get-the-app', (lang, old)
print('PASS: localized structured data, direct llms.txt links, image dimensions and join redirects')
print('PASS: public web security controls, hidden reviews, safe links, 5-language SEO parity, no unconfirmed price')
