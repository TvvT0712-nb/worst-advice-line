# Worst-advice entry — notes (concise rewrite, winner preserved)

## Winner
> Grandpa said never look a gift horse in the mouth; the free horse now eats $300 a month in hay.

95/140 chars, 20 words. Mechanism: gift total-cost lock-in (razor-and-blades /
total cost of ownership) — canonical advice literalised, the free acquisition
converts into a recurring $300/month bill the narrator pays, punch word
"hay" last. Single plausible causal chain, benign violation, visual scene.

## Scoring logic (kit rules)
- Gate: valid = 1–140 chars, one line (1/0).
- Judge criteria, in order: on-topic > funny > specific > original > punch.
- Pairwise, margin-weighted; final = top-500 cut, 3 Swiss rounds, top-3
  playoff; paid 1 = $2.
- Blind rounds expose no top-5/line texts; estimates rest on neighbour
  density + cut rules. Last known: round 2 rank 369/4427 (~0.60 win rate)
  vs estimated paid-1 line 0.78–0.88 — **not proven in line**; no local
  judge exists, so do not treat this rewrite as evidence of entry.

## Why this line (round 27, condensed from 27 reverse rounds)
- Prior mechanisms each failed a fresh whole round: predictable punch,
  narrator-chosen/stoppable bill, crowded lane (divorce/ex, storage, boss,
  Mom/Grandma sources), known fork, or damage implied rather than billed.
  Screened each round with pronouncing (CMU syllable/word counts) + TF-IDF
  novelty over ~20 candidates including the incumbent; winner maxsim 0.117.
- This line: advice itself creates the trap (accepting the gift), bill is
  concrete and recurring, hinge "free horse" reframes gift as liability,
  final word is the bill's substance. Runners-up rejected: practice/harmony
  (weak bill), loyalty miles (abstract), timeshare (known fork), printer
  (advice not a maxim), puppy (bill diffuse), bulk rice (hoarding repeat).
- Bidirectional reverse: neighbours lean surreal-noun / implied damage /
  generic maxim; ours keeps narrator-pays specificity.

## Implementation
- `main.py` is self-contained (no deps/network/secrets/eval); output path is
  hardcoded to `/output/entry.txt` — an env-controlled path found in an early
  draft was removed as a path-traversal surface.
- `validate_entry()` fails closed on the kit gate (1–140, single line) and
  the scored structure (semicolon hinge, `$300 a month` bill, `hay.` last)
  before any write; the file is written exactly, no trailing newline.
- Rewrite preserved the winner verbatim; README/LICENSE/.makefun untouched.
