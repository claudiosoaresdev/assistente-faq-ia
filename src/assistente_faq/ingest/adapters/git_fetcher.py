import os
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from assistente_faq.ingest.models import ClonedRepo

CLONE_TIMEOUT_SECONDS = 120


class GitRepoFetcher:
    def fetch(self, url: str, destination: Path) -> ClonedRepo:
        self._validate_url(url)

        subprocess.run(
            ["git", "clone", "--depth", "1", "--", url, str(destination)],
            check=True,
            capture_output=True,
            text=True,
            timeout=CLONE_TIMEOUT_SECONDS,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )

        result = subprocess.run(
            ["git", "-C", str(destination), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )

        return ClonedRepo(url=url, commit_sha=result.stdout.strip(), path=destination)

    @staticmethod
    def _validate_url(url: str) -> None:
        parsed = urlparse(url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError(f"URL inválida: use https:// ({url!r})")
