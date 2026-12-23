#!/usr/bin/env python3
"""Render the marketing images in assets/press/ (needs Playwright + Chrome).
    python3 tools/render_press.py [file ...]
The share-*.jpg link previews repeat the page heroes, so run build.py first.
"""
import asyncio, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

CSS = (ROOT / 'assets' / 'os.css').read_text()


# Brand fonts bundled in tools/fonts (SIL Open Font License), so images never fall back to a default serif.
FONT_DIR = Path(__file__).resolve().parent / 'fonts'
FONTS = ''.join(f"@font-face{{font-family:'Plus Jakarta Sans';font-weight:{w};src:url('{(FONT_DIR / f'plus-jakarta-sans-latin-{w}-normal.woff2').as_uri()}') format('woff2')}}" for w in (400, 500, 600, 700, 800)) + \
    ''.join(f"@font-face{{font-family:'IBM Plex Sans Arabic';font-weight:{w};src:url('{(FONT_DIR / f'ibm-plex-sans-arabic-arabic-{w}-normal.woff2').as_uri()}') format('woff2')}}" for w in (400, 600, 700)) + \
    f"@font-face{{font-family:Inter;font-weight:400 800;src:url('{(FONT_DIR / 'inter-latin-variable-normal.woff2').as_uri()}') format('woff2')}}"


