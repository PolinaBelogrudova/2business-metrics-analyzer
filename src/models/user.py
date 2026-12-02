from datetime import datetime
from typing import List
from sqlalchemy import String, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    role: Mapped["Role"] = relationship(back_populates="users")
    sales: Mapped[List["Sale"]] = relationship(back_populates="user")
    reports: Mapped[List["Report"]] = relationship(back_populates="user")
    kpis: Mapped[List["Kpi"]] = relationship(back_populates="user")

    def repr(self) -> str:
        return f"User(id={self.id!r}, username={self.username!r})"