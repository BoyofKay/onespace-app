"""OneSpace static-site smoke checks — no external dependencies."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["index.html", "compare.html", "smart-sharing.html", "decide-together.html", "trips.html", "occasions.html", "watchlists.html", "memories.html", "everyday.html", "features.html", "connect-care.html", "long-distance.html", "living-together.html",
         "tutorials.html", "whats-new.html", "faq.html",
         "support.html", "guides.html", "guide-long-distance-ideas.html", "guide-mental-load.html", "guide-anniversary-planning.html", "privacy.html", "terms.html", "delete-account.html", "404.html"]
import sys
sys.path.insert(0, str(ROOT / "content"))
from guide_additions_1 import GUIDE_ADDITIONS_1
from guide_additions_2 import GUIDE_ADDITIONS_2
PAGES += [g["slug"] for g in GUIDE_ADDITIONS_1 + GUIDE_ADDITIONS_2]
PAGES += ["ar/" + p for p in PAGES if p != "404.html"]  # server-rendered Arabic twins
EN_PAGES = [p for p in PAGES if not p.startswith("ar/") and p != "404.html"]
PAGES += [f"{lang}/{p}" for lang in ("es", "fr", "de") for p in EN_PAGES]  # full site mirrors
REDIRECTS = ["v4.html", "v4-tutorial.html"]
# Claims the app does not make (D1: automatic gestures retired; D55: voice hidden) and private data.
PLAY_URL = "https://play.google.com/store/apps/details?id=live.onespace.app"
APP_STORE_URL = "https://apps.apple.com/app/id6848156579"
FORBIDDEN = ["automatically at the right moment", "Automatic gestures", "voice command", "Kandice", "ph.ahmed"]

FACEBOOK_URL = "https://www.facebook.com/OneSpaceLive/"
YOUTUBE_URL = "https://www.youtube.com/channel/UCV_cery1tiH5wZbQoBHGyRQ"
SOCIAL_LABELS = {
    "en": ("OneSpace on Facebook", "OneSpace on YouTube"),
    "ar": ("صفحة OneSpace على فيسبوك", "قناة OneSpace على يوتيوب"),
    "es": ("OneSpace en Facebook", "OneSpace en YouTube"),
    "fr": ("OneSpace sur Facebook", "OneSpace sur YouTube"),
    "de": ("OneSpace auf Facebook", "OneSpace auf YouTube"),
}


class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.social_items = []
        self.ids = set()
        self.h1 = 0
        self.main = 0
        self.meta_description = False
        self.ui = {k: 0 for k in ('img','video','source','picture','form','theme','views','view','track','share')}

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "footer-social-item" in values.get("class", "").split():
            self.social_items.append((tag, values))
        if tag in self.ui:
            self.ui[tag] += 1
        for marker, attr in (('theme','data-theme-pick'),('views','data-views'),
                             ('view','data-view'),('track','data-track'),('share','data-share')):
            if attr in values:
                self.ui[marker] += 1
        if tag == "h1":
            self.h1 += 1
        if tag == "main":
            self.main += 1
        if tag == "meta" and values.get("name") == "description":
            self.meta_description = True
        if "id" in values:
            if values["id"] in self.ids:
                raise AssertionError(f"Duplicate id {values['id']}")
            self.ids.add(values["id"])
        if tag in ("a", "img", "script", "link"):
            ref = values.get("href") or values.get("src")
            if ref:
                self.refs.append((tag, ref))
        if tag == "img" and "alt" not in values:
            raise AssertionError("Image without alt text")
        if tag == "img" and "/snip/" in values.get("src", ""):
            # The importer saves lossy VP8 WebP crops. Keep the reserved
            # geometry accurate on the first scroll to #get-the-app.
            asset = ROOT / values["src"].lstrip("/")
            header = asset.read_bytes()[:30]
            if header[12:16] != b"VP8 " or header[23:26] != b"\x9d\x01\x2a":
                raise AssertionError(f"Check dimensions for new crop format: {asset.name}")
            for attr, offset in (("width", 26), ("height", 28)):
                pixels = int.from_bytes(header[offset:offset + 2], "little") & 0x3fff
                if values.get(attr) != str(pixels):
                    raise AssertionError(f"{asset.name} must reserve {attr}={pixels} before loading")


def main():
    errors = []
    parsed = {}
    for path in PAGES:
        file = ROOT / path
        if not file.exists():
            errors.append(f"Missing page: {path}")
            continue
        parser = Inspect()
        try:
            parser.feed(file.read_text(encoding="utf-8"))
            parsed[path] = parser
            live = [attrs for tag, attrs in parser.social_items if tag == "a"]
            pending = [attrs for tag, attrs in parser.social_items if tag == "span"]
            locale = path.split("/")[0] if "/" in path else "en"
            expected = dict(zip((FACEBOOK_URL, YOUTUBE_URL), SOCIAL_LABELS[locale]))
            if len(live) != 2 or {a.get("href"): a.get("aria-label") for a in live} != expected:
                errors.append(f"{path}: expected localized links to OneSpace on Facebook and YouTube")
            for link in live:
                if (link.get("target") != "_blank"
                        or not {"noopener", "noreferrer"} <= set(link.get("rel", "").split())):
                    errors.append(f"{path}: unsafe social link")
            if len(pending) != 3 or any("href" in item or item.get("role") != "img" for item in pending):
                errors.append(f"{path}: unpublished channels must remain noninteractive")
            if parser.h1 != 1:
                errors.append(f"{path}: expected one H1, got {parser.h1}")
            if parser.main != 1:
                errors.append(f"{path}: expected one main, got {parser.main}")
            if not parser.meta_description and path != "404.html":
                errors.append(f"{path}: missing description")
        except Exception as ex:
            errors.append(f"{path}: {ex}")

    for name, parser in parsed.items():
        for tag, ref in parser.refs:
            url = urlsplit(ref)
            if url.scheme or ref.startswith("//") or ref.startswith("mailto:"):
                continue
            clean = url.path
            here = (ROOT / name).parent
            if clean == "":
                target = ROOT / name
            elif clean.startswith("/"):
                target = ROOT / clean.lstrip("/")
                if clean.endswith("/"):
                    target = target / "index.html"
            elif clean in (".", "./"):
                target = here / "index.html"
            else:
                target = here / clean.removeprefix("./")
                if target.is_dir():
                    target = target / "index.html"
            if not target.exists():
                errors.append(f"{name}: {tag} refers to missing {ref}")
                continue
            if url.fragment and target.suffix == ".html":
                target_name = target.relative_to(ROOT).as_posix()
                dest = parsed.get(target_name)
                if dest and url.fragment not in dest.ids:
                    errors.append(f"{name}: missing anchor {ref}")

    # Localization must preserve the REAL English website design and functionality.
    # No replacement mini-landing pages are permitted: every original feature
    # page, screenshot, interactive control and form must survive.
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for locale in ("es", "fr", "de"):
        for en in EN_PAGES:
            localized = f"{locale}/{en}"
            original = parsed.get(en)
            target = parsed.get(localized)
            if not original or not target:
                errors.append(f"{localized}: missing full source-equivalent page")
                continue
            for marker in original.ui:
                if original.ui[marker] != target.ui[marker]:
                    errors.append(f"{localized}: {marker} parity mismatch: {target.ui[marker]} != {original.ui[marker]}")
            doc = (ROOT / localized).read_text(encoding="utf-8")
            # Regression: translating <!doctype html> used to print a literal
            # 'HTML' above the Spanish navigation bar.
            if not doc.lstrip().lower().startswith("<!doctype html>"):
                errors.append(f"{localized}: HTML5 doctype lost or translated into visible text")
            if en == "index.html":
                if (f"/assets/badges/google-play-{locale}.png" not in doc or
                        f"/assets/badges/app-store-{locale}.svg" not in doc):
                    errors.append(f"{localized}: approved localized store badges missing")
                if "nav-join" not in doc:
                    errors.append(f"{localized}: compact navigation CTA missing")
                if locale == "de" and "Ihre Beziehung ist nicht zufrieden" in doc:
                    errors.append(f"{localized}: incorrect privacy marketing translation")

            slug = "" if en == "index.html" else en[:-5] + "/"
            for expected in (f'lang="{locale}"', f'hreflang="{locale}"',
                             f'href="https://onespace.live/{locale}/{slug}"',
                             'goatcounter.com/count', '/assets/os.js'):
                if expected not in doc:
                    errors.append(f"{localized}: missing {expected}")
            if f'<loc>https://onespace.live/{locale}/{slug}</loc>' not in sitemap:
                errors.append(f"sitemap missing {localized}")
        for state in ("confirm.html", "unsubscribe.html"):
            translated = ROOT / locale / state
            if not translated.exists() or 'noindex' not in translated.read_text(encoding='utf8'):
                errors.append(f"{locale}/{state}: must exist and stay non-indexable")
    for lang in ("es","fr","de"):
        import json
        data = json.loads((ROOT / "content" / "translations" / (lang+".json")).read_text(encoding="utf-8"))
        if len(data) < 1300:
            errors.append(f"{lang}: translation catalogue too small ({len(data)} strings)")
    css = (ROOT / "assets" / "os.css").read_text(encoding="utf-8")
    for marker in ("scrollbar-color:var(--teal)", ".store-badge img", ".top .actions .nav-join"):
        if marker not in css:
            errors.append(f"Localized visual polish missing from CSS: {marker}")
    if not (ROOT / "robots.txt").exists() or not (ROOT / "sitemap.xml").exists():
        errors.append("Missing SEO files")
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    # 17 Dec 2026 (owner): the Founder sign-up is off the website; the badge stays in the app.
    # /join/ and join.html (all languages) only redirect to the store buttons on the home page.
    for lang in ("", "ar/", "es/", "fr/", "de/"):
        for old in (lang + "join.html", lang + "join/index.html"):
            page = (ROOT / old).read_text(encoding="utf-8") if (ROOT / old).is_file() else ""
            if "#get-the-app" not in page or 'name="robots" content="noindex"' not in page or 'data-form="join"' in page:
                errors.append(f"{old} must be a noindex redirect to the store buttons")
    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(("node_modules/", ".git/")):
            continue
        text = path.read_text(encoding="utf-8")
        if any(marker in text for marker in ("how-it-works", "data-demo-wizard", "hero_demo", 'data-next="tour"')):
            errors.append(f"{rel}: link or control for the retired demo")
        if "confirm" in rel or "unsubscribe" in rel:
            continue
        if 'data-form="join"' in text or "Join the Founding 500" in text or 'id="founding"' in text:
            errors.append(f"{rel}: Founder sign-up must not appear on the website")
    if 'href="/compare/"' not in index:
        errors.append("Why OneSpace must be reachable from the main navigation")
    if 'id="reviews-preview"' in index or 'data-review-preview="test-only"' in index:
        errors.append("Unverified testimonials and app ratings must stay hidden until launch")
    if '<meta itemprop="ratingValue"' in index or '"aggregateRating"' in index:
        errors.append("Fictional testing prototypes must not feed rating structured data")
    connect=(ROOT/"connect-care.html").read_text(encoding="utf-8")
    for marker in ('id="letters"', 'id="gestures"', 'id="checkins"', 'id="journal"',
                   'assets/app/en/home/connect.webp', 'assets/app/focus/gesture.webp'):
        if marker not in connect:
            errors.append(f"Connect & Care missing section or real screenshot: {marker}")
    smart=(ROOT/"smart-sharing.html").read_text(encoding="utf-8")
    if 'Three simple steps.' not in smart or 'Four simple steps.' in smart:
        errors.append("Smart sharing must display its actual three-step process")
    if 'class="btn btn-primary btn-sm" href="join.html"' in index.split("<footer>",1)[-1].split("</footer>",1)[0]:
        errors.append("Footer must not have a join CTA")
    # Old campaign URLs retain their query but must drop the obsolete #step-N.
    if 'how-it-works' in sitemap or 'how-it-works' in (ROOT / "llms.txt").read_text(encoding="utf-8"):
        errors.append("Retired demo is still advertised to crawlers")
    for prefix in ("", "ar/", "es/", "fr/", "de/"):
        destination = f"/{prefix}features/"
        old_paths = [prefix + "how-it-works.html", prefix + "how-it-works/index.html"]
        if not prefix:
            old_paths.append("v4-tutorial.html")
        for old in old_paths:
            page = (ROOT / old).read_text(encoding="utf-8") if (ROOT / old).is_file() else ""
            markers = ('name="robots" content="noindex"', f'url={destination}"',
                       f'href="https://onespace.live{destination}"', f"location.replace('{destination}'+location.search)")
            if not all(marker in page for marker in markers) or "location.hash" in page:
                errors.append(f"{old} must redirect to {destination} with campaign queries only")
        home = (ROOT / prefix / "index.html").read_text(encoding="utf-8")
        hero = re.search(r'<a [^>]*data-track="hero_features"[^>]*>', home)
        if not hero or f'href="{destination}"' not in hero.group():
            errors.append(f"{prefix}index.html: missing localized Features button")
        # The home page tells the product story. The four-tab directory lives on Features.
        sections = ('what-is-onespace', 'different', 'promo-video', 'plan', 'connect',
                    'library', 'couples', 'solo', 'one-list', 'get-the-app')
        positions = [home.find(f'id="{key}"') for key in sections]
        if -1 in positions or positions != sorted(positions):
            errors.append(f"{prefix}index.html: missing or misordered home sections: {dict(zip(sections, positions))}")
        for marker in ('data-theme-scope', 'data-theme-pick=', 'data-paper-pick=',
                       'data-views="tabs"', 'data-view-of="tabs"', 'class="watch-clips"',
                       'id="smart-details"', 'id="on-your-own"', 'id="tour"'):
            if marker in home:
                errors.append(f"{prefix}index.html: obsolete homepage component: {marker}")
    if 'data-testimonial-carousel' in index or 'class="store-rating-row"' in index:
        errors.append("Hidden testimonial and store-rating prototypes must not render publicly")
    if not (ROOT / 'assets/app/en/checkins.png').is_file():
        errors.append("Genuine demo couple check-in screenshot must exist")
    if ('/assets/badges/app-store-en.svg' not in index or
            '/assets/badges/google-play-en.png' not in index or 'app-id=6848156579' not in index):
        errors.append("Both approved store badges and the iPhone Smart App Banner are required")
    # Feedback follow-through: no unrelated map in Smart Sharing, no double Connect,
    # new screens and headline should match the Orbit brand.
    sharing = (ROOT / 'smart-sharing.html').read_text(encoding='utf-8')
    features = (ROOT / 'features.html').read_text(encoding='utf-8')
    if 'assets/app/en/places_map.webp' in sharing.split('<section class="tint">',1)[0]:
        errors.append("Smart Sharing hero cannot show an unrelated map screenshot")
    if ('assets/app/focus/place.webp' not in sharing or 'class="fd-path"' not in sharing or
            'assets/app/focus/checklist.png' not in (ROOT / 'everyday.html').read_text(encoding='utf8')):
        errors.append("Smart Share needs the actual saved-place screen and workflow. Everyday needs the new list.")
    if 'class="lk-copy"' not in sharing or 'editorial-hero-title' not in features:
        errors.append("Key feature headlines must use the Orbit design")
    if features.count('id="connect"') != 1:
        errors.append("Features page must have one Connect section, not duplicate Connect & Care")
    if "iOS coming soon” refers to the app release" in index:
        errors.append("Do not repeat the awkward iOS-registration clarification")
    if 'class="review-brand-icon"' in index:
        errors.append("Review platform artwork must remain hidden with its test preview")
    connect = (ROOT / 'connect-care.html').read_text(encoding='utf-8')
    if 'assets/app/en/connect.webp' in connect.split('id="journal"',1)[-1].split('connection-followup',1)[0]:
        errors.append("Feelings journal must not claim a generic Connect screen is the journal")
    if 'assets/app/focus/gesture.webp' not in connect.split('id="gestures"',1)[-1].split('</article>',1)[0]:
        errors.append("A Little Love must show a real gesture from the new app")
    # Ensure new marketing UI and original protected flows survive regeneration.
    for locale in ("index.html", "ar/index.html"):
        page = (ROOT / locale).read_text(encoding="utf-8")
        for marker in ('id="get-the-app"', 'Google Play', 'App Store',
                       'aria-controls="mega-features"', 'id="mega-features"',
                       'aria-controls="mega-couples"', 'aria-controls="mega-learn"',
                       'family=Inter:wght'):
            if marker not in page:
                errors.append(f"{locale}: missing generated navigation/store marker: {marker}")
        if "store_android_play" not in page or PLAY_URL not in page:
            errors.append(f"{locale}: Android store card must link to the Google Play listing")
        if "store_iphone_appstore" not in page or APP_STORE_URL not in page:
            errors.append(f"{locale}: iPhone store card must link to the App Store listing")
    # Android is published on Google Play (16 Dec 2026); only that exact listing may be linked.
    for url in re.findall(r'href="(https://play\.google\.com/store/apps/[^"]*)"', index):
        if url != PLAY_URL:
            errors.append(f"Unexpected Google Play link: {url}")
    # iPhone is published on the App Store (17 Dec 2026); only that exact listing may be linked.
    for url in re.findall(r'href="(https://apps\.apple\.com/[^"]*)"', index):
        if url != APP_STORE_URL:
            errors.append(f"Unexpected App Store link: {url}")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for path in PAGES:
        if path == "404.html":
            continue
        lang, name = (path.split("/", 1) if "/" in path else ("en", path))
        stem = "" if name == "index.html" else name.removesuffix(".html") + "/"
        loc = "https://onespace.live/" + ("" if lang == "en" else lang + "/") + stem
        if (ROOT / path).exists() and f"<loc>{loc}</loc>" not in sitemap:
            errors.append(f"sitemap.xml is missing clean route {loc}")
    # All public pages must have a directory index, an SEO canonical, and a backwards-compatible link.
    for path in PAGES:
        if path.endswith("index.html") or path == "404.html":
            continue
        lang, name = (path.split("/", 1) if "/" in path else ("en", path))
        stem = name.removesuffix(".html")
        prefix = "" if lang == "en" else lang + "/"
        clean = ROOT / prefix / stem / "index.html"
        if not clean.exists():
            errors.append(f"Missing clean route for {path}")
            continue
        clean_html = clean.read_text(encoding="utf-8")
        canonical = f"https://onespace.live/{prefix}{stem}/"
        if f'href="{canonical}"' not in clean_html:
            errors.append(f"Incorrect clean canonical for {path}")
        if 'href="/assets/os.css?' not in clean_html:
            errors.append(f"Clean route missing absolute stylesheet: {path}")
        if 'location.replace(' not in (ROOT / path).read_text(encoding="utf-8"):
            errors.append(f"Legacy .html redirect not preserved: {path}")
    for path in REDIRECTS:
        if 'http-equiv="refresh"' not in (ROOT / path).read_text(encoding="utf-8"):
            errors.append(f"{path} should redirect")
    for path in PAGES + ["assets/ar.js", "assets/os.js"]:
        text = (ROOT / path).read_text(encoding="utf-8")
        for word in FORBIDDEN:
            if word.lower() in text.lower():
                errors.append(f"{path}: contains forbidden text '{word}'")
    # A single-element selector ($) must never be iterated like a list ($).
    # Such a runtime error used to stop the mega menu and all later page widgets.
    js_source = (ROOT / "assets/os.js").read_text(encoding="utf-8")
    if re.search(r"(?<!\$)\$\([^;\n]+\)\.(?:forEach|length)\b", js_source):
        errors.append("assets/os.js: singleton $() selector treated as a list; use $()")
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print(f"PASS: {len(parsed)} HTML pages, local links and anchors, descriptions, images and interactive landmarks")


if __name__ == "__main__":
    main()
