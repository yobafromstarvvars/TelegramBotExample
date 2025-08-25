from functools import partial

from .base import BasePostServiceModel, intpk
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text
import datetime as dt

from supportbot.core.models import dto


class EmployeeModel(BasePostServiceModel):
    __tablename__ = "kurier"

    code: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(80))
    phone: Mapped[str] = mapped_column(String(80))
    address: Mapped[str] = mapped_column(String(80))
    fulladdr: Mapped[str] = mapped_column(String(80))
    station: Mapped[int] = mapped_column(String(80))
    passport: Mapped[str | None] = mapped_column(String(200))
    birthday: Mapped[dt.datetime | None]
    manager: Mapped[int] = mapped_column(server_default="1")
    message: Mapped[str | None]
    vip: Mapped[str | None] = mapped_column(server_default="F")
    phonem: Mapped[str | None] = mapped_column(String(80))
    phonek: Mapped[str | None] = mapped_column(String(80))
    datebeg: Mapped[dt.datetime | None]
    dateput: Mapped[dt.datetime | None]
    isman: Mapped[str | None] = mapped_column(server_default="F")
    parent: Mapped[int | None]
    oklad: Mapped[int | None]
    svob: Mapped[str | None] = mapped_column(server_default="F")
    bad: Mapped[str | None] = mapped_column(server_default="F")
    isbrig: Mapped[str | None] = mapped_column(server_default="F")
    brig: Mapped[int | None] = mapped_column(server_default="1")
    isempty: Mapped[str | None] = mapped_column(server_default="F")
    driver: Mapped[str | None] = mapped_column(server_default="F")
    prava: Mapped[str | None]
    car: Mapped[int | None]
    area: Mapped[str | None]
    message2: Mapped[str | None]
    AddOklad: Mapped[str] = mapped_column(server_default="F")
    Arhiv: Mapped[str] = mapped_column(server_default="F")
    ZP: Mapped[int] = mapped_column(server_default="1")
    lusr: Mapped[int | None] = mapped_column(server_default="1")
    ldtime: Mapped[dt.datetime] = mapped_column(server_default="TIMEZONE('utc' now())", onupdate=partial(dt.datetime.now, dt.UTC))
    CL: Mapped[int] = mapped_column(server_default="1")
    State: Mapped[int] = mapped_column(server_default="1")
    Firm: Mapped[int] = mapped_column(server_default="1")
    LockZP: Mapped[str] = mapped_column(server_default="F")
    LockOrders: Mapped[str] = mapped_column(server_default="F")
    GoogleID: Mapped[str | None]
    ContractExpiration: Mapped[dt.datetime | None]
    PhoneID: Mapped[str] = mapped_column(String(50))
    rsh: Mapped[str] = mapped_column(String(30))
    store: Mapped[int] = mapped_column(server_default="1")
    mail: Mapped[str] = mapped_column(String(255))
    inn: Mapped[str | None] = mapped_column(String(50), unique=True)
    bank: Mapped[str | None] = mapped_column(String(255))
    ksh: Mapped[str | None] = mapped_column(String(255))
    bik: Mapped[str] = mapped_column(String(255))
    FixBNSum: Mapped[float | None]
    RegType: Mapped[int | None]
    ContractNumber: Mapped[str | None] = mapped_column(String(255))
    ContractDate: Mapped[dt.datetime | None]
    SNILS: Mapped[str | None] = mapped_column(String(50))
    PassNumber: Mapped[str | None] = mapped_column(String(50))
    PassDate: Mapped[dt.datetime | None]
    PassSubdiv: Mapped[str | None] = mapped_column(String(50))
    PassGiver: Mapped[str | None] = mapped_column(String(255))
    CardNumber: Mapped[str | None] = mapped_column(String(50))
    message3: Mapped[str | None] = mapped_column(Text())
    citizen: Mapped[int | None]
    ReturnToDepot: Mapped[str | None] = mapped_column(server_default="F")

    def to_dto(self) -> dto.Employee:
        return dto.Employee(
            id=self.code,
            name=self.name,
            personal_phone=self.phonem,
            work_phone=self.phone,
        )
