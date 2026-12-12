import uuid
from pathlib import Path

from assistente_faq.ingest.models import IngestedRepo
from assistente_faq.ingest.ports import RepoFetcher


class RepoIngestService:
    def __init__(self, fetcher: RepoFetcher, data_dir: Path) -> None:
        self._fetcher = fetcher
        self._repos_dir = data_dir / "repos"

    def ingest(self, url: str) -> IngestedRepo:
        repo_id = uuid.uuid4().hex
        self._repos_dir.mkdir(parents=True, exist_ok=True)
        destination = self._repos_dir / repo_id
        cloned = self._fetcher.fetch(url, destination)
        return IngestedRepo(
            repo_id=repo_id,
            url=cloned.url,
            commit_sha=cloned.commit_sha,
            path=cloned.path,
        )
