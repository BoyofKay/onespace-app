"""Non-destructive website security and search-discovery regression checks."""
from pathlib import Path
from bs4 import BeautifulSoup
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
MAIN=['index.html','support.html','faq.html','scenarios.html',
      'living-together.html','long-distance.html','compare.html','tutorials.html']
SHARED=('features','trips','memories','living-together','long-distance','on-my-own')
LANGS=('en','ar','es','fr','de')
for lang in LANGS:
    prefix='' if lang=='en' else lang+'/'
    for page in MAIN:
        html=(ROOT/prefix/page).read_text(encoding='utf-8')
        soup=BeautifulSoup(html,'html.parser')
        tagline = 'كل ما تحتاجه. في مكان واحد.' if lang == 'ar' else 'All You Need. OneSpace.'
        assert [n.get_text(strip=True) for n in soup.select('.brand-tagline')] == [tagline, tagline], (lang, page, 'header and footer')
        org = json.loads(soup.select_one('script[type="application/ld+json"]').string)['@graph'][0]
        assert org['slogan'] == tagline, (lang, page, 'organization slogan')
        if page == 'index.html':
            assert soup.select_one('.home-intro .home-tagline').get_text(strip=True) == tagline, (lang, 'hero tagline')
            hooks = {
                'en': 'Create your own space.', 'ar': 'أنشئ مساحتك الخاصة.',
                'es': 'Crea tu propio espacio.', 'fr': 'Créez votre propre espace.',
                'de': 'Schaffe deinen eigenen Raum.',
            }
            assert soup.h1.get_text(' ', strip=True) == hooks[lang], (lang, 'localized personal invitation')
            assert soup.select_one('.home-intro .home-invite').get_text(strip=True), (lang, 'partner invitation')
            assert len(soup.select('#what-is-onespace .home-example span')) == 2, (lang, 'organization and connection headline')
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
    # Chat apps cache previews by address: each picture must exist and carry its own content hash.
    for page in ['index.html','privacy.html','faq.html']+[slug+'.html' for slug in SHARED]:
        slug=page.removesuffix('.html')
        picture=ROOT/'assets'/'press'/f"share-{slug+'-' if slug in SHARED else ''}{lang}.jpg"
        digest=hashlib.sha256(picture.read_bytes()).hexdigest()[:10]
        assert picture.stat().st_size<300_000, (lang,page,'link preview image is too heavy for chat apps')
        for route in (page,'index.html' if page=='index.html' else slug+'/index.html'):
            soup=BeautifulSoup((ROOT/prefix/route).read_text(encoding='utf-8'),'html.parser')
            share=soup.find('meta',property='og:image')['content']
            assert share==f'https://onespace.live/assets/press/{picture.name}?v={digest}', (lang,route,'link preview image')
    # Old bookmarks should reach the public download buttons, never the private dashboard.
    for suffix in ('share-kit/index.html', 'share-kit.html'):
        kit = BeautifulSoup((ROOT/prefix/suffix).read_text(encoding='utf-8'), 'html.parser')
        assert kit.select_one('meta[name=robots]')['content']=='noindex'
        assert kit.a['href']=='/'+prefix+'#get-the-app'
        assert not kit.select('a[download], #c-one-liner')
    for filename in ('sitemap.xml','llms.txt'):
        assert '/share-kit' not in (ROOT/filename).read_text()
    for slug in ('index','support','terms','privacy','delete-account','guides','faq','tutorials','scenarios','whats-new'):
        markup = (ROOT/prefix/(slug+'.html')).read_text()
        assert 'share-kit' not in markup and 'whats-new/#status' not in markup and 'whats-new.html#status' not in markup
        if slug in ('support','terms','privacy','delete-account'):
            view = BeautifulSoup(markup, 'html.parser')
            assert len(view.select('#get-the-app .store-badge'))==2
            if slug == 'support':
                assert view.select_one('#signin') and view.select_one('form[data-form]')
    home=(ROOT/prefix/'index.html').read_text(encoding='utf-8')
    assert 'id="reviews-preview"' not in home and 'data-testimonial-carousel' not in home, (lang,'fake reviews exposed')
    for sensitive in ('confirm.html','unsubscribe.html'):
        txt=(ROOT/prefix/sensitive).read_text(encoding='utf-8')
        assert 'noindex' in txt, (lang,sensitive,'indexing')
for entry in ('app-invite', 'qa-invite'):
    invite = BeautifulSoup((ROOT/entry/'index.html').read_text(encoding='utf-8'), 'html.parser')
    assert invite.select_one('strong[lang=en]').text == 'All You Need. OneSpace.', entry
    assert invite.select_one('strong[lang=ar][dir=rtl]').text == 'كل ما تحتاجه. في مكان واحد.', entry
# Founder backend (Turnstile server checks) moved to the private app repository on
# 26 Nov 2026: BoyofKay/OneSpace supabase/founders/, test/founders_backend_security_test.dart.
js=(ROOT/'assets/os.js').read_text(encoding='utf-8')
assert "turnstile_unavailable: true" not in js, 'frontend captcha bypass'
assert "$$('form[data-form]').forEach" in js, 'multi-form handler missing'
index=(ROOT/'index.html').read_text(encoding='utf-8')
assert '"aggregateRating"' not in index and 'class="store-rating-row"' not in index
assert '"price": "0"' not in index and "'price': '0'" not in index, 'unconfirmed pricing in structured data'
sitemap=(ROOT/'sitemap.xml').read_text(encoding='utf-8')
for lang in LANGS:
    prefix='' if lang=='en' else lang+'/'
    assert '<loc>https://onespace.live/'+prefix+'scenarios/</loc>' in sitemap, (lang,'missing scenarios')
print('PASS: public web security controls, hidden reviews, safe links, 5-language SEO parity, no unconfirmed price')
