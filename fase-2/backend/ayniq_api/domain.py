"""Framework-independent project read contracts and authorization rules."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Principal:
    user_id: str
    permissions: frozenset[str]
    project_scopes: frozenset[str]
    active: bool = True


@dataclass(frozen=True)
class Project:
    project_id: str
    name: str
    status: str
    project_manager_id: str
    sponsor_id: str
    progress_reported_pct: int | None
    revision: int


class ProjectRepository(Protocol):
    def find_by_id(self, project_id: str) -> Project | None: ...
    def list_by_ids(self, project_ids: frozenset[str]) -> tuple[Project, ...]: ...


class PrincipalRepository(Protocol):
    def get_by_subject(self, subject: str) -> Principal | None: ...


class InMemoryProjectRepository:
    """Only for isolated unit/integration tests; no real records."""
    def __init__(self, projects: tuple[Project, ...] = ()):
        self._projects = {p.project_id: p for p in projects}

    def find_by_id(self, project_id: str) -> Project | None:
        return self._projects.get(project_id)

    def list_by_ids(self, project_ids: frozenset[str]) -> tuple[Project, ...]:
        return tuple(self._projects[key] for key in sorted(project_ids) if key in self._projects)


class InMemoryPrincipalRepository:
    def __init__(self, principals: tuple[Principal, ...] = ()):
        self._principals = {p.user_id: p for p in principals}

    def get_by_subject(self, subject: str) -> Principal | None:
        return self._principals.get(subject)


class ScopeDenied(Exception):
    pass


def authorized_projects(actor: Principal, repo: ProjectRepository) -> tuple[Project, ...]:
    if not actor.active or "project:read" not in actor.permissions:
        raise ScopeDenied()
    # Always filter in the application service BEFORE serialization.
    return repo.list_by_ids(actor.project_scopes)


def authorized_project(actor: Principal, repo: ProjectRepository, project_id: str) -> Project | None:
    if not actor.active or "project:read" not in actor.permissions:
        raise ScopeDenied()
    # Never retrieve/return private fields to unauthorized actors.
    if project_id not in actor.project_scopes:
        return None
    return repo.find_by_id(project_id)
