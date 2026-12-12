import uuid
from pathlib import Path

from assistente_faq.ingest.models import IngestedRepo
from assistente_faq.ingest.ports import RepoFetcher, RepoStore


class RepoIngestService:
    def __init__(self, fetcher: RepoFetcher, store: RepoStore, repos_dir: Path) -> None:
        self._fetcher = fetcher
        self._store = store
        self._repos_dir = repos_dir

    def ingest(self, url: str) -> IngestedRepo:
        repo_id = uuid.uuid4().hex
        self._repos_dir.mkdir(parents=True, exist_ok=True)
        destination = self._repos_dir / repo_id
        cloned = self._fetcher.fetch(url, destination)
        repo = IngestedRepo(
            repo_id=repo_id,
            url=cloned.url,
            commit_sha=cloned.commit_sha,
            path=cloned.path,
        )
        self._store.save(repo)
        return repo
