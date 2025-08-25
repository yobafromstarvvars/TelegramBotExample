from .base import BasePostServiceModel, intpk
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from supportbot.core.models import dto


class ClientModel(BasePostServiceModel):
    __tablename__ = "clients"

    code: Mapped[intpk]
    company: Mapped[str] = mapped_column(String(255))
    name: Mapped[str] = mapped_column(String(255))
    phone: Mapped[str] = mapped_column(String(255))

    def to_dto(self) -> dto.Client:
        return dto.Client(
            id=self.code,
            company=self.company,
            name=self.name,
            phone=self.phone,
        )
