# Stage 03 — Findings

Turning aggregates into the claims the README makes, including the ones that did not survive.

## Inputs

- **Layer 3** — [README.md](../README.md), *Hypothesis* and *What this can and cannot claim*: δ, the
  registered prediction, and the claims the design cannot support.
- **Layer 4** — `results/` aggregates written by the harness, and the `runs/` traces behind them.

## Process

One transformation: from measured aggregates to written claims, each carrying its evidence and its
limit.

Constraints:

- **Compare against δ and the noise floor, in that order.** A difference smaller than the spread between
  repeats of an identical cell is not a difference; say so rather than reading it.
- **A null is reported as a null.** Reaching δ means equivalence within δ on this corpus and this task
  set — not that the arms are the same, and not that the dense component does nothing.
- **Read the traces, not only the aggregates.** An aggregate that came from a mechanism other than the
  one being measured looks identical to one that did not. This is where the previous benchmark's
  withdrawn findings were caught.
- **Every figure recomputable from `runs/` alone.** If it is not derivable from the traces, it does not
  go in the README.
- **Anything withdrawn is written up.** A benchmark that publishes only what held up is advertising.

Acceptance criteria:

- Each published number names the run it came from.
- Each claim is attached to the arm comparison that supports it, and no claim crosses into what the
  README lists as out of reach.
- Findings that failed scrutiny appear with the mechanism that explained them away.

## Outputs

- The README's results and withdrawn-findings sections.
- `results/` aggregates left in place as the recomputation path.

## Review gate C

Stop before the README is edited. The reviewer checks each figure against the traces and each claim
against the registered hypothesis. This is the gate that decides what the repository asserts in public.
