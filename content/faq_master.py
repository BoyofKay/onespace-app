"""27 Nov 2026 (owner decision): ONE FAQ for the website and the app.

The source is content/faq/*.json (EN, AR, ES, FR, DE). The website FAQ page is
built from it here, and the app's lib/features/support/faq_content.dart is
generated from the same files (tools/faq/sync_faq.py in the app repository), so
the two can no longer drift apart.

Each answer is a list of blocks: ["p", text], ["steps", [texts]] or
["bullets", [texts]]. "where": both | web | app. "tutorial": true adds a link
to the step-by-step tutorials.
"""
import json
from pathlib import Path

LANGS = ('en', 'ar', 'es', 'fr', 'de')
ROOT = Path(__file__).resolve().parent / 'faq'
TUTORIAL_LINK = {
    'en': 'Step-by-step tutorial →', 'ar': 'الشرح خطوة بخطوة ←', 'es': 'Tutorial paso a paso →',
    'fr': 'Tutoriel pas à pas →', 'de': 'Schritt-für-Schritt-Anleitung →',
}


def groups():
    return [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ROOT.glob('*.json'))]


def web_groups():
    out = []
    for g in groups():
        items = [i for i in g['items'] if i.get('where', 'both') in ('both', 'web')]
        if items:
            out.append({**g, 'items': items})
    return out


def _texts(block):
    kind, value = block
    return [value] if kind == 'p' else list(value)


def app_payload():
    """Read-only FAQ feed for the app. Ship only the bilingual app entries."""
    def pair(text):
        return {lang: text[lang] for lang in ('en', 'ar')}

    out = []
    for group in groups():
        items = []
        for item in group['items']:
            if item.get('where', 'both') not in ('both', 'app'):
                continue
            blocks = []
            for block in item['a']:
                kind = block[0]
                if kind not in ('p', 'steps', 'bullets'):
                    raise ValueError(f'Unsupported FAQ block: {kind}')
                texts = [pair(t) for t in _texts(block)]
                blocks.append([kind, texts[0] if kind == 'p' else texts])
            items.append({**item, 'q': pair(item['q']), 'a': blocks})
        if items:
            out.append({'id': group['id'], 'title': pair(group['title']), 'items': items})
    return {'version': 1, 'groups': out}


def register_translations(glossary):
    """Adds ES/FR/DE for every FAQ text to the build glossary (keyed by English)."""
    def add(t):
        for lang in ('es', 'fr', 'de'):
            glossary.setdefault(lang, {})[t['en']] = t[lang]
    add(TUTORIAL_LINK)
    for g in groups():
        add(g['title'])
        for item in g['items']:
            add(item['q'])
            for block in item['a']:
                for t in _texts(block):
                    add(t)


def answer_html(item, T):
    """Answer as paragraphs, numbered steps and bullet points (no wall of text)."""
    html = ''
    for kind, value in item['a']:
        if kind == 'p':
            html += T(value['en'], value['ar'], 'p')
        else:
            tag = 'ol' if kind == 'steps' else 'ul'
            html += f'<{tag} class="faq-{kind}">' + ''.join(T(v['en'], v['ar'], 'li') for v in value) + f'</{tag}>'
    if item.get('tutorial'):
        html += f'<p class="faq-more"><a href="tutorials.html">{T(TUTORIAL_LINK["en"], TUTORIAL_LINK["ar"])}</a></p>'
    return html


def answer_plain(item):
    parts = []
    for block in item['a']:
        parts += [t['en'] for t in _texts(block)]
    return ' '.join(parts)
