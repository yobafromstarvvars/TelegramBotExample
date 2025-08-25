from typing import Mapping, Annotated, Union
import datetime as dt
from functools import partial

from sqlalchemy import MetaData, ForeignKey
from sqlalchemy.orm import DeclarativeBase, mapped_column



convention: Mapping[str, str] = {
    "ix": "ix__%(column_0_label)s",
    "uq": "uq__%(table_name)s__%(column_0_name)s",
    "ck": "ck__%(table_name)s__%(constraint_name)s",
    "fk": "%(table_name)s_%(column_0_name)s_fkey",
    "pk": "pk__%(table_name)s",
}
meta = MetaData(naming_convention=convention)


# Columns
intpk = Annotated[int, mapped_column(primary_key=True)]
created_at = Annotated[dt.datetime, mapped_column(server_default="TIMEZONE('utc' now())")]
updated_at = Annotated[dt.datetime | None, mapped_column(
    onupdate=partial(dt.datetime.now, dt.UTC)
)]
access_level_id = Annotated[int, mapped_column(
    ForeignKey("telegram_bot_access_levels.id", ondelete="NO ACTION", onupdate="CASCADE"),
    server_default="0",
    default="0"
)]
user_id = Annotated[int, mapped_column(ForeignKey("telegram_bot_users.id", ondelete="NO ACTION", onupdate="CASCADE"))]



def __repr__(cls: Union["BaseTelegramBotModel", "BasePostServiceModel"]) -> str:
    cols = []
    for idx, col in enumerate(cls.__table__.columns.keys()):
        if col in cls.repr_col_names or idx < cls.repr_col_num:
            cols.append(f"{col}={getattr(cls, col)}")

    return f"<{cls.__class__.__name__} {', '.join(cols)}>"



class BaseTelegramBotModel(DeclarativeBase):
    metadata = meta

    repr_col_num = 3
    repr_col_names = tuple()

    def __repr__(self):
        return __repr__(self)


class BasePostServiceModel(DeclarativeBase):
    """
    Base model for models from the PostService database that stores info about employees.
    """
    metadata = meta

    repr_col_num = 3
    repr_col_names = tuple()

    def __repr__(self):
        __repr__(self)
