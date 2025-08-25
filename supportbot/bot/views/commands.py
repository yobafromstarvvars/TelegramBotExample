from dataclasses import dataclass
from aiogram.types import BotCommand
from typing import List



# Set in bot father
START_COMMAND = BotCommand(command="start", description="начало работы с ботом")
HELP_COMMAND = BotCommand(command="help", description="помощь")

CANCEL_COMMAND = BotCommand(command="cancel", description="отмена текущего действия")
ABOUT_COMMAND = BotCommand(command="about", description="о боте")

# Dev commands
CHAT_INFO_COMMAND = BotCommand(command="get_chat_info", description="информация данного чата")


EDIT_TICKET_EMPLOYEE_COMMAND = BotCommand(command="edit", description="редактировать назначенных сотрудников")
CLOSE_TICKET_COMMAND = BotCommand(command="close", description="закрыть тикет")



@dataclass
class CommandsGroup:
    group_name: str
    commands: List[BotCommand]

    def __str__(self) -> str:
        return f"{self.group_name}\n" + "\n".join(
            f"/{x.command} - {x.description}" for x in self.commands
        )



DEVELOPER = CommandsGroup(
    "Команды для отладки:",
    [
        CHAT_INFO_COMMAND
    ]
)

HELP_BASE = CommandsGroup(
    "Базовые команды:",
    [
        START_COMMAND,
        HELP_COMMAND,
        ABOUT_COMMAND,
        CANCEL_COMMAND
    ]
)

TICKET_EMPLOYEE = CommandsGroup(
    "Команды для управления тикетом:",
    [
        CLOSE_TICKET_COMMAND
    ]
)

TICKET_SUPERUSER = CommandsGroup(
    "Команды для управления тикетом:",
    [
        EDIT_TICKET_EMPLOYEE_COMMAND,

        *TICKET_EMPLOYEE.commands
    ]
)





