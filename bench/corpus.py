"""The frozen corpus and its provenance.

The corpus is fetched, not vendored: the payload under ``data/corpus/`` is ignored by git and the
``*.meta.json`` beside it is what gets committed. That only works if a refetch is reproducible, so
freezing a revision and reproducing it are different commands:

``fetch``    take a revision from upstream and record it. Deliberate — it changes the corpus.
``restore``  refetch and require the recorded digest. How another machine gets the same bytes.
``verify``   check the local payload against the recorded digest, without the network.

Upstream moving is a failure, not an update: ``restore`` refuses rather than silently handing a
running experiment a different corpus.
"""

from __future__ import annotations

import hashlib
import json
import sys
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import NamedTuple

CORPUS = Path(__file__).resolve().parent.parent / "data" / "corpus"

# urllib's default agent is refused by the docs host.
USER_AGENT = "Mozilla/5.0"


class Source(NamedTuple):
    filename: str
    url: str
    label: str


SOURCES: tuple[Source, ...] = (
    Source("claude-code-docs.md", "https://code.claude.com/docs/llms-full.txt", "Claude Code"),
)

Meta = dict[str, str | int]


class CorpusError(RuntimeError):
    """The corpus on disk is not the corpus that was frozen."""


def digest(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def meta_path(corpus_dir: Path, filename: str) -> Path:
    return corpus_dir / f"{filename}.meta.json"


def read_meta(corpus_dir: Path, filename: str) -> Meta:
    path = meta_path(corpus_dir, filename)
    if not path.exists():
        raise CorpusError(f"no provenance for {filename}; run `fetch` to freeze a revision")
    meta: Meta = json.loads(path.read_text(encoding="utf-8"))
    return meta


def download(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request) as response:
        payload: bytes = response.read()
    return payload


def record(source: Source, payload: bytes, corpus_dir: Path) -> Meta:
    """Write a payload and the provenance that pins it. No network."""
    corpus_dir.mkdir(parents=True, exist_ok=True)
    (corpus_dir / source.filename).write_bytes(payload)
    meta: Meta = {
        "filename": source.filename,
        "url": source.url,
        "label": source.label,
        "fetched_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "sha256": digest(payload),
        "bytes": len(payload),
        "lines": len(payload.splitlines()),
    }
    meta_path(corpus_dir, source.filename).write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return meta


def fetch(source: Source, corpus_dir: Path = CORPUS) -> Meta:
    """Take a revision from upstream and make it the frozen one."""
    return record(source, download(source.url), corpus_dir)


def restore(source: Source, corpus_dir: Path = CORPUS) -> Meta:
    """Refetch and require the recorded digest. Upstream drift fails here."""
    meta = read_meta(corpus_dir, source.filename)
    payload = download(source.url)
    actual = digest(payload)
    if actual != meta["sha256"]:
        raise CorpusError(
            f"{source.filename} upstream has moved since {meta['fetched_at']}: "
            f"recorded {meta['sha256']}, fetched {actual}. "
            f"Results are pinned to the recorded revision — `fetch` only if you mean to reprovision."
        )
    (corpus_dir / source.filename).write_bytes(payload)
    return meta


def verify(source: Source, corpus_dir: Path = CORPUS) -> Meta:
    """Check the local payload against its provenance, offline."""
    meta = read_meta(corpus_dir, source.filename)
    payload_path = corpus_dir / source.filename
    if not payload_path.exists():
        raise CorpusError(f"{source.filename} is not on disk; run `restore` to fetch the frozen revision")
    actual = digest(payload_path.read_bytes())
    if actual != meta["sha256"]:
        raise CorpusError(
            f"{source.filename} does not match its provenance: recorded {meta['sha256']}, on disk {actual}"
        )
    return meta


COMMANDS = {"fetch": fetch, "restore": restore, "verify": verify}


def main(argv: list[str]) -> int:
    if len(argv) != 1 or argv[0] not in COMMANDS:
        print(f"usage: python -m bench.corpus {{{'|'.join(COMMANDS)}}}", file=sys.stderr)
        return 2
    command = COMMANDS[argv[0]]
    for source in SOURCES:
        try:
            meta = command(source)
        except CorpusError as error:
            print(f"{source.filename}: {error}", file=sys.stderr)
            return 1
        print(f"{source.filename}  {meta['sha256']}  {meta['bytes']} bytes  {meta['lines']} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
