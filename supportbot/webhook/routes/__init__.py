from fastapi import APIRouter
from . import version

def setup() -> APIRouter:
    router = APIRouter()
    router.include_router(version.setup())
    return router