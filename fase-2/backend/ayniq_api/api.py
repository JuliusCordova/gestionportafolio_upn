"""Read-only AYNIQ API first vertical slice. Not a deployed service."""
from dataclasses import asdict
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from .auth import IdentityVerifier, default_verifier, resolve_actor
from .firestore_adapter import InvalidStoredRecord
from .domain import (
    InMemoryPrincipalRepository, InMemoryProjectRepository,
    Principal, PrincipalRepository, Project, ProjectRepository,
    ScopeDenied, authorized_project, authorized_projects,
)


class ProjectResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    project_id: str
    name: str
    status: str
    project_manager_id: str
    sponsor_id: str
    progress_reported_pct: int | None = Field(ge=0, le=100)
    revision: int = Field(ge=1)


class ProjectList(BaseModel):
    items: list[ProjectResponse]
    next_cursor: str | None


class MeResponse(BaseModel):
    user_id: str
    permissions: list[str]
    project_scopes: list[str]


def create_app(
    projects: ProjectRepository | None = None,
    principals: PrincipalRepository | None = None,
    verifier: IdentityVerifier | None = None,
) -> FastAPI:
    """Inject mocks only in tests. Default stores are empty; auth fails closed."""
    project_repo = projects if projects is not None else InMemoryProjectRepository()
    principal_repo = principals if principals is not None else InMemoryPrincipalRepository()
    identity = verifier if verifier is not None else default_verifier()
    app = FastAPI(title="AYNIQ API", version="0.2.0")

    @app.exception_handler(InvalidStoredRecord)
    def invalid_store_record(_: Request, exc: InvalidStoredRecord):
        # Avoid exposing persisted private values or field names to the client.
        return JSONResponse(status_code=503, content={"detail": "Project data temporarily unavailable"})

    def actor_from_bearer(authorization: Annotated[str | None, Header()] = None) -> Principal:
        if not authorization:
            raise HTTPException(status_code=401, detail="Missing bearer token")
        parts = authorization.split()
        if len(parts) != 2 or parts[0].lower() != "bearer" or not parts[1]:
            raise HTTPException(status_code=401, detail="Invalid authorization header")
        return resolve_actor(parts[1], identity, principal_repo)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "ayniq-api"}

    @app.get("/api/v1/me", response_model=MeResponse)
    def me(actor: Annotated[Principal, Depends(actor_from_bearer)]) -> MeResponse:
        return MeResponse(user_id=actor.user_id,
                          permissions=sorted(actor.permissions),
                          project_scopes=sorted(actor.project_scopes))

    @app.get("/api/v1/projects", response_model=ProjectList)
    def list_projects(
        actor: Annotated[Principal, Depends(actor_from_bearer)],
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
    ) -> ProjectList:
        try:
            result = authorized_projects(actor, project_repo)
        except ScopeDenied as exc:
            raise HTTPException(status_code=403, detail="Access denied") from exc
        # Deterministic bounded view, not a claim of cursor pagination.
        ordered = sorted(result, key=lambda p: p.project_id)
        return ProjectList(items=[ProjectResponse(**asdict(p)) for p in ordered[:limit]],
                           next_cursor=None)

    @app.get("/api/v1/projects/{project_id}", response_model=ProjectResponse)
    def get_project(
        project_id: str,
        actor: Annotated[Principal, Depends(actor_from_bearer)],
    ) -> ProjectResponse:
        try:
            project = authorized_project(actor, project_repo, project_id)
        except ScopeDenied as exc:
            raise HTTPException(status_code=403, detail="Access denied") from exc
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found")
        return ProjectResponse(**asdict(project))

    return app


# For deployed entrypoint: do not instantiate auth at import if config missing.
# Run: uvicorn ayniq_api.server:app
