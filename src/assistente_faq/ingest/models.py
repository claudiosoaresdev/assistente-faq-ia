from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ClonedRepo:
    url: str
    commit_sha: str
    path: Path


@dataclass(frozen=True)
class IngestedRepo:
    repo_id: str
    url: str
    commit_sha: str
    path: Path
