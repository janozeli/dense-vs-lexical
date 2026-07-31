# Workflow

The stages where judgment enters and a human reviews before the next one spends anything. Three, and
they are the only ones staged here.

**The harness is not staged.** Building indexes, issuing queries, normalising spans, scoring and
aggregating are deterministic: they declare their inputs and outputs in `bench/`, where the declaration
is typed and tested. Describing them again here would create a second authority over the same
knowledge.

The constraints every stage obeys are in [README.md](../README.md) and [ROADMAP.md](../ROADMAP.md).
This file routes; it does not restate them.

| stage | when | output | gate |
| --- | --- | --- | --- |
| [01 — ground truth](01-ground-truth.md) | once per corpus | `data/ground-truth.jsonl` | A |
| [02 — discrimination check](02-discrimination-check.md) | after stage 0 runs, before any rung | a verdict with its evidence | B |
| [03 — findings](03-findings.md) | before anything is published | the README's results sections | C |

## Why these three and no others

Each is a place where the same correction, if it is not caught, is inherited by everything after it and
cannot be recovered by re-running anything:

- **A** — the ground truth defines what counts as correct. No arm can be re-scored out of a task set
  that measures the wrong thing.
- **B** — if every arm answers every task, the quality axis has a ceiling and the ladder would measure
  nothing at full cost. This is the last point where going back to stage 01 is still cheap.
- **C** — what the repository asserts in public, and whether a figure survives being recomputed from
  the traces.

A gate the reviewer always waves through is theatre. If B never sends anything back across two corpora,
delete it and record that it did not earn its place.

## What repeats, and what does not

Stage 01 is authored once per corpus and survives every rung, because ground truth lives in
original-corpus coordinates and no rung changes those. That is the point of the scoring-unit rule, and
it is why the ladder is affordable to run.