def doc(w, h, inner, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><base href="{ROOT.as_uri()}/">
<style>{FONTS}{CSS}
body{{font-family:'Plus Jakarta Sans','IBM Plex Sans Arabic',sans-serif;color:#111932;margin:0;width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}
.card-x{{position:absolute;inset:0}}
.card-x .device{{aspect-ratio:auto;padding:var(--bezel);border-radius:calc(var(--bezel)*5);max-width:none}}
.card-x .device::after{{display:none}}
.card-x .device img{{height:auto;border-radius:calc(var(--bezel)*4)}}
</style>
</head><body><div class="card-x">{inner}</div></body></html>'''


def brand(size=30, color='#111932'):
    # Match the app's LTR lockup even on the Arabic artwork.
    return f'<div dir="ltr" style="display:inline-flex;align-items:center;gap:.29em;font:700 {size}px/1.15 \'Plus Jakarta Sans\',sans-serif;color:{color};letter-spacing:-.06em"><img src="assets/mark.svg" style="width:1.45em;height:1.45em">OneSpace</div>'


HERO_BG = 'radial-gradient(65% 65% at 95% 7%, #FFD9AC, transparent 75%), radial-gradient(65% 70% at 8% 96%, #D2E2FF, transparent 76%), #F7F9FF'

def real_device(name, lang, width):
    # Use complete captures without legacy navigation, branding overlays or fallback languages.
    src = ROOT / 'assets' / 'app' / lang / f'{name}.webp'
    if not src.is_file():
        raise FileNotFoundError(src)
    media = f'<img src="{src.as_uri()}" loading="eager">'
    return f'<div class="device" style="width:{width}px;--bezel:{round(width * .024)}px">{media}</div>'


STORE = [  # (screen, English caption, Arabic caption, background)
    ('calendar', build.TAGLINE, build._nov_ar(build.TAGLINE), HERO_BG),
    ('counters', 'Count down to a day that matters', 'تابع العد التنازلي ليوم يهمّك', '#FFF1DD'),
    ('activity', 'Compare your options side by side', 'قارن خياراتك جنبًا إلى جنب', '#E7EFFF'),
    ('trip', 'Keep every trip detail in one place', 'اجمع تفاصيل رحلتك في مكان واحد', '#FFF1DD'),
    ('letters', 'Letters that wait for the right day', 'رسائل تنتظر اليوم المناسب', '#E7EFFF'),
    ('places_map', 'See your places on one map', 'شاهد أماكنك على خريطة واحدة', '#FFF1DD'),
]


def store_images():
    out = {}
    for lang in ('en', 'ar'):
        for i, (shot, en, ar, bg) in enumerate(STORE, 1):
            cap = ar if lang == 'ar' else en
            d = 'rtl' if lang == 'ar' else 'ltr'
            out[f'store-{lang}-{i}.png'] = (1080, 1920, bg, f'''<div dir="{d}" style="position:absolute;inset:0;font-family:{"'IBM Plex Sans Arabic','Plus Jakarta Sans',sans-serif" if lang == 'ar' else "'Plus Jakarta Sans',sans-serif"}">
              <div style="position:absolute;top:84px;left:80px;right:80px;text-align:center">{brand(40)}
                <h1 style="color:#155BF5;font-size:{80 if lang == 'en' else 76}px;line-height:{1.15 if lang == 'en' else 1.38};margin:44px 0 0;letter-spacing:{'-.03em' if lang == 'en' else '0'};text-wrap:balance">{cap}</h1></div>
              <div style="position:absolute;left:50%;top:480px;transform:translateX(-50%)">{real_device(shot, lang, 630)}</div></div>''')
    return out



def campaign_images(lang):
    ar = lang == 'ar'
    suffix = '-ar' if ar else ''
    first, second = (build._nov_ar(build.TAGLINE) if ar else build.TAGLINE).split('. ', 1)
    body = ('نظّم يومك، وقارن خياراتك، واحفظ ذكرياتك بمفردك أو مع شريكك.'
            if ar else 'Plan your day, compare options and keep memories, on your own or with a partner.')
    attr = f'lang="{lang}" dir="{"rtl" if ar else "ltr"}"'
    side, other = ('right', 'left') if ar else ('left', 'right')
    font = "'IBM Plex Sans Arabic'" if ar else "'Plus Jakarta Sans'"

    def headline(size, dark=False):
        accent = '#FF9B34' if dark else '#155BF5'
        return f'''<div style="font:800 {size}px/{1.35 if ar else 1.14} {font},sans-serif;letter-spacing:{'0' if ar else '-.04em'};margin:30px 0 26px">
          {first}.<br><span style="color:{accent}">{second}</span></div>'''

    def copy(width, size):
        return f'<div style="font:500 {size}px/1.55 {font},sans-serif;max-width:{width}px;text-wrap:balance">{body}</div>'

    def phone(name, width, offset, top):
        return f'<div style="position:absolute;{other}:{offset}px;top:{top}px">{real_device(name, lang, width)}</div>'

    layout = {
        'social-square': (1080, 1080, HERO_BG, f'''
            <div {attr} style="position:absolute;top:154px;{side}:70px;width:535px">{brand(42)}
                <div style="height:56px"></div>{headline(78)}{copy(470, 33)}
                <div style="font-weight:700;color:#155BF5;font-size:30px;margin-top:80px">onespace.live</div></div>
            {phone('calendar', 390, 56, 113)}'''),
        'social-story': (1080, 1920, HERO_BG, f'''
            <div {attr} style="position:absolute;top:128px;left:78px;right:78px;text-align:center">
                <div style="display:flex;justify-content:center">{brand(46)}</div>
                {headline(100)}<div style="display:flex;justify-content:center">{copy(840, 39)}</div></div>
            {phone('calendar', 500, 290, 730)}'''),
        'store-feature': (1024, 500, '#111932', f'''
            <div {attr} style="position:absolute;top:64px;{side}:58px;width:480px;color:#fff">{brand(30, '#fff')}
                {headline(58, True)}{copy(442, 23)}</div>
            {phone('activity', 176, 277, 94)}{phone('calendar', 210, 42, 24)}'''),
    }
    return {f'{name}{suffix}.png': spec for name, spec in layout.items()}


def share_images():
    """Link previews for chat and social apps: the homepage hero in every site language."""
    from bs4 import BeautifulSoup
    out = {}
    for lang in build.LANGS:
        page = ROOT / ('' if lang == 'en' else lang) / 'index.html'
        copy = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser').select_one('.ob-copy')
        first, second = (el.get_text(strip=True) for el in copy.select('h1 span'))
        body = copy.p.get_text(' ', strip=True)
        ar = lang == 'ar'
        side, other = ('right', 'left') if ar else ('left', 'right')
        font = "'IBM Plex Sans Arabic'" if ar else 'Inter'
        size = 84 if len(second) < 13 else 74
        out[f'share-{lang}.jpg'] = (1200, 630, '#050912', f'''
            <div lang="{lang}" dir="{'rtl' if ar else 'ltr'}" style="position:absolute;inset:0;color:#fff;background:radial-gradient(60% 88% at {'14%' if ar else '86%'} 66%,#0c1f4d 0%,rgba(4,16,43,0) 83%)">
              <img src="assets/orbit/orbit.webp" style="position:absolute;width:630px;max-width:none;{other}:-34px;top:34px{';transform:scaleX(-1)' if ar else ''}">
              <div style="position:absolute;top:58px;{side}:64px;width:540px">
                <div dir="ltr" style="display:inline-flex;align-items:center;gap:14px;font:800 38px/1 Inter,sans-serif;letter-spacing:-.05em"><img src="assets/mark.svg" style="width:56px;height:56px">OneSpace</div>
                <div style="font:{700 if ar else 800} {size}px/{1.25 if ar else 1.04} {font},sans-serif;letter-spacing:{'0' if ar else '-.052em'};margin:{44 if ar else 62}px 0 28px;white-space:nowrap">{first}<br>{second.rstrip('.')}<span style="color:#ff9b34">.</span></div>
                <div style="font:400 25px/1.5 {font},sans-serif;color:#c3ccde;max-width:470px;text-wrap:pretty">{body}</div></div></div>''')
    return out


PHOTO_CSS = """<style>
.shot{position:absolute;background:#fff;padding:13px 13px 46px;border-radius:5px;box-shadow:0 22px 48px #1119322e}
.shot div{width:100%;height:100%;background-size:cover}
.fit{position:absolute;top:172px;width:var(--w);max-height:385px;letter-spacing:-.05em;line-height:1.04;margin:0}
[dir=rtl] .fit{letter-spacing:0;line-height:1.28}
.fit span{color:var(--accent)}
.fit.lines{white-space:nowrap}
</style>"""
# Shrink a long translated headline until it fits its column.
FIT = """<script>document.fonts.ready.then(()=>{const h=document.querySelector('.fit');let s=94;
do h.style.fontSize=s+'px';while((h.scrollWidth>h.clientWidth+1||h.offsetHeight>330)&&--s>40)})</script>"""


def page_share_images():
    """Link previews for the pages in SHARE_PAGES: each page's own headline and artwork."""
    from bs4 import BeautifulSoup
    out = {}
    tints = {'living-together': '#FFF3E9', 'long-distance': '#EDF1FF', 'on-my-own': '#E6F8F3'}
    for slug in build.SHARE_PAGES:
        for lang in build.LANGS:
            page = ROOT / ('' if lang == 'en' else lang) / f'{slug}.html'
            soup = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser')
            ar = lang == 'ar'
            side, other = ('right', 'left') if ar else ('left', 'right')
            flip = 'transform:scaleX(-1);' if ar else ''
            font = "'IBM Plex Sans Arabic'" if ar else 'Inter'
            headline = soup.h1.decode_contents()

            def art(src, width, offset, top, css=flip):
                return f'<img src="{src}" style="position:absolute;width:{width}px;max-width:none;{other}:{offset}px;top:{top}px;{css}">'

            def shot(src, w, h, offset, top, tilt, pos='center', size='cover'):
                return (f'<div class="shot" style="width:{w}px;height:{h}px;{other}:{offset}px;top:{top}px;transform:rotate({-tilt if ar else tilt}deg)">'
                        f'<div style="background:url({src}) {pos}/{size}"></div></div>')

            def phone(name, width, offset, top, tilt):
                src = (ROOT / 'assets/app/en/home' / f'{name}.webp').as_uri()
                return (f'<div class="device" style="position:absolute;{other}:{offset}px;top:{top}px;width:{width}px;--bezel:{round(width * .024)}px;'
                        f'transform:rotate({-tilt if ar else tilt}deg)"><img src="{src}" loading="eager"></div>')

            dark = slug not in tints
            if dark:
                bg = f"radial-gradient(60% 88% at {'14%' if ar else '86%'} 66%,#0c1f4d 0%,rgba(4,16,43,0) 83%),#050912"
                ink, accent = '#fff', '#7FB0FF'
            else:
                bg, ink, accent = tints[slug], '#111932', '#155BF5'
            if slug == 'features':
                tagline = (build._nov_ar(build.TAGLINE) if ar else build.TAGLINE).split('. ', 1)
                headline = f'{tagline[0]}.<br><span>{tagline[1]}</span>'
                label = ' · '.join(a.get_text(strip=True) for a in soup.select('.switcher a'))
                scene = phone('library', 232, 262, 74, -5) + phone('connect', 232, 38, 112, 5) + art('assets/orbit/wave.webp', 240, 352, 380)
            elif slug == 'trips':
                scene = art('assets/orbit/plan.webp', 590, 10, 30)
            elif slug == 'memories':
                scene = phone('scrapbook', 262, 44, 76, 5) + art('assets/orbit/library.webp', 430, 214, 190)
            elif slug == 'living-together':
                scene = shot('assets/orbit/together.webp', 520, 385, 46, 70, 4) + art('assets/orbit/wave.webp', 250, 420, 350)
            elif slug == 'long-distance':
                scene = (shot('assets/orbit/two-cities.webp', 258, 366, 316, 58, -7, '0 50%', '200% auto')
                         + shot('assets/orbit/two-cities.webp', 258, 366, 40, 140, 7, '100% 50%', '200% auto')
                         + art('assets/orbit/connect.webp', 236, 470, 376))
            else:
                scene = shot('assets/orbit/solo.webp', 520, 385, 46, 70, 4) + art('assets/orbit/library.webp', 250, 420, 356)
            if dark and slug != 'features':
                label = soup.select_one('.lk-kicker').find(string=True, recursive=False).strip()
            elif not dark:
                label = soup.select_one('.choose [aria-current]').get_text(strip=True)
            out[f'share-{slug}-{lang}.jpg'] = (1200, 630, '#fff', f'''{PHOTO_CSS}
                <div lang="{lang}" dir="{'rtl' if ar else 'ltr'}" style="position:absolute;inset:0;overflow:hidden;color:{ink};--accent:{accent};--w:{510 if dark else 520}px;background:{bg}">{scene}
                  <div dir="ltr" style="position:absolute;top:58px;{side}:64px;display:inline-flex;align-items:center;gap:14px;font:800 38px/1 Inter,sans-serif;letter-spacing:-.05em"><img src="assets/mark.svg" style="width:56px;height:56px">OneSpace</div>
                  <h1 class="fit{' lines' if '<br' in headline else ''}" style="{side}:64px;font-family:{font},sans-serif;font-weight:{700 if ar else 800};color:{ink}">{headline}</h1>
                  <div style="position:absolute;bottom:56px;{side}:64px;font:600 {22 if slug == 'features' else 27}px/1.3 {font},sans-serif;color:{'#c3ccde' if dark else '#46506a'}"><span style="color:#ff9b34">✦</span>&nbsp; {label}</div></div>{FIT}''')
    return out


IMAGES = {**share_images(), **page_share_images(), **store_images(), **campaign_images('en'), **campaign_images('ar')}


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
        for name, (w, h, bg, inner) in IMAGES.items():
            if len(sys.argv) > 1 and name not in sys.argv[1:]:
                continue
            pg = await b.new_page(viewport={'width': w, 'height': h})
            tmp = ROOT / '_press_tmp.html'
            tmp.write_text(doc(w, h, inner, bg), encoding='utf-8')
            await pg.goto(tmp.as_uri(), wait_until='networkidle')
            await pg.evaluate('document.fonts.ready')
            tmp.unlink()
            assert await pg.evaluate('Array.from(document.images).every(im => im.complete && im.naturalWidth)'), name
            opts = {'type': 'jpeg', 'quality': 88} if name.endswith('.jpg') else {}
            await pg.screenshot(path=str(ROOT / 'assets' / 'press' / name), **opts)
            await pg.close()
        await b.close()
    previews()
    print('rendered', sys.argv[1:] or list(IMAGES))


def previews():
    """Light WebP copies for showing on the Share kit page; the full PNGs stay the downloads."""
    from PIL import Image
    out = ROOT / 'assets' / 'press' / 'preview'
    out.mkdir(exist_ok=True)
    for png in sorted((ROOT / 'assets' / 'press').glob('*.png')):
        if len(sys.argv) > 1 and png.name not in sys.argv[1:]:
            continue
        im = Image.open(png).convert('RGB')
        im.thumbnail((720, 720 if 'story' not in png.name else 1280))
        im.save(out / (png.stem + '.webp'), 'WEBP', quality=82, method=6)


if __name__ == '__main__':
    asyncio.run(main())
