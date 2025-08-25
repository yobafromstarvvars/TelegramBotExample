import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from sqlalchemy.ext.asyncio import AsyncSession
from .base import BaseDao
from supportbot.infrastructure.db import models
from sqlalchemy.dialects.mysql import insert
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger(LoggerNames.DATABASE)


class BotDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.ClientModel, session)


    async def connect_user_to_bot(self, user_id: int, bot_id: int) -> None:
        try:
            await self.session.execute(
                insert(models.UserToBotModel)
                .values(user_id=user_id, bot_id=bot_id)
            )
        except IntegrityError:
            logger.debug("User %s already connected to a bot %s" % (user_id, bot_id))







