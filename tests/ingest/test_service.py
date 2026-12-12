from pathlib import Path

from assistente_faq.ingest.adapters.json_store import JsonRepoStore
from assistente_faq.ingest.models import ClonedRepo
from assistente_faq.ingest.service import RepoIngestService

URL = "https://github.com/org/repo"
SHA = "a" * 40


class FakeFetcher:
    def __init__(self) -> None:
        self.calls: list[tuple[str, Path]] = []

    def fetch(self, url: str, destination: Path) -> ClonedRepo:
        self.calls.append((url, destination))
        return ClonedRepo(url=url, commit_sha=SHA, path=destination)


def make_service(tmp_path: Path, fetcher: FakeFetcher) -> RepoIngestService:
    repos_dir = tmp_path / "repos"
    return RepoIngestService(fetcher, JsonRepoStore(repos_dir), repos_dir)


def test_should_clone_into_data_dir_repos(tmp_path: Path) -> None:
    fetcher = FakeFetcher()

    make_service(tmp_path, fetcher).ingest(URL)

    _, destination = fetcher.calls[0]
    assert destination.parent == tmp_path / "repos"
    assert (tmp_path / "repos").is_dir()


def test_should_generate_repo_id_matching_destination(tmp_path: Path) -> None:
    result = make_service(tmp_path, FakeFetcher()).ingest(URL)

    assert result.repo_id
    assert result.path.name == result.repo_id


def test_should_generate_unique_repo_ids(tmp_path: Path) -> None:
    service = make_service(tmp_path, FakeFetcher())

    first = service.ingest(URL)
    second = service.ingest(URL)

    assert first.repo_id != second.repo_id


def test_should_pass_url_to_fetcher(tmp_path: Path) -> None:
    fetcher = FakeFetcher()

    make_service(tmp_path, fetcher).ingest(URL)

    assert fetcher.calls[0][0] == URL


def test_should_return_ingested_repo_with_sha(tmp_path: Path) -> None:
    result = make_service(tmp_path, FakeFetcher()).ingest(URL)

    assert result.url == URL
    assert result.commit_sha == SHA


def test_should_save_repo_metadata_after_clone(tmp_path: Path) -> None:
    service = make_service(tmp_path, FakeFetcher())

    result = service.ingest(URL)

    assert JsonRepoStore(tmp_path / "repos").get(result.repo_id) == result
