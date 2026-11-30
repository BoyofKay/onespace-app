#!/usr/bin/env python3
"""PostToolUse hook: when Claude changes something that needs an expert review
(database, security, new dependency, infrastructure, money/cost), remind it to
run the matching review tool before it finishes (owner decision, 30 Nov 2026:
"make sure they run automatically when needed").

Each reminder is given once per session and topic, so it never nags. The
topics for THIS repository are in TOPICS below. Standard library only.
"""
import json
import os
import re
import sys

TOPICS = [('web-performance',
  '^(assets/(os\\.css|os\\.js|ar\\.js)|build\\.py)$',
  'Website front end: follow the `cloudflare:web-perf` skill (Core Web Vitals, image and video weight, '
  'render-blocking assets, caching).'),
 ('security',
  '^(\\.well-known/|tests/check_security_seo\\.py$)',
  'Security-sensitive code: run the `backend-design:security-reviewer` agent on this change (access control, '
  'input validation, secrets, error leaks) and follow the `/security-review` skill before finishing.'),
 ('infrastructure',
  '^\\.github/workflows/|^(CNAME|robots\\.txt)$',
  'Infrastructure, build or deployment change: run the `backend-design:incident-thinker` agent (failure, '
  'detection, recovery) and check the cost rules in AGENTS.md (GitHub Actions minutes, paid services) - '
  'prefer the cheapest option that is reliable.')]


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0
    data = event.get('tool_input') or {}
    path = data.get('file_path') or data.get('notebook_path') or ''
    if not path:
        return 0
    root = os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd()
    rel = (os.path.relpath(path, root) if os.path.isabs(path) else path).replace(os.sep, '/')
    session = re.sub(r'\W+', '', str(event.get('session_id') or 'session'))[:40]
    state_dir = os.path.join(root, '.git', 'claude-review-nudges')
    notes = []
    for name, pattern, advice in TOPICS:
        if not re.search(pattern, rel):
            continue
        stamp = os.path.join(state_dir, f'{session}-{name}')
        if os.path.exists(stamp):
            continue
        try:
            os.makedirs(state_dir, exist_ok=True)
            open(stamp, 'w').close()
        except OSError:
            pass
        notes.append(advice)
    if notes:
        print(json.dumps({'hookSpecificOutput': {
            'hookEventName': 'PostToolUse',
            'additionalContext': 'Review required by the project owner before you finish this task (CLAUDE.md, "Expert reviews"):\n- '
                                 + '\n- '.join(notes)
                                 + '\nFix what the review finds or report it to the owner in plain words.',
        }}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
