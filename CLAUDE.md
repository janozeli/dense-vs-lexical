# dense-vs-lexical

A benchmark measuring what a vector database's hybrid retrieval returns over lexical search on code,
and what each arm costs to run and to keep running.

Three arms: `grep` (ripgrep, no index), `bm25` (lexical index built for code), `hybrid` (a vector
database in its shipped configuration). `dense` in the repository name is the public label for
`hybrid`.

## Invariants

These are what make the numbers mean anything. Breaking one silently invalidates the experiment.

1. **Indexing unit varies; scoring unit does not.** How each arm cuts the corpus is part of what is
   under test and moves along the ladder. How relevance is judged cannot move: every arm's output is
   normalised, in one place, to spans in the *original* corpus, and the ground truth lives in those
   same coordinates. A metric computed over different units is not a comparison, and a scoring unit
   that changes with a rung makes the ladder's deltas incomparable to each other.
2. **Frozen corpus.** One repository at one commit sha, vendored with provenance (source URL, commit,
   fetch date, sha256). Arms are never run against a moving tree — except in the freshness measurement,
   where movement is the thing being measured.
3. **Thresholds declared before running.** δ, the equivalence margin, and the metric for every cost
   axis are fixed before the first trial. Choosing a threshold after seeing numbers turns a null result
   into an artefact of the choice.
4. **Determinism.** Fixed seeds, sorted iteration order, pinned model versions. A trial that cannot be
   reproduced byte for byte is not evidence.
5. **Auditable accounting.** Every query, ranking, timing and cost is written to JSONL. Any published
   figure must be recomputable from `runs/` alone, by someone who does not trust us.
6. **No LLM judges.** Relevance comes from ground truth computed over the frozen corpus.
7. **Steelman the arm expected to lose.** `hybrid` runs with a current embedding model, code-aware
   chunking and a calibrated fusion. A handicapped arm produces the hypothesis by construction.
8. **Stage 0 compares products, not factors.** The hybrid arm keeps the vector database's own lexical
   stack; it does not share the `bm25` arm's index. The consequence is a limit on claims, recorded in
   the README: the gap between the arms is not the contribution of the dense component. Optimisations
   that isolate factors belong on the stage 1 ladder, one toggle at a time, never bundled.
9. **Stage 0 is single-shot for every arm.** The hybrid product ships as retrieve-then-answer and
   `grep` only works by iterating; granting the loop to one and not the other is a straw man in both
   directions. Iteration is a rung, given to all three at once and measured as a delta.

## Layout

Planned; nothing under `bench/` is written yet.

- `bench/corpus.py` — the frozen snapshot and its provenance (the source of truth)
- `bench/units.py` — retrieval-unit normalisation, shared by every arm (invariant 1)
- `bench/arms/` — one module per arm, each behind the same query → ranked units interface
- `bench/tasks.py` — queries and ground truth over the frozen corpus
- `bench/metrics.py` — retrieval quality, and the equivalence test against δ
- `bench/cost.py` — the cost, complexity and maintenance panel
- `bench/design.py` — stage 0 and the ladder rungs
- `data/corpus/` — vendored corpus with `*.meta.json` provenance
- `runs/` — raw JSONL traces (gitignored; results are committed as aggregates)

## Conventions

- Python 3.12+, uv, ruff (`E,F,W,I,UP,B,SIM,RUF`), pytest, mypy strict.
- Prose and identifiers in English — this repo is public and read cold by strangers.
- `uv run pytest`, `uv run ruff check`, `uv run mypy bench`.
