from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.routes import auth, courses, enrollments, health, progress, resources, videos
from app.auth.deps import require_user

public_router = APIRouter()
public_router.include_router(health.router)
public_router.include_router(auth.router)

api_router = APIRouter(prefix="/api/v1", dependencies=[Depends(require_user)])
api_router.include_router(courses.router)
api_router.include_router(enrollments.router)
api_router.include_router(videos.router)
api_router.include_router(progress.router)
api_router.include_router(resources.router)

root_router = APIRouter()
root_router.include_router(public_router)
root_router.include_router(api_router)
