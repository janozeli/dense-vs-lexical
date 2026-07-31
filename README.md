# dense-vs-lexical

**Two camps reached opposite conclusions about retrieval, neither measured what it costs, and neither
ran on the other's corpus. This measures both on code, with the bill attached.**

Coding tools spent 2025 and 2026 tearing out vector search and replacing it with grep. Retrieval
research spent the same period showing that a lexical index, worked on hard enough, beats dense
retrievers outright. One camp concluded *let the agent search repeatedly with a dumb tool*; the other
concluded *do the work up front and search once*. Both are arguments about the same thing, and the
public evidence for each is a leaderboard position or a quality table — never what the thing costs to
build, run and keep current.

This repository is the measurement, not the answer. **There are no results yet.** See *Status*.

## The three arms

`dense` in the repository name is the public label for the hybrid arm — the binary people argue about.

| arm | what it is |
| --- | --- |
| `grep` | ripgrep over the corpus. No index, no ranking, no query processing. The floor. |
| `bm25` | a lexical index built for code: identifier-aware analyzer, BM25 ranking |
| `hybrid` | a vector database in its shipped hybrid configuration — dense fused with its own sparse side |

**Stage 0 compares products as deployed, not factors.** The hybrid arm keeps the vector database's own
lexical stack instead of sharing the `bm25` arm's index, because that is the thing a team actually
adopts. It also constrains what the gap means — see *What this can and cannot claim*.

**Steelman, aimed at the arm expected to lose.** `hybrid` gets a current embedding model, chunking
appropriate to code, and a calibrated fusion. A weak hybrid would produce the hypothesis by
construction and the null would be worth nothing.

## Hypothesis, registered before the run

`bm25` reaches `hybrid` on retrieval quality within a margin δ fixed in advance, and the arms separate
on cost, complexity and maintenance instead.

It is written here before any measurement because it is a **null** result. A null found after the fact
is indistinguishable from a null that was aimed at, and "no difference" is not demonstrated by failing
to find one. δ and the noise floor are declared before the first run; any difference smaller than the
spread between repeats of an identical cell is unmeasurable and is reported as such rather than read.

## Design decisions, and what each one buys

- **Single-file corpus, as an experimental control.** Splitting a corpus into files hands the lexical
  arms a signal — path and filename matching, `--glob`, per-file narrowing — and hands the vector
  database its chunk boundaries for free. Starting from one file removes that signal from every arm at
  once, so decomposition becomes a measured rung instead of a hidden advantage. It also makes the
  starting point *conservative* for the hypothesis: it takes away what helps `grep` most.
- **Indexing unit varies, scoring unit does not.** How each arm cuts the corpus is part of what is
  under test. How relevance is judged cannot be: every arm's output is normalised to spans in the
  original corpus before scoring, and the ground truth lives in those same coordinates. It buys two
  things: deltas along the ladder stay comparable to each other, and a rung never invalidates the
  answers — so the ground truth is authored once and every rung re-runs only the machinery.
- **Stage 0 is single-shot; the agent loop is a rung.** The hybrid product ships as retrieve-then-answer
  and `grep` only works by iterating, so granting the loop to one and not the other would be a straw
  man in both directions. All three start at one query, and iteration is then given to all three. That
  turns *agent persistence compensates for a simple tool* — the field's central anecdote — into a
  measured delta.
- **No LLM judge.** Success is decided against ground truth computed over the frozen corpus.
- **The corpus is frozen, and says where it came from.** Vendored with source URL, revision, fetch date
  and sha256. No arm is ever run against a moving corpus — except in the freshness measurement, where
  the movement is the thing being measured.
- **Determinism.** Fixed seeds, sorted iteration order, pinned model versions. A trial that cannot be
  reproduced is not evidence.
- **Every published figure is recomputable from the traces.** Each query, ranking, timing and cost is
  written to JSONL under `runs/`, and any number in this README has to be derivable from those alone,
  by someone who does not trust them.

