from pathlib import Path

import pytest

from assistente_faq.core.config import Settings, get_settings


@pytest.fixture(autouse=True)
def isolate_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    for var in ("GEMINI_API_KEY", "GEMINI_MODEL", "DATA_DIR"):
        monkeypatch.delenv(var, raising=False)
    get_settings.cache_clear()


def test_should_read_values_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste")
    monkeypatch.setenv("GEMINI_MODEL", "modelo-teste")
    monkeypatch.setenv("DATA_DIR", "outra-pasta")

    settings = Settings()

    assert settings.gemini_api_key.get_secret_value() == "chave-teste"
    assert settings.gemini_model == "modelo-teste"
    assert settings.data_dir == Path("outra-pasta")


def test_should_use_defaults_when_variables_are_missing() -> None:
    settings = Settings()

    assert settings.gemini_model == ""
    assert settings.data_dir == Path("data")


def test_should_mask_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "chave-secreta")

    settings = Settings()

    assert str(settings.gemini_api_key) == "**********"
    assert "chave-secreta" not in repr(settings)


def test_should_return_cached_instance() -> None:
    assert get_settings() is get_settings()
