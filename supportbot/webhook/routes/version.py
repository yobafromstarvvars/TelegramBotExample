from dishka.integrations.fastapi import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter

from supportbot.common import Paths


def get_version_route():
    return "In development"


def setup() -> APIRouter:
    router = APIRouter()
    router.add_api_route("/version", get_version_route)
    return router
