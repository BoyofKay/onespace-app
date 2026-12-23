from pathlib import Path
from bs4 import BeautifulSoup
from check_features import check_all as check_features
from check_learn import check_learn
from check_focus import check_all as check_focus
from check_discovery import check_all as check_discovery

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
    assert len(comparison.select('main h1')) == 1, locale
    for target in ('why', 'the-difference', 'compare-tools-title', 'movie', 'movies',
                   'gifts', 'distance', 'album', 'get-the-app', 'own', 'together', 'apart'):
        assert len(comparison.select('main #' + target)) == 1, (locale, target)
    rows = comparison.select('#matrixbody tr[data-modes]')
    assert len(rows) == 13 and all(r.select_one('.rowaction') for r in rows), locale
    assert [b['data-f'] for b in comparison.select('#filters button')] == list('aspd'), locale
    drawers = comparison.select('#matrixbody [data-show]')
    assert [b['data-show'] for b in drawers] == ['smart','decision','count','letter','language'], locale
    for button in drawers:
        assert comparison.find(id=button['aria-controls']).has_attr('hidden'), locale
    assert len(comparison.select('.trybar a')) == 5, locale
    assert len(comparison.select('a[href^="/' + prefix + 'scenarios/#story-"]')) >= 3, locale
    assert comparison.select_one('#why-strings[type="application/json"]'), locale
    assert '{mix}' not in str(comparison.main) and '{{' not in str(comparison.main) and '%%' not in str(comparison.main), locale
    assert len(comparison.select('#get-the-app a.store-badge img')) == 2, locale
    assert comparison.select_one('script[src^="/assets/why.js?v="][defer]'), locale
    assert soup.select_one('main #different h2'),(locale,'homepage differentiators')
    highlights = soup.select('main #different .home-examples article')
    destinations = ['smart-sharing/', 'trips/', 'occasions/', 'decide-together/', 'decide-together/#how', 'watchlists/']
    assert [item.select_one('h3 a')['href'] for item in highlights] == [
        f'/{prefix}{target}' for target in destinations], (locale, 'localized feature links')
    assert len({item.select_one('img.qa-art')['src'] for item in highlights}) == 6, (locale, 'feature icons')
    assert all(item.p.get_text(strip=True) for item in highlights), (locale, 'feature details')
    closing = soup.select_one('main #one-list .home-heading')
    assert len(closing.select('h2 > span')) == 4 and closing.p.get_text(strip=True), (locale, 'closing lines')
    assert closing.select_one('h2 .home-blue').get_text(strip=True) == 'OneSpace.', (locale, 'closing brand')
    assert not soup.select('#get-the-app .store-arrival-note'), (locale, 'unwanted store availability note')
    assert not soup.select('.home-intro :is(.ob-cards, .ob-example, .toast, [data-toast-slot])'), (locale, 'unexpected hero notifications')
    # Orbit leads the homepage. Keep the real app screens in the introduction and chapters.
    for section, pose in (('.home-intro','orbit'),('#plan','plan'),('#connect','connect'),('#library','library')):
        path=f'/assets/orbit/{pose}.webp'
        art=soup.select(f'{section} img[src="{path}"]')
        assert len(art)==1 and art[0].has_attr('alt'), (locale,section,'missing Orbit artwork',path)
        assert (ROOT / path.lstrip('/')).stat().st_size>0, (locale,section,path)
    assert len(soup.select('main #what-is-onespace .fan img[src*="/assets/app/"]'))==3, (locale,'app screenshot fan')
    captures={'#what-is-onespace .fan .d1':'library', '#what-is-onespace .fan .d2':'scrapbook',
              '#what-is-onespace .fan .d3':'connect',
              '#plan .home-screen':'plan', '#connect .home-screen':'connect', '#library .home-screen':'library'}
    for slot, key in captures.items():
        shot=soup.select_one(slot+' img[src*="/assets/app/"]')
        assert shot and shot.get('src')==f'/assets/app/en/home/{key}.webp', (locale,slot)
        assert shot.get('alt','').strip() and (shot['width'],shot['height'])==('709','1536'), (locale,slot)
    assert not soup.select('.home-device .capture-tagline'), (locale,'unexpected legacy overlay')
    assert not soup.select('main :is(.hero-xl,.home-intro) :is(.avatars,.rotator,.trust,.fan)'),(locale,'retired hero details')
    assert len(soup.select('main #get-the-app'))==1, (locale,'unique store section')
    assert len(soup.select('#get-the-app a.store-badge img'))==2, (locale,'store badges')
    for slot in ('header', '.home-intro'):
        links=soup.select(slot+' a[href$="#get-the-app"]')
        assert links and all(a['href'] in ('#get-the-app',f'/{prefix}#get-the-app') for a in links), (locale,slot,'store jump')
    # The film is played on demand, independently of the muted, autoplaying feature clips.
    promo=soup.select_one('main #promo-video')
    assert promo and len(promo.select('video'))==1 and not promo.select('iframe, a[href="#"]'), (locale,'homepage film')
    film=promo.video
    assert film.has_attr('controls') and film.has_attr('playsinline') and film.get('preload')=='none',locale
    assert not any(film.has_attr(attr) for attr in ('autoplay','data-autoplay','loop','muted')),locale
    assert promo.h2['id']==film['aria-labelledby'] and promo.h2.get_text(strip=True),locale
    assert film['src']==film.a['href']=='/assets/app/video/onespace-19.mp4',locale
    assert film['poster']=='/assets/app/video/onespace-19.webp',locale
    for attr in ('src','poster'):
        assert (ROOT / film[attr].lstrip('/')).stat().st_size>0,(locale,attr)
    tracks=film.select('track[kind="subtitles"]')
    assert sorted(t['srclang'] for t in tracks)==['ar','de','en','es','fr'],locale
    assert [t['srclang'] for t in tracks if t.has_attr('default')]==([] if locale=='en' else [locale]),locale
    for track in tracks:
        assert track['label'] and track['src']==f'/assets/app/video/onespace-{track["srclang"]}.vtt',locale
        cues=(ROOT / track['src'].lstrip('/')).read_text(encoding='utf-8-sig')
        assert cues.startswith('WEBVTT') and '-->' in cues,(locale,track['srclang'])

css=(ROOT/'assets/os.css').read_text(encoding='utf8')
for phrase in ('font-size:12.75px!important','font-size:10.5px!important','border-inline-end',
               '.mega-intro','.mega-link-copy','@media (max-width:1250px)'):
    assert phrase in css,phrase
print('PASS: five-language navigation, four tabs, Orbit, app screenshots, homepage video and store links.')
check_features()
check_learn()
check_focus()
check_discovery()
