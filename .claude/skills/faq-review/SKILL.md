---
name: faq-review
description: The FAQ review step after every OneSpace release (D109) - compare the shared FAQ with what the app now does and propose updates for owner approval.
disable-model-invocation: true
---
1. List what changed in the release (OneSpace project book §5/§6 and `git log` of the app since the previous approval tag).
2. For each change, find the FAQ items it affects in `content/faq/*.json`; also look for features with no "How do I use" item or a missing video tutorial link.
3. Draft the edits in all five languages and show them to the owner as a review page (question, current answer, proposed answer). Do not change the live FAQ before approval.
4. After approval: edit the JSON, run `/site-check`, sync the app (`python3 tools/faq/sync_faq.py ../onespace-app` in the OneSpace repo), and record the review in the project book.
