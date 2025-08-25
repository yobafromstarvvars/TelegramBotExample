#
# File with handlers that process simple commands and do not require a complex logic
#


from aiogram import Router
from aiogram.types import Message
from aiogram.filters.command import CommandStart, Command

from aiogram_dialog import DialogManager

from yaml import dump




async def command_start_process(message: Message, dialog_manager: DialogManager):
    await message.answer("/start - показать данное сообщение\n/cadmin - change admin - поменять админа (кому будут приходить все тикеты)\n/uid - получить id телеграм аккаунта")


# @router.message(Command("cadmin"))
# async def change_admin_process(message: Message, dialog_manager: DialogManager):
#     config_contents = parse_settings()
#
#     config_contents["bot"]["admin_id"] = f"{message.from_user.id}"
#
#     with open(full_file_path, "w") as f:
#         dump(config_contents, f)
#
#     await message.answer("Ваш аккаунт установлен как админ")


async def get_uid_process(message: Message, dialog_manager: DialogManager):
    await message.answer(str(message.from_user.id))


def setup() -> Router:
    router = Router()

    router.message.register(command_start_process, CommandStart())
    router.message.register(get_uid_process, Command("uid"))

    return router