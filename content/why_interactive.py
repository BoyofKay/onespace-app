"""Render the interactive comparison in each site's language after the shared shell."""
from html import escape
import json
import re

TOKEN = re.compile(r'{{(\w+)}}')
SLOT = re.compile(r'<div id="why-badges">(.*?)</div>', re.S)


def render_why(root, languages):
    content = root / 'content'
    template = (content / 'why.html.in').read_text(encoding='utf-8')
    copy = json.loads((content / 'why_copy.json').read_text(encoding='utf-8'))
    script = (root / 'assets' / 'why.js').read_text(encoding='utf-8')
    dynamic = sorted(set(re.findall(r"""\bW\(['"](\w+)['"]""", script)))
    for name, values in copy.items():
        if len(values) != len(languages) or not all(values):
            raise ValueError('Incomplete comparison copy for ' + name)
        if len({tuple(sorted(re.findall(r'{\w+}', v))) for v in values}) != 1:
            raise ValueError('Inconsistent placeholders for ' + name)
    for index, lang in enumerate(languages):
        prefix = '' if lang == 'en' else lang + '/'
        page = root / prefix / 'compare.html'
        source = page.read_text(encoding='utf-8')
        slot = SLOT.search(source)
        if not slot:
            raise ValueError('Missing store badges in ' + str(page))

        def translate(match):
            # The three display headlines allow only line breaks and emphasis.
            key = match[1]
            text = escape(copy[key][index])
            if key in ('question', 'matrix_title', 'slogan'):
                for tag in ('<br>', '<em>', '</em>'):
                    text = text.replace(escape(tag), tag)
            return text

        strings = {key: copy[key][index] for key in dynamic}
        messages = json.dumps(strings, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
        body = TOKEN.sub(translate, template).replace('%%root%%', '/' + prefix)
        body = body.replace('%%messages%%', messages).replace('%%badges%%', slot[1])
        page.write_text(source[:slot.start()] + body + source[slot.end():], encoding='utf-8')
