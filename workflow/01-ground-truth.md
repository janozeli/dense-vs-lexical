# Stage 01 — Ground truth

Authoring the task set and the spans that answer it. This is what the whole benchmark inherits, and
what nothing downstream can repair.

## Inputs

- **Layer 3** — [README.md](../README.md), *Design decisions* and *What this can and cannot claim*: the
  scoring-unit rule, the no-LLM-judge rule, and the requirement that the task set contain tasks some arm
  fails.
- **Layer 3** — [ROADMAP.md](../ROADMAP.md), *Open decisions*: the parameters this step is required to
  fix.
- **Layer 4** — `data/corpus/` at its frozen revision, with `*.meta.json`.

## Process

One transformation: from a frozen corpus to a set of tasks with the spans that answer each.

Fix and record, before authoring any task — these are the open parameters, and the artifact is invalid
without them:

- **Span granularity.** What a unit of relevance is in the original corpus: a line range, a character
  range, a syntactic construct.
- **Overlap criterion.** When a returned span counts as a hit against a target span — the threshold, and
  whether it is measured on the target, on the return, or symmetrically.
- **Grading rule.** How per-task success is decided from hits, given that a task may have several
  answering spans.

Constraints:

- Coordinates are in the **original** corpus, never in units a rung produces. This is what keeps a rung
  from invalidating this artifact.
- Ground truth is computed or verified against the corpus, not asserted from memory. No LLM judge.
- Queries are the kind someone actually issues against these docs — a configuration key half
  remembered, a behaviour described in their own words, a flag whose exact name they do not have. A
  task set drawn from what is easy to grade measures a distribution nobody has.
- The set must contain tasks that a plain substring search fails. A task every arm answers carries no
  information about retrieval and inflates every arm's score equally.

Acceptance criteria:

- Every task's answering spans are reachable in the frozen corpus at the recorded coordinates.
- At least one task is expected to fail for at least one arm, with the reason stated.
- The three parameters above appear in the artifact, not only in prose here.

## Outputs

- `data/ground-truth.jsonl` — one record per task: id, query, answering spans in original coordinates,
  and the grading rule's parameters.
- `data/ground-truth.meta.json` — the three fixed parameters, the corpus revision they were authored
  against, and the reasoning for each choice.

## Review gate A

Stop after writing both files. The reviewer accepts, edits, or sends this step back before any index is
built or any query is issued. Everything downstream inherits what is accepted here, and no amount of
re-scoring recovers a task set that measures the wrong thing.
