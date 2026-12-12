from functools import lru_cache
from pathlib import Path

from assistente_faq.core.config import get_settings
from assistente_faq.ingest.adapters.git_fetcher import GitRepoFetcher
from assistente_faq.ingest.adapters.json_store import JsonRepoStore
from assistente_faq.ingest.service import RepoIngestService


def get_repos_dir() -> Path:
    return get_settings().data_dir / "repos"


def get_ingest_service() -> RepoIngestService:
    return _build_ingest_service()


@lru_cache
def _build_ingest_service() -> RepoIngestService:
    repos_dir = get_repos_dir()
    return RepoIngestService(GitRepoFetcher(), JsonRepoStore(repos_dir), repos_dir)
