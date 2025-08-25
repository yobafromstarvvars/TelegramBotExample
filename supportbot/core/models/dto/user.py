from dataclasses import dataclass, field, InitVar
from aiogram import types as tg_types
from typing import Optional

import enum

class UserRole(enum.IntEnum):
    ADMIN = 1
    ACCOUNTANT = 2
    DESIGNER = 3
    MOUNTER = 4


@dataclass
class User:
    tg_id: int
    access_level_id: int | None = None
    db_id: int | None = None
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    # mock_id: str | None = None
    employee: Optional["Employee"] = field(default=None)
    client: Optional["Client"] = field(default=None)
    as_employee: bool = False  # if user sends messages to a bot (private chat), he is a client
    is_bot: bool = False

    @property
    def fullname(self) -> str:
        if self.first_name is None:
            return ""
        if self.last_name is not None:
            return f"{self.first_name} {self.last_name}"
        return self.first_name

    @property
    def display_name(self) -> str:
        if self.employee is not None and self.employee.fullname != "":
            return self.employee.fullname
        if self.fullname != "":
            return self.fullname
        return "Сотрудник %s" % self.tg_id

    @classmethod
    def from_aiogram(cls, user: tg_types.User) -> "User":
        return cls(
            tg_id=user.id,
            first_name=user.first_name,
            last_name=user.last_name,
            username=user.username,
            is_bot=user.is_bot
        )

    def to_full_user(
        self,
        employee: "Employee",
        client: "Client",
        as_employee: bool = False
    ) -> "User":
        self.employee = employee
        self.client = client
        self.as_employee = as_employee
        return self


@dataclass
class Employee:
    id: int
    name: str | None = None
    personal_phone: int | None = None
    work_phone: int | None = None

    def from_user(self, user: "User") -> "User":
        user.employee = self
        return user

    @property
    def fullname(self) -> str:
        return self.name or ""


@dataclass
class Client:
    id: int
    company: str | None = None
    name: str | None = None
    phone: str | None = None

    def from_user(self, user: "User") -> "User":
        user.client = self
        return user

