import logging

from aiogram_dialog import BgManagerFactory
from typing import Any, Callable, Awaitable
from supportbot.infrastructure.db.dao.holder import HolderDao
from aiogram.types import TelegramObject, Update
from supportbot.bot.utils.data import BotMiddlewareData

from aiogram import BaseMiddleware

from supportbot.bot.config.models.main import BotConfig

from sqlalchemy import text

from supportbot.infrastructure.logger.config.models.enum import LoggerNames
from aiogram.enums import UpdateType



logger = logging.getLogger(LoggerNames.MIDDLEWARE)


class InitMiddleware(BaseMiddleware):

    def __init__(
        self,
        bg_manager_factory: BgManagerFactory
    ):
        self.bg_manager_factory = bg_manager_factory

    async def __call__(  # type: ignore[override]
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: Update,
        data: BotMiddlewareData,
    ) -> Any:
        logger.debug("Entering InitMiddleware")

        logger.debug("Middleware data", extra={"handler": handler, "data": data, "event_data": event})


        dishka = data["dishka_container"]
        data["dao"] = await dishka.get(HolderDao)



        # if event.event_type == UpdateType.MESSAGE and event.message.is_automatic_forward:
        #     # Catch and get msg id of a forwarded msg in discussions
        #     await data["dao"].ticket.update_main_message_id(
        #         event.message.forward_from_message_id,
        #         event.message.message_id
        #     )



        # TODO: think of a different way to determine if the update is from the bot
        # Todo: !!! we don't need to implement this now because instead of a channel+discussions we will use a supergroup with topics
        # if event.event_type != UpdateType.CALLBACK_QUERY and  (
        #         event.event.from_user is None or event.event.from_user.id == 777000):  # 777000 - Telegram user
        #     return




        data["config"] = await dishka.get(BotConfig)
        data["dao"] = await dishka.get(HolderDao)
        data["bg_manager_factory"] = self.bg_manager_factory





        # async with data["dao"].session as session:
        #     res = await session.execute(text("select `ticket`.`created_at`, `ticket`.`updated_at`, `employee`.`telegram_user_id` as `employee_telegram_user_id`, `client`.`telegram_user_id` as `client_telegram_user_id`, `status`.`name` as `status_name`, `status`.`title` as `status_title`, `status`.`is_active` from `telegram_bot_tickets` as `ticket` inner join `telegram_bot_statuses` as `status` on `status`.`id` = `ticket`.`status_id` inner join `telegram_bot_users` as `client` on `client`.`id` = `ticket`.`client_id` inner join `telegram_bot_users` as `employee` on `employee`.`id` = `ticket`.`employee_id`"))
        #     print(f"{res.all()=}")
        #
        # exit()

        result = await handler(event, data)
        return result