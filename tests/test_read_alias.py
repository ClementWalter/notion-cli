#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pytest==9.1.1",
#     "requests==2.34.2",
#     "click==8.4.2",
#     "pycryptodome==3.23.0",
#     "pyyaml==6.0.3",
# ]
#
# [tool.uv]
# exclude-newer = "2026-10-27T00:00:00Z"
# ///
"""`read` is a hidden alias of `page`: agents guess it, --help does not list it. No network."""

import json
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import notion_cli as cli  # noqa: E402

PAGE_ID = "12345678-90ab-cdef-1234-567890abcdef"


class StubApi:
    """Answers `block` with a fixed record, as the v3 API would."""

    def block(self, pid):
        return {"id": pid, "alive": True}


@pytest.fixture
def api(monkeypatch):
    monkeypatch.setattr(cli, "api_or_die", lambda: StubApi())


def test_read_renders_the_page_record(api):
    result = CliRunner().invoke(cli.cli, ["read", PAGE_ID, "--raw"])
    assert json.loads(result.output) == {"id": PAGE_ID, "alive": True}


def test_read_is_not_listed_in_help():
    assert "  read " not in CliRunner().invoke(cli.cli, ["--help"]).output


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, *sys.argv[1:]]))
