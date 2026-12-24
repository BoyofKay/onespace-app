"""Checks approved content expansion and full EN/AR/ES/FR/DE parity."""
from pathlib import Path
from bs4 import BeautifulSoup
import json
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'content'))
from guide_additions_1 import GUIDE_ADDITIONS_1
from guide_additions_2 import GUIDE_ADDITIONS_2
from guide_examples import EXAMPLES
from faq_additions import FAQ_ADDITIONS
from faq_master import web_groups as _faq_web_groups, groups as _faq_groups
from tutorial_additions import TUTORIAL_ADDITIONS
from tutorial_journeys import JOURNEY_TUTORIAL_ADDITIONS
assert sum(map(len,FAQ_ADDITIONS.values()))==18  # 12 + 6 closed-tester answers (26 Nov 2026)
# 27 Nov 2026: the FAQ is content/faq/*.json (website items) plus the website-only Founder group.
def _expected_faq_total():
    en=BeautifulSoup((ROOT/'faq.html').read_text(encoding='utf8'),'html.parser')
    total=len(en.select('details[data-faq]'))
    web=sum(len(g['items']) for g in _faq_web_groups())
    # 27 Nov 2026 (owner): only the shared FAQ; no Founder Members group.
    assert total==web and not en.select('#founders'),(total,web)
    return total
EXPECTED_FAQ=_expected_faq_total()

# The live app feed must match the offline FAQ in source order. Only bilingual
# app entries belong here. A future format change needs a new versioned URL.
def _bilingual(value):
    if isinstance(value, list):
        return [_bilingual(v) for v in value]
    if isinstance(value, dict):
        return {k:_bilingual(v) for k,v in value.items() if k not in ('es','fr','de')}
    return value

app_groups=[]
for group in _faq_groups():
    items=[item for item in group['items'] if item.get('where','both') in ('app','both')]
    if items:
        app_groups.append(_bilingual({**group, 'items':items}))
feed=json.loads((ROOT/'assets/app-faq-v1.json').read_text(encoding='utf8'))
assert feed=={'version':1,'groups':app_groups}


