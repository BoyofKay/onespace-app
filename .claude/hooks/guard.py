#!/usr/bin/env python3
"""PreToolUse guard for Claude Code: turns this repository's AGENTS.md rules
into checks that run before a tool call (owner decision, 30 Nov 2026).

  deny -> the call is blocked (rules agents must never break)
  ask  -> the owner is asked to confirm in the permission prompt

The rules for THIS repository are in RULES below. Standard library only; any
error lets the call through (a broken guard must never stop normal work).
"""
import json
import os
import re
import sys

RULES = {'bash': [('deny',
           'gh\\s+repo\\s+edit\\b[^\\n]*--visibility',
           'AGENTS.md: agents never change repository visibility. Ask the owner to change it.'),
          ('deny',
           'gh\\s+api\\b(?=[^\\n]*(?:-X|--method)\\s*PATCH)(?=[^\\n]*\\b(?:visibility|private)\\b)',
           'AGENTS.md: agents never change repository visibility. Ask the owner to change it.'),
          ('ask',
           'git\\s+push\\b[^\\n]*\\bmain\\b|gh\\s+pr\\s+merge\\b',
           'GitHub Pages publishes main to onespace.live: confirm the owner approved this content going '
           'live.'),
          ('deny',
           'git\\s+push\\b[^\\n]*(\\s--force\\b|\\s-f\\b|\\s\\+\\S)',
           'Never force-push shared branches.')],
 'files': [('ask',
            '^(CNAME|\\.nojekyll|robots\\.txt|\\.well-known/.*)$',
            'Hosting, domain or app-link file of onespace.live: changing it can break the live site or app '
            'links.')]}


def decide(event):
    tool = event.get('tool_name', '')
    data = event.get('tool_input') or {}
    root = os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd()

    if tool == 'Bash':
        cmd = data.get('command', '')
        for kind, pattern, reason in RULES.get('bash', []):
            if re.search(pattern, cmd, re.I | re.S):
                return kind, reason

    if tool in ('Edit', 'Write', 'MultiEdit', 'NotebookEdit'):
        path = data.get('file_path') or data.get('notebook_path') or ''
        rel = os.path.relpath(path, root) if os.path.isabs(path) else path
        rel = rel.replace(os.sep, '/')
        for kind, pattern, reason in RULES.get('files', []):
            if re.search(pattern, rel):
                return kind, reason
        for kind, pattern, reason in RULES.get('existing_files', []):
            if re.search(pattern, rel) and os.path.exists(os.path.join(root, rel)):
                return kind, reason

    low = tool.lower()
    if 'supabase' in low:
        action = low.rsplit('__', 1)[-1]
        project = str(data.get('project_id') or data.get('project_ref') or '')
        for kind, ref, actions, reason in RULES.get('supabase', []):
            if project == ref and action in actions:
                return kind, reason
    return None


def main():
    try:
        event = json.load(sys.stdin)
        result = decide(event)
    except Exception:
        return 0
    if result:
        kind, reason = result
        print(json.dumps({'hookSpecificOutput': {
            'hookEventName': 'PreToolUse',
            'permissionDecision': kind,
            'permissionDecisionReason': reason,
        }}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
