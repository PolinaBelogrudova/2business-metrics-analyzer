from typing import List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base

class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)

    users: Mapped[List["User"]] = relationship(back_populates="role")

    def repr(self) -> str:
        return f"Role(id={self.id!r}, role={self.role!r})"