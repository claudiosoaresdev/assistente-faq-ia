from pathlib import Path
from typing import Protocol

from assistente_faq.ingest.models import ClonedRepo, IngestedRepo


class RepoFetcher(Protocol):
    def fetch(self, url: str, destination: Path) -> ClonedRepo: ...


class RepoStore(Protocol):
    def save(self, repo: IngestedRepo) -> None: ...

    def get(self, repo_id: str) -> IngestedRepo | None: ...
