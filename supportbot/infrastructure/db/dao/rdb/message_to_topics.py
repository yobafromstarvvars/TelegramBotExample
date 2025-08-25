import logging

from sqlalchemy.ext.asyncio import AsyncSession

from supportbot.core.models import dto
from supportbot.infrastructure.logger.config.models.enum import LoggerNames
from .base import BaseDao
from supportbot.infrastructure.db import models
from sqlalchemy import text, select, ScalarResult
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.dialects.mysql import insert

from typing import List

from sqlalchemy.exc import NoResultFound, IntegrityError


logger = logging.getLogger(LoggerNames.DATABASE)


class MessageToTopicsDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.MessageToTopicModel, session)

    async def upsert_topic_messages(
        self,
        tg_msgs: List[dto.TgMessage],
    ) -> List[dto.TgMessage]:
        logger.debug("Upserting topic messages", extra={"tg_msgs": tg_msgs})
        data = [
            {
                "topic_id": tg_msg.topic.db_id if tg_msg.topic is not None else None,
                "message_id": tg_msg.message.id,
                "telegram_id": tg_msg.id,
                "reply_to_telegram_id": tg_msg.reply_to_tg_message.id if tg_msg.reply_to_tg_message else None,
                "telegram_created_at": tg_msg.tg_created_at,
                "telegram_updated_at": tg_msg.tg_updated_at,
            } for tg_msg in tg_msgs
        ]
        stmt = (
            insert(models.MessageToTopicModel)
            .values(data)
        )
        on_duplicate_key_stmt = stmt.on_duplicate_key_update(
            telegram_updated_at=stmt.inserted.telegram_updated_at,
        )
        result = await self.session.execute(on_duplicate_key_stmt)

        return tg_msgs