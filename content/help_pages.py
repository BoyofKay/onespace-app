"""Add the shared OneSpace frame without rewriting localized forms or policy text."""
from html import escape

from bs4 import BeautifulSoup


# Central illustration, then two smaller app icons in orbit around it.
ART = {
    'support': ('orbit/wave', 'message', 'airmail'),
    'privacy': ('space/privacy', 'lock', 'profile'),
    'terms': ('space/notes', 'tick', 'documents'),
    'delete-account': ('space/profile', 'settings', 'lock'),
}

HEAD = """<link rel="stylesheet" href="/assets/orbit.css">
<link rel="stylesheet" href="/assets/learn.css">
<link rel="stylesheet" href="/assets/help.css">
<script defer src="/assets/orbit.js"></script>
"""


def _render_page(source, slug, download):
    # Keep original bytes for the lead, revisions, legal text, form and deep links.
    before, main = source.split('<main ', 1)
    attrs, main = main.split('>', 1)
    main, after = main.split('</main>', 1)
    hero, body = main.split('</section>', 1)
    if 'class="page-hero"' not in hero or 'id="get-the-app"' in main:
        raise ValueError('Unexpected help page layout: ' + slug)
    if slug == 'support':
        title = BeautifulSoup(body, 'html.parser').select_one('form[data-form="support"] h2')
        label = escape(title.get_text(' ', strip=True))
        hero = hero.rstrip().removesuffix('</div>') + (
            f'<a class="ob-download" href="#contact">{label}<span aria-hidden="true">↓</span></a></div>'
        )

    central, first, second = ART[slug]
    visual = f"""<div class="help-art" aria-hidden="true">
      <img class="help-feature" src="/assets/{central}.webp" alt="" fetchpriority="high">
      <img class="help-satellite" src="/assets/space/{first}.webp" alt="">
      <img class="help-satellite" src="/assets/space/{second}.webp" alt="">
    </div>"""
    before = before.replace('</head>', HEAD + '</head>', 1)
    return f"""{before}<main {attrs}>
<div class="help-page help-{slug}">
  <div class="ob-frame"><div class="ob-main">
    <div class="help-hero">{hero}</section>{visual}</div>
  </div></div>
  <div class="help-body">{body}</div>
</div>
{download}
</main>{after}"""


def render_help(root, languages):
    from learn_pages import download_block

    for lang in languages:
        prefix = '' if lang == 'en' else lang + '/'
        download = download_block(root, prefix)
        for slug in ART:
            page = root / prefix / (slug + '.html')
            source = page.read_text(encoding='utf-8')
            page.write_text(_render_page(source, slug, download), encoding='utf-8')
