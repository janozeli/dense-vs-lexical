# Stage 02 — Discrimination check

Deciding whether the task set can measure anything, before the ladder spends on the assumption that it
can.

## Inputs

- **Layer 3** — [README.md](../README.md), *Hypothesis* and *Convergence is claimed on quality only*:
  δ, and the requirement that the task set contain tasks some arm fails.
- **Layer 4** — `results/` aggregates for stage 0, and the `runs/` traces behind them.

## Process

One transformation: from stage 0's results to a verdict on whether the ladder should run.

Constraints:

- **A task every arm answers carries no information.** It raises every arm's score by the same amount
  and hides the difference the benchmark exists to detect. Count them.
- **Separate a tie from a ceiling.** Arms scoring equally because the tasks are easy is not the
  convergence the hypothesis predicts, and reporting it as such would be the benchmark's worst
  available error.
- **Compare the spread between repeats against δ.** If repeats of an identical cell differ by more than
  δ, no rung can be read, and the answer is more repeats rather than more rungs.
- **Read the traces, not only the aggregates.** An arm that answered for a reason unrelated to
  retrieval — a guessable answer, a lucky substring, an off-corpus recall — scores identically to one
  that retrieved correctly. This is the failure that survives aggregation.

Acceptance criteria:

- Per-task pass rate across arms is reported, not just the aggregate.
- The verdict is one of: proceed, add repeats, or return to stage 01 — with the reason and the evidence
  for it.
- If the verdict is to return, it names which tasks fail to discriminate and why.

## Outputs

- `results/stage0-discrimination.md` — the verdict, the per-task pass rates it rests on, and the trace
  identifiers for anything read by hand.

## Review gate B

Stop before any rung runs. This is the last point at which re-authoring the task set costs one stage
instead of the whole ladder.
