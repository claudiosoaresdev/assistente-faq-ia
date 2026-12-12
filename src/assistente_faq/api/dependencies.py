from functools import lru_cache

from assistente_faq.core.config import get_settings
from assistente_faq.ingest.adapters.git_fetcher import GitRepoFetcher
from assistente_faq.ingest.ports import RepoFetcher
from assistente_faq.ingest.service import RepoIngestService


def get_repo_fetcher() -> RepoFetcher:
    return GitRepoFetcher()


def get_ingest_service() -> RepoIngestService:
    return _build_ingest_service()


@lru_cache
def _build_ingest_service() -> RepoIngestService:
    return RepoIngestService(get_repo_fetcher(), get_settings().data_dir)