## What this can and cannot claim

Sustainable:

- **`hybrid` vs. `bm25`** — whether the off-the-shelf hybrid product beats lexical search built for
  code, on this corpus and this task set. That is the adoption question.
- **`bm25` vs. `grep`** — what ranking and query processing add over plain substring matching.
- **The price of each**, on the panel below.

Out of reach, and stated so no reader infers it:

- **Anything about dense retrieval in isolation.** There is no dense-only arm. A gap between `hybrid`
  and `bm25` accumulates analyzer, chunking, top-k and fusion along with the dense signal; it is not
  the contribution of the embeddings.
- **Redundancy vs. inertia.** If the dense half adds nothing, this design cannot say whether it found
  the same spans the lexical side already had, or found nothing.
- **Generalisation beyond code**, and beyond one corpus at one scale.

## Convergence is claimed on quality only

The ladder in [ROADMAP.md](ROADMAP.md) introduces one optimisation at a time, to every arm it applies
to, measured as a delta against stage 0. The expected shape is convergence in **retrieval quality**,
with the arms separating on what they cost to run and to keep running:

| axis | measured as |
| --- | --- |
| cost | index build time, storage, embedding spend, query latency, spend per query |
| complexity | dependency count and transitive closure, runtime components, lines of code and config |
| maintenance | reindex cost per commit, incremental or full, staleness window, configuration surface |

Cost axes are reported next to quality and never folded into it. Each has its metric declared before
the run, on the same rule as δ.

**Freshness is the axis both camps skip.** Code changes every commit. `grep` is current by construction
at zero cost; an index is stale from the moment it is built, and a stale index answers with plausible
wrong results rather than with no results.

## Prior art

Cited because a reader will find it in one search, and because the gap between these two is the reason
this repo exists.

- **The coding tools moved off vectors.** Through 2025–2026, Claude Code was reported to have replaced
  its embedding pipeline, vector store and chunking heuristics with grep, with Cursor, Windsurf, Cline,
  Devin and Sourcegraph Amp reported to have made equivalent moves. The most substantive public account
  is Colin Flaherty's on the Augment SWE-Bench agent: grep and find were sufficient, and embedding
  retrieval was not the bottleneck. It is observational — a leaderboard position, not a controlled
  comparison — and he states the limits himself: SWE-Bench repositories are smaller than real ones, and
  embeddings still earn their place on very large codebases and unstructured content.
- **The research moved the other way.** [SIRA](https://github.com/facebookresearch/sira) (Meta, 2026)
  collapses multi-round exploratory search into a *single* weighted BM25 call, using an LLM at
  inference time to enrich documents and expand queries, and reports beating dense retrievers, learned
  sparse retrievers and LLM search agents across BEIR and BrowseComp-Wikipedia. It is strong supporting
  evidence that a well-worked lexical index is competitive — on natural-language corpora, scored on
  quality alone.
- **What neither gives you.** The two are not comparable: different corpora, different metrics, no cost
  accounting on either side. Nobody has run the iterating agent and the collapsed single call against
  the same code corpus with build, query and freshness costs reported beside the quality.

## Reproduce

Nothing to run yet. Quality gate:

```bash
uv run ruff check . && uv run mypy bench && uv run pytest
```

## Status

Scoped to finish. Anything not listed is deliberately out.

- [x] Corpus: one file, fetched rather than vendored, pinned by sha256 (`uv run python -m bench.corpus`)
- [ ] Scoring unit: spans in the original corpus, with a declared overlap criterion
- [ ] Task set with ground truth computed over the frozen corpus, containing tasks some arm fails
- [ ] δ declared, and the noise floor measured across repeats
- [ ] Stage 0: three arms, single-shot, at their honest defaults
- [ ] Cost, complexity and maintenance panel per arm
- [ ] Rung 1: corpus decomposition, applied to all three
- [ ] Rung 2: the agent loop, applied to all three
- [ ] Findings that did not survive scrutiny, written up rather than dropped
