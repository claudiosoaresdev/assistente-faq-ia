from typing import Annotated

from fastapi import APIRouter, Depends

from assistente_faq.api.dependencies import get_ingest_service
from assistente_faq.api.schemas.repos import RepoCreate, RepoResponse
from assistente_faq.ingest.service import RepoIngestService

router = APIRouter(prefix="/repos", tags=["repos"])


@router.post("", status_code=201)
def create_repo(
    body: RepoCreate,
    service: Annotated[RepoIngestService, Depends(get_ingest_service)],
) -> RepoResponse:
    repo = service.ingest(body.url)
    return RepoResponse(repo_id=repo.repo_id, url=repo.url, commit_sha=repo.commit_sha)
