from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class ClonedRepo:
    url: str
    commit_sha: str
    path: Path


class RepoFetcher(Protocol):
    def fetch(self, url: str, destination: Path) -> ClonedRepo: ...
