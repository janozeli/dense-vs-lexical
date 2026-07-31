# Roadmap

The project is a ladder, not a verdict. Stage 0 measures each arm in its honest default, before anyone
tunes it; every later number is a distance from there.

## Stage 0 — the unoptimised triad

Three arms, each as it is actually deployed. **Not implemented.**

| arm | what it is |
| --- | --- |
| `grep` | ripgrep over the working tree. No index, no ranking, no query processing. |
| `bm25` | a lexical index built for code: identifier-aware analyzer, BM25 ranking, top-k |
| `hybrid` | a vector database in its shipped hybrid configuration — dense fused with its own sparse side |

Stage 0 compares products as deployed. The arms do not share a lexical stack, so a stage 0 gap is not
attributable to any single factor; attribution is what the ladder is for.

## Stage 1 — the optimisation ladder

Introduce optimisations one at a time, **to every arm they apply to**, and measure each as a delta
against stage 0. Where an optimisation cannot apply to an arm, that asymmetry is the finding.

Each must be an independent toggle, never a bundle, or a gain cannot be attributed.

| optimisation | `grep` | `bm25` | `hybrid` |
| --- | --- | --- | --- |
| query processing (natural language → pattern or terms) | its central cost | term extraction | multi-query, expansion |
| code-aware analyzer (camelCase, snake_case, identifiers) | `-w`, alternation | identifier tokenizer | the product's sparse side |
| index granularity (file / symbol / window) | line, by construction | tunable | the product's chunking |
| structural filter (path, extension, symbol kind) | `--glob` | field filter | metadata filter |
| context expansion around a hit | `-C` | neighbouring units | neighbouring chunks |
| reranking over top-k | applies | applies | applies |
| embedding model tier | — | — | only here — the asymmetry is the finding |
| fusion calibration (weights, RRF k) | — | — | only here — the asymmetry is the finding |

The expected result is convergence **in retrieval quality**, with the arms separating on the cost
panel. If the spread narrows at every rung, the conclusion is that the retrieval method is the default,
not the ceiling — a more useful claim than a winner.

## The cost panel

Reported next to quality at every rung, never folded into it. Each axis's metric is fixed before the
first run, on the same rule as δ.

| axis | measured as |
| --- | --- |
| cost | index build time, storage, embedding spend, query latency, spend per query |
| complexity | dependency count and transitive closure, runtime components, lines of code and config |
| maintenance | reindex cost per commit, incremental or full, staleness window, configuration surface |

**Freshness is measurable and is the axis the market recommendation ignores.** Replay a real commit
history over the corpus and record, per arm: what reindexing costs per commit, and how long the index
answers with plausible wrong results before it catches up. `grep` is current by construction at zero
cost, and that is a result, not a technicality.

## Open decisions, before any of it is runnable

Each one gates code, not just prose.

- **Corpus.** Which repository, at which commit. Needs enough size to separate the arms and enough
  obscurity that ground truth cannot be guessed from the query alone.
- **Retrieval unit.** File, symbol, or span with a declared overlap criterion. This is invariant 1 and
  it also fixes the shape of the ground truth, so it comes first.
- **Task set and ground truth.** Programmatic relevance over the frozen corpus. Queries have to be the
  kind a developer actually issues, or the benchmark measures a distribution nobody has.
- **δ, and the noise floor under it.** The equivalence margin, chosen for practical relevance, plus the
  spread between repeats of an identical cell. If the spread exceeds δ, nothing can be concluded in
  either direction until it comes down.
- **Which vector database.** Fixes the hybrid arm's chunking, sparse implementation and fusion, and
  therefore what stage 0 is a measurement of.
