from pathlib import Path

import pytest

from app.config import Settings


def test_documented_path_precedes_legacy_path(monkeypatch):
    monkeypatch.delenv("REGRAVA_DB_PATH", raising=False)
    monkeypatch.setenv("REGRAVA_DATABASE_PATH", "legacy.db")
    assert Settings().DATABASE_PATH == Path("legacy.db")
    monkeypatch.setenv("REGRAVA_DB_PATH", "/tmp/custom.db")
    assert Settings().DATABASE_PATH == Path("/tmp/custom.db")


@pytest.mark.parametrize("value", [None, "", "abc", "-5", "0", "42"])
def test_scanner_limits(monkeypatch, value):
    for key in ("MAX_FILE_SIZE_BYTES", "MAX_DIFF_FILES", "SUBPROCESS_TIMEOUT_SECONDS"):
        if value is None:
            monkeypatch.delenv(f"REGRAVA_{key}", raising=False)
        else:
            monkeypatch.setenv(f"REGRAVA_{key}", value)
    settings = Settings()
    expected = (42, 42, 42) if value == "42" else (1_048_576, 500, 20)
    assert (settings.MAX_FILE_SIZE_BYTES, settings.MAX_DIFF_FILES, settings.COMMAND_TIMEOUT_SECONDS) == expected
