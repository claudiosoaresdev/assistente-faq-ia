import subprocess
from pathlib import Path
from typing import Any

import pytest

from assistente_faq.ingest.adapters.git_fetcher import GitRepoFetcher
from assistente_faq.ingest.models import ClonedRepo

FAKE_SHA = "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2"


class FakeRun:
    """Substitui subprocess.run: registra as chamadas e devolve respostas prontas."""

    def __init__(self, fail_on_clone: bool = False) -> None:
        self.calls: list[tuple[list[str], dict[str, Any]]] = []
        self.fail_on_clone = fail_on_clone

    def __call__(self, args: list[str], **kwargs: Any) -> subprocess.CompletedProcess[str]:
        self.calls.append((args, kwargs))
        if args[1] == "clone" and self.fail_on_clone:
            raise subprocess.CalledProcessError(returncode=128, cmd=args)
        stdout = f"{FAKE_SHA}\n" if "rev-parse" in args else ""
        return subprocess.CompletedProcess(args=args, returncode=0, stdout=stdout)


@pytest.fixture
def fake_run(monkeypatch: pytest.MonkeyPatch) -> FakeRun:
    fake = FakeRun()
    monkeypatch.setattr("assistente_faq.ingest.adapters.git_fetcher.subprocess.run", fake)
    return fake


@pytest.mark.parametrize(
    "url",
    [
        "http://github.com/fastapi/fastapi",
        "file:///etc/passwd",
        "git@github.com:fastapi/fastapi.git",
        "ssh://github.com/fastapi/fastapi",
        "/tmp/repo-local",
        "https://",
    ],
)
def test_should_reject_non_https_url(url: str, fake_run: FakeRun, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="https"):
        GitRepoFetcher().fetch(url, tmp_path / "repo")

    assert fake_run.calls == []


def test_should_return_cloned_repo_with_commit_sha(fake_run: FakeRun, tmp_path: Path) -> None:
    url = "https://github.com/fastapi/fastapi"
    destination = tmp_path / "repo"

    result = GitRepoFetcher().fetch(url, destination)

    assert result == ClonedRepo(url=url, commit_sha=FAKE_SHA, path=destination)


def test_should_clone_shallow_without_shell(fake_run: FakeRun, tmp_path: Path) -> None:
    url = "https://github.com/fastapi/fastapi"
    destination = tmp_path / "repo"

    GitRepoFetcher().fetch(url, destination)

    clone_args, clone_kwargs = fake_run.calls[0]
    assert clone_args == ["git", "clone", "--depth", "1", "--", url, str(destination)]
    assert clone_kwargs.get("shell") is not True
    assert clone_kwargs["timeout"] > 0


def test_should_disable_git_credential_prompt(fake_run: FakeRun, tmp_path: Path) -> None:
    GitRepoFetcher().fetch("https://github.com/fastapi/fastapi", tmp_path / "repo")

    _, clone_kwargs = fake_run.calls[0]
    assert clone_kwargs["env"]["GIT_TERMINAL_PROMPT"] == "0"


def test_should_propagate_clone_failure(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(
        "assistente_faq.ingest.adapters.git_fetcher.subprocess.run", FakeRun(fail_on_clone=True)
    )

    with pytest.raises(subprocess.CalledProcessError):
        GitRepoFetcher().fetch("https://github.com/x/nao-existe", tmp_path / "repo")
