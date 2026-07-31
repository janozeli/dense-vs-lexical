# Roadmap

The project is a ladder, not a verdict. Stage 0 measures each arm in its honest default, before anyone
tunes it; every later number is a distance from there.

Scoped to finish rather than to cover the space. Two rungs are in scope; the rest are listed as later
work so that what was skipped is visible instead of implied.

## Stage 0 — the unoptimised triad

Three arms, each as it is actually deployed, each answering from **one** query. **Not implemented.**

| arm | what it is |
| --- | --- |
| `grep` | ripgrep over the corpus. No index, no ranking, no query processing. |
| `bm25` | a lexical index built for this corpus: analyzer that keeps identifiers intact, BM25 ranking, top-k |
| `hybrid` | a vector database in its shipped hybrid configuration — dense fused with its own sparse side |

Two properties of stage 0 that the rest depends on:

- **Products, not factors.** The arms do not share a lexical stack, so a stage 0 gap is not attributable
  to any single factor. Attribution is what the ladder is for.
- **Single-shot.** The hybrid product ships as retrieve-then-answer; `grep` only works by iterating.
  Giving the loop to one and not the other decides the result in advance, so nobody gets it at stage 0.

Segmentation is *not* what stage 0 withholds. `bm25` over one undivided document is vacuous — with a
single document every present term carries the same IDF and there is nothing to rank — and `hybrid`
cannot produce a vector without chunking. Each arm therefore starts at the segmentation its product
ships with, and a *declared* decomposition is the first rung.

## Stage 1 — the ladder, in scope

One optimisation at a time, applied to **every arm it applies to**, each measured as a delta against
stage 0. Never bundled, or a gain cannot be attributed.

### Rung 1 — corpus decomposition

Split the corpus on a declared boundary and give the result to all three arms. This is the rung the
project exists to demonstrate, and it moves every arm rather than only the indexed ones: decomposition
hands `grep` path filtering, per-file narrowing and filename matching, which it does not have on an
undivided corpus.

The interesting outcome is not which arm wins but whether the *order* survives. If all three rise
together, the finding is that corpus engineering dominates retrieval method — a stronger claim than any
ranking of the three.

### Rung 2 — the agent loop

Let each arm issue queries iteratively, refining on what came back, instead of answering from one shot.
This turns the field's central anecdote — that agent persistence compensates for a simple tool — into a
measured delta, and it is the axis on which the two camps in the README disagree. Turns and tokens join
the cost panel here.

## The cost panel

Reported next to quality at every rung, never folded into it. Each axis's metric is fixed before the
first run, on the same rule as δ.

| axis | measured as |
| --- | --- |
| cost | index build time, storage, embedding spend, query latency, spend per query |
| complexity | dependency count and transitive closure, runtime components, lines of code and config |
| maintenance | reindex cost per revision, incremental or full, staleness window, configuration surface |

**Freshness is measurable and is the axis both camps skip.** Replay successive published revisions of
the corpus and record, per arm, what reindexing costs each time and how long the index answers with
plausible wrong results before it catches up. `grep` is current the moment the file is replaced, at zero
cost, and that is a result rather than a technicality.

Revisions are available: `bench/corpus.py` refuses a payload whose digest is not the recorded one, so a
moved upstream is detected rather than absorbed, and each detection is a revision boundary to measure
across.

## Open decisions, before any of it is runnable

Each gates code, not just prose.

- **Scoring unit.** Span granularity in the original corpus, and the overlap criterion that decides
  whether a returned span counts as a hit. This is invariant 1 and it fixes the shape of the ground
  truth, so it comes first.
- **Task set.** Queries of the kind someone actually issues against these docs, with ground truth
  computed over the frozen corpus — and hard enough that some arm fails. If every arm answers everything, the quality
  axis collapses and convergence becomes untestable by ceiling effect rather than demonstrated.
- **δ, and the noise floor under it.** The equivalence margin, chosen for practical relevance, plus the
  spread between repeats of an identical cell. If the spread exceeds δ, nothing can be concluded in
  either direction until it comes down.
- **Which vector database.** Fixes the hybrid arm's chunking, sparse implementation and fusion, and
  therefore what stage 0 is a measurement of.

## Later, and deliberately not now

Listed so that the scope cut is visible rather than silent. Each is a rung the design supports and this
run does not spend on.

| rung | `grep` | `bm25` | `hybrid` |
| --- | --- | --- | --- |
| query processing (natural language → pattern or terms) | its central cost | term extraction | multi-query, expansion |
| analyzer that keeps identifiers intact (`settings.json`, `PreToolUse`) | `-w`, alternation | identifier tokenizer | the product's sparse side |
| structural filter (section, heading depth, block kind) | `--glob` after decomposition | field filter | metadata filter |
| context expansion around a hit | `-C` | neighbouring units | neighbouring chunks |
| reranking over top-k | applies | applies | applies |
| corpus enrichment before indexing | — | applies | applies |
| embedding model tier | — | — | only here — the asymmetry is the finding |
| fusion calibration (weights, RRF k) | — | — | only here — the asymmetry is the finding |

A second corpus at realistic scale belongs here too: the single-file corpus is an experimental control,
and whether the conclusion survives scale is a separate question this run does not answer.
