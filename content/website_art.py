"""Use app artwork in the website's decorative slots after localization.

Read positions from the rendered HTML instead of serializing a new DOM. This
keeps translations, entities, attributes, inline scripts and whitespace intact.
"""
from html.parser import HTMLParser
import re


# The same pictogram can be a feature, an article subject or a small UI action.
# Select the asset by slot instead of matching the adjacent translated words.
_FEATURES = {
    '📲': 'inbox', '🧭': 'activities', '✈': 'trips', '🎁': 'occasions',
    '🎬': 'experiences', '📸': 'memories', '🏠': 'tasks', '🌍': 'apart',
    '⏳': 'counters', '♡': 'love',
}
_GUIDES = {
    '🌍': 'apart', '🏡': 'together', '📲': 'inbox', '💍': 'counters',
    '✈': 'trips', '🌅': 'morning', '💬': 'checkin', '🎉': 'occasions',
    '🧺': 'tasks', '🛋': 'compare', '🍿': 'filmnight', '🎁': 'budget',
    '📖': 'scrapbook',
}
_TABS = {'📅': 'tab-today', '🧭': 'tab-plan', '♡': 'tab-connect', '🔖': 'tab-library'}
_MOODS = {'😞': 'very-low', '😕': 'low', '😐': 'low', '🙂': 'okay', '😊': 'good', '🤩': 'great'}
_ICONS = {
    **_FEATURES,
    **_MOODS,
    '📅': 'event', '🔖': 'tab-library', '⌕': 'search', '🔎': 'search',
    '🌐': 'globe', '🌙': 'night', '☀': 'weather', '🌧': 'weather', '＋': 'plus',
    '🕰': 'time', '⌛': 'time', '⏰': 'reminders', '🔔': 'bell',
    '☑': 'tasks', '✅': 'tick', '🗓': 'event', '📌': 'counters', '🧺': 'tasks',
    '⚖': 'compare', '🛋': 'compare', '📜': 'timeline', '🧩': 'activities',
    '💡': 'activities', '🚀': 'plane', '🧪': 'settings', '🔁': 'calendar',
    '📍': 'places', '🏖': 'places', '🗼': 'places', '🏔': 'places', '🗺': 'itinerary',
    '🛫': 'flight', '🛬': 'flight', '🏨': 'booking', '🧳': 'checklist',
    '🛂': 'documents', '🔌': 'checklist', '📄': 'folder', '🚚': 'market',
    '🛍': 'market', '🛒': 'market', '💰': 'budget', '🧮': 'budget', '🧾': 'budget',
    '🎂': 'occasions', '💍': 'counters', '💐': 'flower', '🎉': 'occasions',
    '🖼': 'memories', '📷': 'selfie', '🤳': 'selfie', '🌅': 'photo', '🏷': 'photo',
    '📒': 'scrapbook', '📝': 'notes', '✎': 'notes', '✍': 'message',
    '🏡': 'together', '👥': 'together', '👤': 'profile', '🙋': 'profile',
    '📇': 'contacts', '🦷': 'contacts', '🏊': 'contacts', '🔧': 'settings',
    '📞': 'call', '📥': 'inbox', '🔗': 'reply', '🎙': 'voice', '💬': 'message',
    '🔑': 'lock', '🔒': 'privacy', '🗑': 'privacy', '❓': 'support',
    '🕊': 'plane', '✉': 'airmail', '📮': 'sealed', '💌': 'letters',
    '🌤': 'checkin', '♥': 'heart', '❤': 'heart', '💞': 'invite', '💗': 'love',
    '💖': 'gestures', '🤗': 'hug', '🤍': 'hug', '💋': 'kiss', '🫶': 'gestures',
    '🍀': 'flower', '🏅': 'medal', '☕': 'morning', '✦': 'heart',
    '😄': 'great', '🙂': 'good', '😊': 'good', '🎞': 'filmnight', '📺': 'tv',
    '🎵': 'jazz', '🎮': 'game', '📖': 'book', '⭐': 'medal', '✨': 'experiences',
    '🍿': 'filmnight', '▶': 'tv',
}
ART_NAMES = frozenset((*_ICONS.values(), *_GUIDES.values(), *_TABS.values(), *_MOODS.values(),
                       'decision', 'letter', 'feelings'))

