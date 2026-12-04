from sqlalchemy import select
from sqlalchemy.orm import Session
from src.models.kpi import Kpi

class SqlKpiRepository:
    def __init__(self, session: Session):
        self.session = session

    def upsert(self, metric: Kpi) -> None:
        # Ищем по периоду и ID метрики
        stmt = select(Kpi).where(
            Kpi.period == metric.period,
            Kpi.metric_id == metric.metric_id,
            Kpi.user_id == metric.user_id
        )
        existing = self.session.execute(stmt).scalar_one_or_none()
        
        if existing:
            existing.value = metric.value
        else:
            self.session.add(metric)