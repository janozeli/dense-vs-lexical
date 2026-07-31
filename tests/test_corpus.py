from pathlib import Path

import pytest

from bench.corpus import CorpusError, Source, record, verify

SOURCE = Source("sample.txt", "https://example.invalid/sample.txt", "Sample")


def test_verify_accepts_what_record_wrote(tmp_path: Path) -> None:
    meta = record(SOURCE, b"one\ntwo\n", tmp_path)

    assert verify(SOURCE, tmp_path) == meta
    assert meta["bytes"] == 8
    assert meta["lines"] == 2


def test_verify_rejects_a_payload_that_changed_under_it(tmp_path: Path) -> None:
    record(SOURCE, b"one\ntwo\n", tmp_path)
    (tmp_path / SOURCE.filename).write_bytes(b"one\nTWO\n")

    with pytest.raises(CorpusError, match="does not match its provenance"):
        verify(SOURCE, tmp_path)


def test_verify_refuses_a_payload_with_no_provenance(tmp_path: Path) -> None:
    (tmp_path / SOURCE.filename).write_bytes(b"one\ntwo\n")

    with pytest.raises(CorpusError, match="no provenance"):
        verify(SOURCE, tmp_path)


def test_verify_reports_a_missing_payload_separately(tmp_path: Path) -> None:
    record(SOURCE, b"one\ntwo\n", tmp_path)
    (tmp_path / SOURCE.filename).unlink()

    with pytest.raises(CorpusError, match="not on disk"):
        verify(SOURCE, tmp_path)
