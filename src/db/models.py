

from src.db.base import Base

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text
from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class Mood(Base):

    __tablename__ = 'mood'
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(Text,nullable=False)
    description: Mapped[str] = mapped_column(Text,nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True),nullable=False,server_default=func.now())
    sentiment: Mapped[str] = mapped_column(String(255),nullable=False)
    advice: Mapped[str] = mapped_column(String(255),nullable=False)
    user: Mapped["User"] = relationship(
        "User",
        back_populates='sentiment'
    )


class User(Base):

    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    password: Mapped[str] = mapped_column(unique=True, )
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    sentiment: Mapped[list["Mood"]] = relationship(
        "Mood",
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


