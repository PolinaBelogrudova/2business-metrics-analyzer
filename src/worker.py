from celery import Celery
from src.uow import UnitOfWork
from src.services.kpi_service import KpiService

# Брокер сообщений — в памяти (работает только в пределах одного процесса)
celery_app = Celery(
    "business_metrics",
    broker="memory://",
    backend="cache+memory://"  # <-- ВАЖНО: именно так для memory-режима
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_always_eager=True,       
    task_eager_propagates=True, 
)

@celery_app.task(name="tasks.recalculate_kpi")
def recalculate_kpi_task(month: str):
    uow = UnitOfWork()
    KpiService(uow).calculate_for_month(month)
    return f"KPI for {month} recalculated"