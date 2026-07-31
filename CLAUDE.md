# dense-vs-lexical

A benchmark measuring what a vector database's hybrid retrieval returns over lexical search on
technical documentation, and what each arm costs to run and to keep running.

Three arms: `grep` (ripgrep, no index), `bm25` (lexical index built for the corpus), `hybrid` (a vector
database in its shipped configuration). `dense` in the repository name is the public label for
`hybrid`.

**The design and the reasons for it live in [README.md](README.md) and [ROADMAP.md](ROADMAP.md).** Do
not restate them here — a rule kept in two places diverges at the first edit. A constraint earns a place
in this file when there is code it governs and a test that enforces it; an invariant without a test is
an intention.

Work where judgment enters is staged in [workflow/](workflow/README.md): read that stage's contract
before starting it, and stop at its review gate. Everything else is deterministic and declares its
inputs and outputs in code.

## Layout

Where each responsibility belongs.

- `workflow/` — the three reviewed stages and their contracts
- `bench/corpus.py` — the frozen snapshot and its provenance (the source of truth)
- `bench/units.py` — normalisation of every arm's output to the scoring unit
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
