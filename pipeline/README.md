# Pipeline

How a run flows, what each step reads and writes, and where a human looks before the next step spends
anything. *Steps* here are execution units; *stage 0* and *rungs* are experimental conditions and live
in [ROADMAP.md](../ROADMAP.md).

The design constraints every step obeys are in [README.md](../README.md) — this file routes, it does
not restate them.

## Steps

| # | step | kind | reads | writes |
| --- | --- | --- | --- | --- |
| 0 | freeze corpus | script | source URL and revision | `data/corpus/` + `*.meta.json` |
| 1 | ground truth | **agent + review** | frozen corpus | `data/ground-truth.jsonl` |
| 2 | transform corpus | script | frozen corpus, rung parameters | `data/derived/<rung>/` |
| 3 | build index | script, per arm | transformed corpus | `data/index/<arm>/<rung>/`, build cost |
| 4 | retrieve | harness + model | index, queries from step 1 | `runs/<run>/trace.jsonl` |
| 5 | normalise | script | traces, corpus offset map | spans in original coordinates |
| 6 | score | script | normalised spans, ground truth | per-task results |
| 7 | report | script | results, cost measurements | `results/` aggregates |
| 8 | findings | **agent + review** | aggregates, traces | the README's results sections |

Only steps 1 and 8 have contract files. The rest are deterministic: their inputs and outputs are
declared in code, where they can be typed and tested, and a prose copy would be a second authority that
drifts.

## Dependency edges, and why a rung is cheap to re-run

Changing a rung changes step 2, which invalidates steps 3–7. It does **not** invalidate step 1.

That holds because ground truth is expressed in original-corpus coordinates and never in the units a
rung produces. If relevance were recorded against chunk ids, every rung would invalidate the ground
truth, re-running the ladder would mean re-authoring the answers, and the deltas between rungs would no
longer be measuring the rung. The scoring-unit rule is what makes the ladder affordable — and what
makes selective re-runs sound rather than merely convenient.

Edges: `0 → {1,2}`, `1 → {4,5,6}`, `2 → {3,4,5}`, `3 → 4`, `4 → 5 → 6 → 7 → 8`.

## Review gates

Placed where correcting one artifact prevents a class of downstream error, and nowhere else.

- **Gate A — after step 1, before any arm runs.** The ground truth is the earliest complete
  representation of what the benchmark counts as correct. Every number downstream inherits its
  mistakes, and no arm can be re-scored out of them.
- **Gate B — after step 7 on stage 0, before spending on rungs.** If every arm answers every task, the
  quality axis has a ceiling effect and the task set is wrong; the ladder would then measure nothing at
  cost. Reviewing here decides whether to go on or to go back to step 1.
- **Gate C — before step 8 reaches the README.** A published figure must be recomputable from `runs/`,
  and a finding that did not survive scrutiny gets written up rather than dropped.

A gate the reviewer always waves through is theatre and should be removed. If Gate B never sends
anything back, delete it and say so.
