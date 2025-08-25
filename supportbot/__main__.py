# # # TODO: delete
# # import junk.sqlalchemy_test.main
# import junk.telethon_test
# exit()


import uvicorn
from functools import partial

from fastapi import FastAPI

from aiogram import Bot, Dispatcher

from supportbot.webhook.main_factory import get_paths

from supportbot.infrastructure.logger.config.parser.logging_config import setup_logging
from supportbot.webhook.config.parser.main import load_config as load_webhook_config
from supportbot.bot.config.parser.main import load_config as load_bot_config

from supportbot.webhook.main_factory import create_app

from dishka import make_async_container, STRICT_VALIDATION
from supportbot.infrastructure.di import get_providers
from supportbot.bot.di import get_providers as get_bot_specific_providers

from aiogram.enums import UpdateType



def main() -> FastAPI:
    paths = get_paths()

    setup_logging(paths)

    webhook_config = load_webhook_config(paths)
    bot_config = load_bot_config(paths)

    app = create_app(webhook_config)
    root_app = FastAPI()
    root_app.mount(webhook_config.context_path, app)
    setup = partial(on_startup, bot_config)
    # TODO: why add_event_handler in in router and not in root_app??
    root_app.router.add_event_handler("startup", setup)

    return root_app


async def main_polling():
    paths = get_paths()

    setup_logging(paths)

    webhook_config = load_webhook_config(paths)
    bot_config = load_bot_config(paths)

    if not webhook_config:
        raise EnvironmentError("No webhook configuration provided")

    dishka = make_async_container(
        *get_providers("ppppppppppppppppppppppppppp"),
        *get_bot_specific_providers(),
        validation_settings=STRICT_VALIDATION  # TODO: what is strict validation???
    )

    # from supportbot.infrastructure.db.config.models.main import SAEngineHolder
    # print(await dishka.get(SAEngineHolder))
    # exit()


    # from supportbot.bot.config.models.main import BotConfig
    # print((await dishka.get(BotConfig)))
    # exit()


    dp = await dishka.get(Dispatcher)
    bot = await dishka.get(Bot)


    await dp.start_polling(bot, skip_updates=True, allowed_updates=[
        UpdateType.CHANNEL_POST,
        UpdateType.MESSAGE,
        UpdateType.MESSAGE_REACTION,
        UpdateType.CALLBACK_QUERY
    ])



async def on_startup(dishka, webhook_config):
    bot: Bot = await dishka.get(Bot)
    dp: Dispatcher = await dishka.get(Dispatcher)

    await dp.start_polling(bot)


def run():
    # TODO: what is factory and log_config
    uvicorn.run(
        "supportbot.__main__:main",
        host="0.0.0.0",
        port=8000,
        factory=True,
        log_config=None,
    )


if __name__ == "__main__":
    # run()
    import asyncio
    asyncio.run(main_polling())


