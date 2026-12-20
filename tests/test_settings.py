import pytest
from pydantic import ValidationError

from shrusmi.settings import Settings


def test_source_url_is_read_from_environment(monkeypatch):
    monkeypatch.setenv("SHRUSMI_SOURCE_URL", "http://docs-to-insight:8000")
    assert str(Settings(_env_file=None).source_url) == "http://docs-to-insight:8000/"


def test_invalid_source_url_fails_loudly(monkeypatch):
    monkeypatch.setenv("SHRUSMI_SOURCE_URL", "not a url")
    with pytest.raises(ValidationError):
        Settings(_env_file=None)
