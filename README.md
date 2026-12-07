# One Line, No Mercy: Roast Your Codebase — v1

One-line roast of a codebase, written to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

Entry line:

> There are 63 copies of the same helper pasted across the repo, and the bug lives in 62 of them.

Best-of-15 winner (Batch 330r): strongest fresh candidate — beats
programmer-joke rank-5 (5-3 pooled) and rank-3 (6-3 pooled) in blind
pairwise judging, but loses to rank-1 (0-5) and scores 57% in the
mini-Swiss (<60% gate), so this batch is ON HOLD — no submission.
See batch330r-log.md for full G12 evidence.

Pure Python stdlib (`os`, `pathlib` only). Deterministic: two runs produce
byte-identical `entry.txt`.
