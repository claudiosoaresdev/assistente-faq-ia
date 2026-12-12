import json
from pathlib import Path

import pytest

from assistente_faq.ingest.adapters.json_store import METADATA_FILE, JsonRepoStore
from assistente_faq.ingest.models import IngestedRepo

REPO_ID = "a" * 32


def make_repo(tmp_path: Path) -> IngestedRepo:
    return IngestedRepo(
        repo_id=REPO_ID,
        url="https://github.com/org/repo",
        commit_sha="c" * 40,
        path=tmp_path / "repos" / REPO_ID,
    )


def test_should_save_and_get_repo(tmp_path: Path) -> None:
    store = JsonRepoStore(tmp_path / "repos")
    repo = make_repo(tmp_path)

    store.save(repo)

    assert store.get(REPO_ID) == repo


def test_should_write_metadata_json_in_repo_folder(tmp_path: Path) -> None:
    JsonRepoStore(tmp_path / "repos").save(make_repo(tmp_path))

    file = tmp_path / "repos" / REPO_ID / METADATA_FILE
    data = json.loads(file.read_text(encoding="utf-8"))
    assert data["commit_sha"] == "c" * 40


def test_should_return_none_for_unknown_id(tmp_path: Path) -> None:
    assert JsonRepoStore(tmp_path / "repos").get(REPO_ID) is None


@pytest.mark.parametrize("repo_id", ["../etc", "ABC", "a" * 31, "a" * 33])
def test_should_return_none_for_invalid_id(tmp_path: Path, repo_id: str) -> None:
    assert JsonRepoStore(tmp_path / "repos").get(repo_id) is None
