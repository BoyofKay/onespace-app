from pathlib import Path
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
required={'mega-features':{'features.html','smart-sharing.html','decide-together.html','trips.html',
    'everyday.html','occasions.html','watchlists.html','memories.html','connect-care.html#letters','connect-care.html#gestures','connect-care.html#checkins','connect-care.html#journal'},
 'mega-couples':{'long-distance.html','living-together.html','on-my-own.html'},
 'mega-learn':{'guides.html','tutorials.html','scenarios.html','faq.html','whats-new.html'}}
for locale in ('en','ar','es','fr','de'):
    prefix='' if locale=='en' else locale+'/'
    page=ROOT/prefix/'index.html'
    soup=BeautifulSoup(page.read_text(encoding='utf8'),'html.parser')
    panel_ids={p.get('id') for p in soup.select('.drop-panel.mega-panel')}
    assert panel_ids==set(required), (locale,panel_ids)
    for pid,links in required.items():
        panel=soup.select_one('#'+pid)
        assert panel, (locale,pid)
        assert panel.select_one('.mega-intro'), (locale,pid,'missing intro')
        assert panel.select_one('.mega-section'), (locale,pid,'missing groups')
        assert not panel.select('.e, .card, img:not(.qa-art)'), (locale,pid,'unexpected tiles')
        all_links=[a.get('href','') for a in panel.select('a')]
        for target in links:
            clean_target=target.replace(".html", "/")
            expected='/' + ('' if locale=='en' else locale+'/') + clean_target
            assert expected in all_links or target in all_links, (locale,pid,target,all_links)
    keys = ['today','plan','connect','library']
    columns = soup.select('#mega-features .mega-section')
    assert [col['data-tab'] for col in columns] == keys, locale
    assert [len(c.select('.mega-link')) for c in columns] == [4,6,7,6], locale
    features = BeautifulSoup((ROOT / prefix / 'features/index.html').read_text(), 'html.parser')
    for key, col in zip(keys,columns):
        link=col.select_one('.mega-section-label a')
        assert link['href']=='/'+prefix+'features/#'+key, (locale,key,link)
        assert link.img['src'].endswith('/space/tab-'+key+'.webp')
        for row in col.select('.mega-link'):
            assert row.b.get_text(strip=True) and row.img and row.img['alt']==''
            assert (ROOT / row.img['src'].lstrip('/')).is_file(), row.img
        assert len(features.select('#'+key))==1, (locale,key)
    assert [x['href'] for x in features.select('.qa-jump a')]==['#'+key for key in keys]
    assert features.select_one('#remember') and features.select_one('#coordinate')
    # Keep the four-tab menu and full Features page independent of the homepage.
    assert not soup.main.select('[data-views=live], .pains, .promise, .art-card, .watch-clips'),(locale,'retired homepage section')
    for style in ['paper','illustrated']:
        for key in keys:
            for suffix in ['','-dark']:
                assert (ROOT / 'assets' / 'space' / f'{style}-{key}{suffix}.webp').is_file()
    assert len(soup.select('.mega-panel .mega-link'))==31, locale
    assert not soup.select('#mega-features a[href$="compare.html"]'), locale
    why = soup.select('header .menu > a[href$="/compare/"]')
    assert len(why) == 1, (locale, 'why OneSpace must be top-level')
    assert len(soup.select('#mega-features .mega-section')) == 4, locale
    assert not soup.select('.mega-panel .mega-link .e'), locale
    # Official mark remains the same image on every localized page.
    marks=soup.select('header .brand img')
    assert len(marks)==1 and marks[0].get('src','').split('?')[0].endswith('assets/mark.svg'), locale
    comparison=BeautifulSoup((ROOT/prefix/'compare/index.html').read_text(encoding='utf8'),'html.parser')
    assert len(comparison.select('#the-difference .difference-row'))==4, (locale,'Why OneSpace comparison')
    assert soup.select_one('main #different h2'),(locale,'homepage differentiators')
    assert len(soup.select('main .hero-xl img[src*="/assets/app/"]'))>=3, (locale,'app screenshot fan')
    assert not soup.select('main .hero-xl :is(.avatars,.rotator,.trust)'),(locale,'retired hero details')
    # Until there is a video, the poster must not pretend to be a working player.
    promo=soup.select_one('main #promo-video')
    assert promo and not promo.select('button, a[href="#"], [role="button"], iframe, video'), (locale,'video placeholder')

css=(ROOT/'assets/os.css').read_text(encoding='utf8')
for phrase in ('font-size:12.75px!important','font-size:10.5px!important','border-inline-end',
               '.mega-intro','.mega-link-copy','@media (max-width:1250px)'):
    assert phrase in css,phrase
print('PASS: full five-language mega menu parity, destination links, four tabs and QA app artwork.')