assert sum(map(len,TUTORIAL_ADDITIONS.values()))==12
assert len(JOURNEY_TUTORIAL_ADDITIONS['journey'])==2
ALL_GUIDES=GUIDE_ADDITIONS_1+GUIDE_ADDITIONS_2
assert len(ALL_GUIDES)==9 and len({g['slug'] for g in ALL_GUIDES})==9
for lang_idx,lang in enumerate(('en','ar','es','fr','de')):
    prefix='' if lang=='en' else lang+'/'
    faq=BeautifulSoup((ROOT/prefix/'faq.html').read_text(encoding='utf8'),'html.parser')
    tutorials=BeautifulSoup((ROOT/prefix/'tutorials.html').read_text(encoding='utf8'),'html.parser')
    listing=BeautifulSoup((ROOT/prefix/'guides.html').read_text(encoding='utf8'),'html.parser')
    assert len(faq.select('details[data-faq]'))==EXPECTED_FAQ,(lang,'FAQ count')
    # Keep the published subscription policy, shared FAQ and download links aligned.
    home=BeautifulSoup((ROOT/prefix/'index.html').read_text(encoding='utf8'),'html.parser')
    terms=BeautifulSoup((ROOT/prefix/'terms/index.html').read_text(encoding='utf8'),'html.parser')
    privacy=BeautifulSoup((ROOT/prefix/'privacy/index.html').read_text(encoding='utf8'),'html.parser')
    deletion=BeautifulSoup((ROOT/prefix/'delete-account/index.html').read_text(encoding='utf8'),'html.parser')
    # Rollout dates are internal. Publish only what a new customer needs to know.
    retired = {
        'en': 'if you already had an account',
        'ar': 'قبل بدء الاشتراكات',
        'es': 'cuando se introdujeron las suscripciones',
        'fr': 'au lancement des abonnements',
        'de': 'bei einführung der abos',
    }
    for doc in (faq, terms, privacy, deletion):
        assert retired[lang] not in doc.get_text(' ', strip=True).lower(), lang
    # Pricing stays in the FAQ and terms. Only the app store cards belong here.
    assert not home.select('.access-notice, #plans-title, #plans p, #plans a'),lang
    assert len(home.select('#get-the-app a.store-badge'))==2,lang
    for event in ('hero_get_app','nav_get_app','sticky_get_app'):
        buttons=home.select(f'a[data-track="{event}"]')
        assert buttons and all(a.get('href') in ('#get-the-app',f'/{prefix}#get-the-app') for a in buttons),(lang,event)
    for event,asset,url in (
            ('store_android_play',f'google-play-{lang}.png','https://play.google.com/store/apps/details?id=live.onespace.app'),
            ('store_iphone_appstore',f'app-store-{lang}.svg','https://apps.apple.com/app/id6848156579')):
        badge=home.select_one(f'#get-the-app a.store-badge[data-track="{event}"]')
        assert badge and badge.get('href')==url,(lang,event)
        assert badge.img.get('src')=='/assets/badges/'+asset,(lang,event)
        assert badge.img.get('alt') and (ROOT/'assets/badges'/asset).is_file(),(lang,asset)
    for doc in (faq,privacy,terms):
        sections=doc.select('.with-toc h2[id]')
        bookmarks=doc.select('nav.toc a')
        assert sections and len(bookmarks)==len(sections),lang
        for link,heading in zip(bookmarks,sections):
            assert link['href']=='#'+heading['id'],(lang,link)
            assert link.get_text(strip=True)==heading.get_text(strip=True),(lang,link)
    if lang=='en':
        text=' '.join(d.get_text(' ',strip=True).lower() for d in (home,faq,terms,privacy))
        for phrase in ('planned us price','free to use today','we’ll announce','we will announce',
                       'when subscriptions launch','plan to introduce subscriptions'):
            assert phrase not in text,phrase
        assert 'random installation id' in privacy.get_text(' ',strip=True).lower()
        assert 'starts on for android and off for iphone' in faq.get_text(' ',strip=True).lower()

    assert faq.select_one('#subscriptions-price summary'),lang
    subscriptions=next(group for group in _faq_web_groups() if group['id']=='subscriptions')
    assert len(subscriptions['items'])==7
    for item in subscriptions['items']:
        question=faq.select_one('#subscriptions-'+item['id'])
        for number,(kind,answer) in enumerate(item['a']):
            assert kind=='p' and answer[lang] in question.get_text(' ',strip=True),(lang,item['id'])
            doc=privacy if item['id']=='data' else terms
            assert answer[lang] in doc.select_one('.legal').get_text(' ',strip=True),(lang,item['id'])
            if item['id']=='price':
                assert answer[lang] not in home.get_text(' ',strip=True),lang
            if item['id']=='cancel' and number==1:
                assert answer[lang] in deletion.select_one('.legal').get_text(' ',strip=True),lang
    faq_schema=[json.loads(s.string) for s in faq.select('script[type="application/ld+json"]')
                if s.string and json.loads(s.string).get('@type')=='FAQPage']
    assert len(faq_schema)==1,(lang,'FAQ schema')
    assert len(faq_schema[0]['mainEntity'])==EXPECTED_FAQ,(lang,'FAQ JSON-LD length')
    for i,entry in enumerate(faq_schema[0]['mainEntity']):
        card=faq.select('details[data-faq]')[i]
        assert entry['name']==card.summary.get_text(' ',strip=True),(lang,'FAQ schema name',i)
        assert entry['acceptedAnswer']['text']==card.find('div').get_text(' ',strip=True),(lang,'FAQ schema answer',i)
    assert len(tutorials.select('details[data-faq]'))==30,(lang,'tutorial count')
    assert len(listing.select('a.art-card'))==13,(lang,'guide cards')
    assert len(listing.select('details.guide-show-more'))==1,(lang,'extra guides are opt-in')
    assert len(listing.select('details.guide-show-more a.art-card'))==10,(lang,'hidden guides')
    assert len(tutorials.select('a[href*="scenarios.html#story-"]'))>=2,(lang,'tutorial journey links')
    # 27 Nov 2026: only the website-only Founder questions still come from faq_additions;
    # the rest of the FAQ is content/faq/*.json (checked by the schema/count tests above).
    for grp in []:  # Founder Members questions removed from the FAQ (27 Nov 2026)
        for q,a in grp:
            assert q[lang_idx] in faq.get_text(' ',strip=True),(lang,'FAQ question',q[0])
            assert a[lang_idx] in faq.get_text(' ',strip=True),(lang,'FAQ answer',q[0])
    for group in [*TUTORIAL_ADDITIONS.values(),*JOURNEY_TUTORIAL_ADDITIONS.values()]:
        for guide in group:
            assert guide['t'][lang_idx] in tutorials.get_text(' ',strip=True),(lang,'tutorial title')
            for step in guide['steps']:
                rendered=BeautifulSoup(step[lang_idx],'html.parser').get_text(' ',strip=True)
                assert rendered in tutorials.get_text(' ',strip=True),(lang,'tutorial step',guide['t'][0],rendered)
    for slug, (feature, variants) in EXAMPLES.items():
        example = variants[lang]
        page = BeautifulSoup((ROOT / prefix / slug / 'index.html').read_text(encoding='utf8'), 'html.parser')
        assert listing.select_one(f'a.art-card[href$="{slug}.html"] p').get_text(strip=True) == example.description, (lang,slug,'directory')
        assert page.title.get_text() == page.select_one('meta[property="og:title"]')['content'] == example.title + ' — OneSpace'
        schema = json.loads(page.main.select_one('script[type="application/ld+json"]').string)
        assert page.select_one('meta[name=description]')['content'] == page.select_one('meta[property="og:description"]')['content'] == schema['description'] == example.description
        heading = page.select_one('.article h2#worked-example')
        assert heading and heading.get_text() == page.select_one('.toc a[href="#worked-example"]').get_text() == example.heading
        assert tuple(item.get_text() for item in heading.find_next('ol').select('li')) == example.steps
        link = heading.find_next('a')
        assert link['href'] == f'/{prefix}{feature}/' and link.get_text() == example.link, (lang,slug,'feature')
    for guide in ALL_GUIDES:
        page=BeautifulSoup((ROOT/prefix/guide['slug']).read_text(encoding='utf8'),'html.parser')
        content=page.get_text(' ',strip=True)
        assert guide['title'][lang_idx] in content,(lang,guide['slug'],'title')
        assert guide['intro'][lang_idx] in content,(lang,guide['slug'],'intro')
        assert guide['how'][lang_idx] in content,(lang,guide['slug'],'how')
        for heading,tips in guide['sections']:
            assert heading[lang_idx] in content,(lang,guide['slug'],'heading')
            for tip in tips:
                assert tip[lang_idx] in content,(lang,guide['slug'],'tip')
        assert page.select_one('link[rel="canonical"]'),(lang,guide['slug'],'canonical')
        article_schemas=[json.loads(s.string) for s in page.select('script[type="application/ld+json"]')
                         if s.string and json.loads(s.string).get('@type')=='Article']
        assert len(article_schemas)==1,(lang,guide['slug'],'article structured data')
        schema=article_schemas[0]
        assert schema['inLanguage']==lang,(lang,guide['slug'],'article wrong language')
        assert schema['headline']==page.h1.get_text(' ',strip=True),(lang,guide['slug'],'article wrong headline')
        assert schema['mainEntityOfPage']=='https://onespace.live/'+prefix+guide['slug'].replace('.html','/'),(lang,guide['slug'],'canonical JSON-LD')
print(f'PASS: {EXPECTED_FAQ} FAQs, subscription disclosures, 30 step-by-step tutorials, 13 guides, all five locales.')
