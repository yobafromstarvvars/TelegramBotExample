from aiogram import types as tg_types
import enum

from dataclasses import dataclass


@dataclass
class BotDto:
    db_id: int
    name: str | None = None






