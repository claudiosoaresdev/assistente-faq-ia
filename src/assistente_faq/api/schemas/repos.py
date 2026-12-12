from pydantic import BaseModel


class RepoCreate(BaseModel):
    url: str


class RepoResponse(BaseModel):
    repo_id: str
    url: str
    commit_sha: str
