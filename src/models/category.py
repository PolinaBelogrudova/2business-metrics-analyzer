from typing import List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    category: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    products: Mapped[List["Product"]] = relationship(back_populates="category")

    def repr(self) -> str:
        return f"Category(id={self.id!r}, category={self.category!r})"