from pathlib import Path
from typing import Protocol

from assistente_faq.ingest.models import ClonedRepo


class RepoFetcher(Protocol):
    def fetch(self, url: str, destination: Path) -> ClonedRepo: ...
