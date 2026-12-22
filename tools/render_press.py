#!/usr/bin/env python3
"""Render the marketing images in assets/press/ (needs Playwright + Chrome).
    python3 tools/render_press.py
"""
import asyncio, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

CSS = (ROOT / 'assets' / 'os.css').read_text()
MARK = (ROOT / 'assets' / 'mark.svg').as_uri()


# Brand fonts bundled in tools/fonts (SIL Open Font License), so images never fall back to a default serif.
FONT_DIR = Path(__file__).resolve().parent / 'fonts'
FONTS = ''.join(f"@font-face{{font-family:'Plus Jakarta Sans';font-weight:{w};src:url('{(FONT_DIR / f'plus-jakarta-sans-latin-{w}-normal.woff2').as_uri()}') format('woff2')}}" for w in (400, 500, 600, 700, 800)) + \
    ''.join(f"@font-face{{font-family:'IBM Plex Sans Arabic';font-weight:{w};src:url('{(FONT_DIR / f'ibm-plex-sans-arabic-arabic-{w}-normal.woff2').as_uri()}') format('woff2')}}" for w in (400, 600, 700))


def doc(w, h, inner, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><base href="{ROOT.as_uri()}/">
<style>{FONTS}{CSS} body{{font-family:'Plus Jakarta Sans','IBM Plex Sans Arabic',sans-serif}} body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:{bg}}} .phone::before{{}} .card-x{{position:absolute;inset:0}}</style>
</head><body><div class="card-x">{inner}</div></body></html>'''


def brand(size=30, color='#14213D'):
    return f'<div style="display:flex;align-items:center;gap:12px;font-weight:800;font-size:{size}px;color:{color};letter-spacing:-.02em"><img src="assets/mark.svg" style="width:{size*1.3}px">OneSpace</div>'


HERO_BG = 'radial-gradient(700px 500px at 85% 15%, rgba(232,116,90,.25), transparent 70%), radial-gradient(600px 500px at 5% 95%, rgba(31,110,120,.18), transparent 70%), #FFF8F3'

def real_device(name, lang, width, extra=''):
    src = (ROOT / 'assets' / 'app' / lang / f'{name}.webp')
    if not src.exists():
        src = ROOT / 'assets' / 'app' / 'en' / f'{name}.webp'
    media = f'<img src="{src.as_uri()}" loading="eager">'
    if name == 'today':
        media = build.branded_capture(media, lang)
    return f'<div class="device" style="width:{width}px;{extra}">{media}</div>'


STORE = [  # (screen, English caption, Arabic caption, background)
    ('today', build.TAGLINE, build._nov_ar(build.TAGLINE), '#FFF1EA'),
    ('counters', 'Count the days that matter', 'عدّا الأيام المهمة', '#F0EBFB'),
    ('activity', 'Decide together, calmly', 'قرّرا معًا بهدوء', '#E6F3F3'),
    ('trip', 'Every trip, planned for two', 'كل رحلة مُخطط لها لشخصين', '#FFF4DC'),
    ('letters', 'Letters that wait for the right day', 'رسائل تنتظر اليوم المناسب', '#FCE7EE'),
    ('places_map', 'Your places on your own map', 'أماكنكما على خريطتكما', '#E5F2E7'),
]


def store_images():
    out = {}
    for lang in ('en', 'ar'):
        for i, (shot, en, ar, bg) in enumerate(STORE, 1):
            cap = ar if lang == 'ar' else en
            d = 'rtl' if lang == 'ar' else 'ltr'
            out[f'store-{lang}-{i}.png'] = (1080, 1920, bg, f'''<div dir="{d}" style="position:absolute;inset:0;font-family:{"'IBM Plex Sans Arabic','Plus Jakarta Sans',sans-serif" if lang == 'ar' else "'Plus Jakarta Sans',sans-serif"}">
              <div style="position:absolute;top:110px;left:80px;right:80px;text-align:center">{brand(40)}
                <h1 style="font-size:{82 if lang == 'en' else 76}px;line-height:1.15;margin:46px 0 0;letter-spacing:{'-.03em' if lang == 'en' else '0'}">{cap}</h1></div>
              <div style="position:absolute;left:50%;top:560px;transform:translateX(-50%)">{real_device(shot, lang, 640)}</div></div>''')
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
        accent = '#FFAB8B' if dark else '#C64933'
        return f'''<div style="font:800 {size}px/{1.35 if ar else 1.14} {font},sans-serif;letter-spacing:{'0' if ar else '-.04em'};margin:30px 0 26px">
          {first}.<br><span style="color:{accent}">{second}</span></div>'''

    def copy(width, size):
        return f'<div style="font:500 {size}px/1.55 {font},sans-serif;max-width:{width}px">{body}</div>'

    def phone(name, width, offset, top):
        return f'<div style="position:absolute;{other}:{offset}px;top:{top}px">{real_device(name, lang, width)}</div>'

    layout = {
        'og-image': (1200, 630, HERO_BG, f'''
            <div {attr} style="position:absolute;top:72px;{side}:68px;width:570px">{brand(34)}
                {headline(72)}{copy(536, 28)}</div>
            {phone('counters', 210, 325, 145)}{phone('today', 263, 48, 50)}'''),
        'social-square': (1080, 1080, HERO_BG, f'''
            <div {attr} style="position:absolute;top:154px;{side}:70px;width:535px">{brand(42)}
                <div style="height:56px"></div>{headline(78)}{copy(470, 33)}
                <div style="font-weight:700;color:#1F6E78;font-size:30px;margin-top:80px">onespace.live</div></div>
            {phone('today', 390, 56, 113)}'''),
        'social-story': (1080, 1920, HERO_BG, f'''
            <div {attr} style="position:absolute;top:128px;left:78px;right:78px;text-align:center">
                <div style="display:flex;justify-content:center">{brand(46)}</div>
                {headline(100)}<div style="display:flex;justify-content:center">{copy(840, 39)}</div></div>
            {phone('today', 558, 261, 730)}'''),
        'store-feature': (1024, 500, '#14213D', f'''
            <div {attr} style="position:absolute;top:64px;{side}:58px;width:530px;color:#fff">{brand(30, '#fff')}
                {headline(58, True)}{copy(442, 23)}</div>
            {phone('activity', 184, 277, 113)}{phone('today', 225, 42, 44)}'''),
    }
    return {f'{name}{suffix}.png': spec for name, spec in layout.items()}


IMAGES = {**store_images(), **campaign_images('en'), **campaign_images('ar')}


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
            await pg.screenshot(path=str(ROOT / 'assets' / 'press' / name))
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
