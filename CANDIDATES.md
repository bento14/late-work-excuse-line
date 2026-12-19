# Late to work excuse v2 — 25 candidates
Sealed judge (RULES.txt): App Store listing editor. Slices in order:
C1 reads as real App Store description, opens with what app does;
C2 core benefit obvious in first sentence; C3 concrete features, no vague filler;
C4 scannable flow / short feature list; C5 fresh+specific, download-inviting close.
Gate: /output/entry.txt UTF-8 1-500 chars. v1 (146 chars, r1 1923/3925 -> r2 3400/4869):
"BossBlamer writes the funniest excuse for being late to work — boss-proof, tested line by line so it lands. Download today and be late like a pro."
Diagnosis: v1 passes C1/C2 but is thin on C3 (no actual features), C4 (no scannable list),
C5 generic close. Fuller listings with concrete features beat it pairwise.

1. BossBlamer writes the funniest excuse for being late to work — boss-proof, tested line by line so it lands. Download today and be late like a pro. (=v1)
2. LateLine writes your late-to-work excuse in seconds. Pick a cause, pick a tone, copy, send. Download free.
3. Running late? ExcuseMe turns panic into a polished excuse your boss will accept. Download now.
4. Alibi — one-tap excuses for late mornings, from heroic traffic to a cat sitting on your keys. Download and let the app take the blame.
5. SnoozeProof: the excuse generator for people whose alarm betrayed them. Funny, believable, ready to send. Download free.
6. LateLine — Funny Excuses for Work. Running late? Get a boss-ready excuse in 10 seconds, tuned to your boss and your delay. Download free and walk in smiling.
7. MorningMayhem helps you explain lateness with humor: choose alarm, traffic, or pet chaos, preview the excuse, send it. Download today.
8. ExcuseCraft writes one perfect line for being late, in tones from professional to shameless. Copy to Slack in one tap. Download now.
9. Late Again? LateLine drafts excuses ranked by believability, so you send the one your boss will buy. Download free.
10. The 9:04 Club: excuses for the chronically almost-on-time. Pick your disaster, get your line, arrive forgiven. Download now.
11. BossBlamer 2.0: tell it how late you are and who your boss is; it writes the excuse, scores it, and sends it. Download free.
12. LateLine — Funny Excuses for Work. Running late? LateLine writes a boss-ready excuse in 10 seconds. Pick the cause, choose the tone, check the believability score, copy to Slack. Download free.
13. Punctual-ish: turn "sorry, traffic" into a story with a beginning, a villain, and a believable ending. Download today.
14. ExcuseMe Pro generates late excuses with follow-up answers for when your boss asks questions. Download and stay consistent.
15. LateLine writes excuses like a copywriter who has met your boss: specific, funny, and just apologetic enough. Download free.
16. Alarm failed? Train cancelled? Cat in charge? LateLine has a boss-ready line for every morning disaster. Download now.
17. LateLine — Funny Excuses for Work
Running late? LateLine writes a boss-ready excuse in 10 seconds, tuned to your boss, your delay, and how much trouble you're in.
• Pick the cause: alarm, traffic, train, cat
• Choose the tone: professional, sheepish, funny
• Copy to Slack, email, or text in one tap
Download LateLine free and walk in late, not sorry.
18. Sorry I'm Late is the excuse app with a believability meter, boss profiles, and one-tap sending. Download free.
19. LateLine: excuses graded by how hard they land, from safe to legendary. Send the winner, skip the panic. Download today.
20. The Excuse Department: professional-grade lateness explanations, written in seconds, priced at free. Download now.
21. LateLine — Funny Excuses for Work
Running late? LateLine writes a boss-ready excuse in 10 seconds, tuned to your boss, your delay, and how much trouble you're actually in.
• Pick the cause: alarm, traffic, train, or the cat on your keys
• Choose the tone: professional, sheepish, or shamelessly funny
• Check the believability score before you send it
• Copy to Slack, email, or text in one tap
Download LateLine free and walk in late, not sorry.
22. Walk In Smiling: the late-excuse app that remembers your boss, your route, and your last three disasters. Download free.
23. LateLine turns your worst morning into your best entrance: one funny, believable excuse, ready before the elevator. Download now.
24. Excuse Roulette: spin for a late excuse, from plausible to preposterous, and send the one that lands. Download free.
25. LateLine — Funny Excuses for Work
Your alarm lied. Traffic conspired. The cat took hostages. LateLine writes the excuse that gets you forgiven, in 10 seconds, tuned to your boss.
• Alarm, traffic, train, and pet-chaos scenarios
• Tones from professional to shameless
• Believability score on every line
Download free and walk in late, not sorry.

## Head-to-head gate (sliced, eval-frameworks — never aggregate-only)
Short one-liners (1-5,7-11,13-16,18-20,22-24): pass C1/C2, lose C3/C4 to any
listing with a concrete scannable feature list — exactly how v1 fell.
Full listings: 17 vs 21 vs 25. 25 opens with jokes before benefit (C2 weaker).
17's bullets are terse/generic ("cat", "funny") — C3 weaker than 21's
"cat on your keys" / "shamelessly funny" / believability-score bullet.
Winner: 21 (446 chars, inside 500 gate).

## v2 (21) vs v1, sliced
C1 listing voice: v2 WIN (subtitle + store-listing structure vs single sentence).
C2 benefit first sentence: tie/win ("Running late? ... boss-ready excuse in
10 seconds" vs v1 benefit also first clause; v2 adds speed+tuning).
C3 concrete: v2 WIN big (cause/tone/score/copy channels vs "tested line by line").
C4 scannable: v2 WIN (4 bullets vs one dense sentence).
C5 fresh close: v2 WIN ("walk in late, not sorry" vs "be late like a pro";
specific cat-on-keys detail vs none).
All slices win/tie, first differing slice C1 already decides. PASS
(internal simulation, not house judge).

## Second editing pass (thinking_revised, copywriter 5-pass)
Draft 21 as above. Pass1 structure: subtitle/benefit/bullets/close ok.
Pass2 cuts: tried dropping "actually" — kept, it carries the joke/tuning.
Pass3 clarity: "boss-ready" plain. Pass4 read aloud: bullets parallel verbs
Pick/Choose/Check/Copy. Pass5 power: close shortened to "walk in late,
not sorry" (no extra clause). Final = candidate 21 unchanged in wording,
restructured in code as title/hook/features/close parts with gate asserts.
