---
name: site-check
description: Rebuild onespace.live from source and run every offline site check (structure, five-language completion, editorial locale checks, journeys, mega menu, security/SEO).
---
Run from the repository root:

1. `python3 build.py` - regenerates every page in EN/AR/ES/FR/DE; it fails on missing translations.
2. `python3 tests/check_site.py`, `tests/check_content_completion.py`, `tests/check_locale_editorial.py`, `tests/check_journeys.py`, `tests/check_megamenu.py`, `tests/check_security_seo.py`.
3. Do not run `tests/check_live_routes.py`, `tests/analytics_check.py` or `tests/founders_e2e.py` unless asked: they call the live site or services.
4. Report each check as PASS/FAIL with the first failing message. Never edit a test to make it pass unless the owner changed the requirement it encodes (and then say so).
