# dense-vs-lexical

**Hybrid retrieval is what vector databases recommend for search over code. What does it return that a
lexical index does not, and what does it cost to keep?**

Every vector database ships a hybrid mode — dense embeddings fused with a sparse signal — and it is the
default recommendation for retrieval over a codebase. The claim under test is that on code, a lexical
index reaches the same results, and that the dense half is paid for in cost, complexity and maintenance
without changing what comes back.

This repository is the measurement, not the answer. **There are no results yet.** The corpus, the task
set and every number are open; see *Status*.

## The three arms

`dense` in the repository name is the public label for the hybrid arm — the binary people argue about.
The arms are:

| arm | what it is |
| --- | --- |
| `grep` | ripgrep over the working tree. No index, no ranking, no query processing. The floor. |
| `bm25` | a lexical index built for code: identifier-aware analyzer, BM25 ranking |
| `hybrid` | a vector database in its shipped hybrid configuration — dense fused with its own sparse side |

**Stage 0 compares products as deployed, not factors.** The hybrid arm keeps the vector database's own
lexical stack instead of sharing the `bm25` arm's index. This is deliberate: it measures the thing a
team actually adopts, at the setting it is adopted in. It also constrains what the gap between the two
arms means — see below.

**Steelman, and it points at the arm expected to lose.** `hybrid` gets a current embedding model,
chunking appropriate to code, and a calibrated fusion. A weak hybrid produces the hypothesis by
construction and the null would be worth nothing.

## Hypothesis, registered before the run

`bm25` reaches `hybrid` on retrieval quality within a margin δ fixed in advance, and the arms separate
on cost, complexity and maintenance instead.

It is written here before any measurement because it is a **null** result. A null found after the fact
is indistinguishable from a null that was aimed at, and "no difference" is not demonstrated by failing
to find one. δ and the noise floor are declared before the first run; anything smaller than the spread
between repeats of an identical cell is unmeasurable and will be reported as such.

## What this can and cannot claim

Sustainable:

- **`hybrid` vs. `bm25`** — whether the off-the-shelf hybrid product beats lexical search built for
  code, on this corpus and this task set. That is the adoption question.
- **`bm25` vs. `grep`** — what ranking and query processing add over plain substring matching.
- **The price of each** — every arm reported on the cost axes below, not only on quality.

Out of reach, and stated so no reader infers it:

- **Anything about dense retrieval in isolation.** There is no dense-only arm. A gap between `hybrid`
  and `bm25` accumulates analyzer, chunking, top-k and fusion along with the dense signal; it is not
  the contribution of the embeddings.
- **Redundancy vs. inertia.** If the dense half adds nothing, this design cannot say whether it
  retrieves the same documents the lexical side already found, or fails to retrieve.
- **Generalisation beyond code.** The corpus is source code, chosen because it is where the
  recommendation is loudest and where identifiers make lexical matching unusually strong.

## Convergence is claimed on quality only

The ladder in [ROADMAP.md](ROADMAP.md) introduces one optimisation at a time, to every arm it applies
to, and measures each as a delta against stage 0. The expected shape is convergence in **retrieval
quality** — with the arms separating on what they cost to run and to keep running:

| axis | measured as |
| --- | --- |
| cost | index build time, storage, embedding spend, query latency, spend per query |
| complexity | dependency count and transitive closure, runtime components, lines of code and config |
| maintenance | reindex cost per commit, incremental or full, staleness window, configuration surface |

Cost axes are reported next to quality and never folded into it. Each axis has its metric declared
before the run, on the same rule as δ.

**Freshness is the axis the recommendation ignores.** Code changes every commit. `grep` is current by
construction at zero cost; an index is stale from the moment it is built, and a stale index answers
with plausible wrong results rather than no results.

## Reproduce

Nothing to run yet. Quality gate:

```bash
uv run ruff check . && uv run mypy bench && uv run pytest
```

## Status

- [ ] Corpus: a real repository, pinned by commit sha, with provenance
- [ ] Retrieval unit normalised across the three arms
- [ ] Task set with ground truth computed programmatically — no LLM judges
- [ ] δ declared, and the noise floor measured across repeats
- [ ] Stage 0: the three arms at their honest defaults
- [ ] Cost, complexity and maintenance panel per arm
- [ ] Stage 1: the optimisation ladder