# Sizes are intrinsic fallbacks. The site styles each container independently.
_SIZES = {
    'cover': 96, 'vi': 42, 'ico': 42, 'ol-ico': 34, 'ri': 20, 'chip': 21,
    'tip': 26, 'e': 26, 'faq-group': 32, 'pin': 20, 'bell': 20, 'seal': 22,
    'gesture-illustration-icon': 64, 'floaty': 28, 'sub': 15, 'fab': 15,
}
_VOID = frozenset('area base br col embed hr img input link meta param source track wbr'.split())
_SKIP = frozenset('head script style svg math pre code textarea title option noscript'.split())
_KEEP = frozenset('msg bubble rt footer-social-item review-brand-icon mega-section qa-art'.split())
_SYMBOL = re.compile(r'^(\s*)(\S)[\ufe0e\ufe0f]?(?=\s|$)')


def _slot(symbol, tag, classes, attrs, context):
    name = _ICONS[symbol]
    if 'cover' in classes or ('page-hero' in context and 'narrow' in context and tag == 'div'
                              and 'cf-state' not in context):
        return _GUIDES.get(symbol, name), 96 if 'cover' in classes else 72
    if 'vi' in classes:
        return name, 42
    if 'nav-b' in context or 'step' in context or ('chip' in classes and (attrs.get('href') or '').startswith('#')):
        return _TABS.get(symbol, name), 18 if 'nav-b' in context else 22
    if 'faces' in context or 'journal-illustration-moods' in context:
        return _MOODS.get(symbol, name), 30
    if 'os-intl-languages' in context or 'smart-search-box' in context:
        return name, 19
    if 'cf-state' in context:
        return ('time' if symbol == '⏳' else name), 56
    if 'seg' in context or 'lang-pair' in context or 'gesture-history-row' in context:
        return name, 24
    if 'journal-illustration-head' in context or 'city' in context or 'clocks' in context:
        return name, 18
    if 'qa' in context or 'tiles' in context:
        return {'💌': 'letter', '🌤': 'feelings', '☀': 'morning', '🔎': 'activities'}.get(symbol, name), 26
    if 'pc' in context:
        name = {'✅': 'decision', '📄': 'documents', '☀': 'morning', '✈': 'flight',
                '💞': 'together', '🔒': 'lock', '📲': 'contacts'}.get(symbol, name)
        if tag == 'div' and symbol in ('🙂', '😄', '🌅'):
            return name, 46
        return name, 16 if 'chip' in classes or 'sub' in classes else 20
    if 'ico' in classes:
        name = {'👤': 'contacts', '🌍': 'calendar', '🌙': 'globe', '🤍': 'love',
                '🧳': 'trips', '🧭': 'compare', '🎞': 'experiences'}.get(symbol, name)
    if 'pin' in classes and symbol == '🧭':
        name = 'places'
    for cls in classes:
        if cls in _SIZES:
            return name, _SIZES[cls]
    if 'page-hero' in context and tag == 'div':
        return name, 68
    return None


class _ArtParser(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.lines = [0, *(m.end() for m in re.finditer('\n', html))]
        self.stack = []
        self.edits = []

    def handle_starttag(self, tag, attrs):
        if tag in _VOID:
            return
        attrs = dict(attrs)
        classes = (attrs.get('class') or '').split()
        self.stack.append((tag, classes, attrs))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, text):
        match = _SYMBOL.match(text)
        if not match or match[2] not in _ICONS or not self.stack:
            return
        if any(tag in _SKIP or 'data-i18n' in attrs for tag, _, attrs in self.stack):
            return
        context = {cls for _, classes, _ in self.stack for cls in classes}
        if context & _KEEP:
            return
        slot = _slot(match[2], *self.stack[-1], context=context)
        if slot is None:
            return
        name, size = slot
        line, col = self.getpos()
        pos = self.lines[line - 1] + col
        image = (f'<img class="qa-art" aria-hidden="true" alt="" src="/assets/space/{name}.webp" '
                 f'width="{size}" height="{size}" loading="lazy" decoding="async">')
        self.edits.append((pos + match.start(2), pos + match.end(), image))


def replace_ui_icons(html):
    """Replace only leading UI pictograms, including their variation selector."""
    parser = _ArtParser(html)
    parser.feed(html)
    parser.close()
    out, start = [], 0
    for left, right, replacement in parser.edits:
        out.extend((html[start:left], replacement))
        start = right
    out.append(html[start:])
    return ''.join(out)
