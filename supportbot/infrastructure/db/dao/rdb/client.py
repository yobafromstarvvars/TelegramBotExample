import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseDao

from supportbot.infrastructure.db import models
from supportbot.core.utils import exceptions
from supportbot.core.models import dto

from sqlalchemy.dialects.mysql import insert
from sqlalchemy import select, update, ScalarResult, Result
from sqlalchemy.exc import NoResultFound

logger = logging.getLogger(LoggerNames.DATABASE)


class ClientDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.ClientModel, session)


    async def get_client_by_id(self, id_: int) -> dto.Client | None:
        try:
            client = await self._get_by_id(id_)
        except NoResultFound:
            return None
        return client.to_dto()







