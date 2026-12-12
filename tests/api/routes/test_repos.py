import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from assistente_faq.api.dependencies import get_ingest_service
from assistente_faq.ingest.adapters.git_fetcher import GitRepoFetcher
from assistente_faq.ingest.adapters.json_store import JsonRepoStore
from assistente_faq.ingest.models import ClonedRepo
from assistente_faq.ingest.ports import RepoFetcher
from assistente_faq.ingest.service import RepoIngestService
from assistente_faq.main import app

SHA = "b" * 40
URL = "https://github.com/org/repo"


class FakeFetcher:
    def __init__(self, error: Exception | None = None) -> None:
        self.error = error

    def fetch(self, url: str, destination: Path) -> ClonedRepo:
        if self.error is not None:
            raise self.error
        return ClonedRepo(url=url, commit_sha=SHA, path=destination)


@pytest.fixture
def client() -> Iterator[TestClient]:
    yield TestClient(app)
    app.dependency_overrides.clear()


def use_fetcher(fetcher: RepoFetcher, tmp_path: Path) -> None:
    repos_dir = tmp_path / "repos"
    service = RepoIngestService(fetcher, JsonRepoStore(repos_dir), repos_dir)
    app.dependency_overrides[get_ingest_service] = lambda: service


def test_should_return_201_with_repo_data(client: TestClient, tmp_path: Path) -> None:
    use_fetcher(FakeFetcher(), tmp_path)

    response = client.post("/repos", json={"url": URL})

    assert response.status_code == 201
    body = response.json()
    assert body["url"] == URL
    assert body["commit_sha"] == SHA
    assert body["repo_id"]


def test_should_return_422_for_invalid_url(client: TestClient, tmp_path: Path) -> None:
    use_fetcher(GitRepoFetcher(), tmp_path)

    response = client.post("/repos", json={"url": "http://github.com/org/repo"})

    assert response.status_code == 422


def test_should_return_422_when_clone_fails(client: TestClient, tmp_path: Path) -> None:
    error = subprocess.CalledProcessError(128, ["git"], stderr="secreto")
    use_fetcher(FakeFetcher(error=error), tmp_path)

    response = client.post("/repos", json={"url": URL})

    assert response.status_code == 422
    assert "secreto" not in response.text


def test_should_return_504_when_clone_times_out(client: TestClient, tmp_path: Path) -> None:
    error = subprocess.TimeoutExpired(["git"], timeout=120)
    use_fetcher(FakeFetcher(error=error), tmp_path)

    response = client.post("/repos", json={"url": URL})

    assert response.status_code == 504
