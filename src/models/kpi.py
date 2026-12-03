from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database import Base

class Kpi(Base):
    __tablename__ = "kpi"

    id: Mapped[int] = mapped_column(primary_key=True)
    period: Mapped[str] = mapped_column(String(7), nullable=False)
    metric_id: Mapped[int] = mapped_column(ForeignKey("metric_settings.id"), nullable=False)
    value: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    calculated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    metric: Mapped["MetricSetting"] = relationship(back_populates="kpis")
    user: Mapped["User"] = relationship(back_populates="kpis")

    def __repr__(self) -> str:
        return f"Kpi(id={self.id!r}, period={self.period!r})"