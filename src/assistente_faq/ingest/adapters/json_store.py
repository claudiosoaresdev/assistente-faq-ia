import json
import re
from pathlib import Path

from assistente_faq.ingest.models import IngestedRepo

METADATA_FILE = "metadata.json"
REPO_ID_PATTERN = re.compile(r"[0-9a-f]{32}")


class JsonRepoStore:
    def __init__(self, repos_dir: Path) -> None:
        self._repos_dir = repos_dir

    def save(self, repo: IngestedRepo) -> None:
        folder = self._repos_dir / repo.repo_id
        folder.mkdir(parents=True, exist_ok=True)
        data = {
            "repo_id": repo.repo_id,
            "url": repo.url,
            "commit_sha": repo.commit_sha,
            "path": str(repo.path),
        }
        (folder / METADATA_FILE).write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def get(self, repo_id: str) -> IngestedRepo | None:
        # Só aceita o formato gerado pelo service: evita caminhos como "../".
        if not REPO_ID_PATTERN.fullmatch(repo_id):
            return None
        file = self._repos_dir / repo_id / METADATA_FILE
        if not file.is_file():
            return None
        data = json.loads(file.read_text(encoding="utf-8"))
        return IngestedRepo(
            repo_id=data["repo_id"],
            url=data["url"],
            commit_sha=data["commit_sha"],
            path=Path(data["path"]),
        )
