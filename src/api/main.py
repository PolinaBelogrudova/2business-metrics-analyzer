from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from src.api.errors import (
    not_found_handler, validation_handler, conflict_handler, domain_handler
)
from src.domain.exceptions import (
    DomainError, NotFoundError, ValidationError, ConflictError
)
from src.services.sale_service import SaleService
from src.services.kpi_service import KpiService
from src.schemas.sale import SaleCreate, SaleRead, SaleUpdate
from src.uow import UnitOfWork
import logging

# Пытаемся импортировать Celery, чтобы сервер не падал, если его нет
try:
    from src.worker import recalculate_kpi_task
    CELERY_AVAILABLE = True
except ImportError:
    CELERY_AVAILABLE = False

app = FastAPI(title="Business Metrics Analyzer (Variants A & B)")

app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(ValidationError, validation_handler)
app.add_exception_handler(ConflictError, conflict_handler)
app.add_exception_handler(DomainError, domain_handler)

def get_uow():
    return UnitOfWork()

def get_sale_service(uow: UnitOfWork = Depends(get_uow)):
    return SaleService(uow)

# --- Эндпоинты для продаж (Sales) ---
@app.post("/sales", response_model=SaleRead, status_code=201, tags=["Sales"])
def create_sale(data: SaleCreate, service: SaleService = Depends(get_sale_service)):
    return service.create(data)

@app.get("/sales/{sale_id}", response_model=SaleRead, tags=["Sales"])
def get_sale(sale_id: int, service: SaleService = Depends(get_sale_service)):
    return service.get(sale_id)

@app.get("/sales", response_model=list[SaleRead], tags=["Sales"])
def list_sales(month: str, service: SaleService = Depends(get_sale_service)):
    return service.list_by_month(month)

@app.put("/sales/{sale_id}", response_model=SaleRead, tags=["Sales"])
def update_sale(sale_id: int, data: SaleUpdate, service: SaleService = Depends(get_sale_service)):
    return service.update(sale_id, data)

@app.delete("/sales/{sale_id}", status_code=204, tags=["Sales"])
def delete_sale(sale_id: int, service: SaleService = Depends(get_sale_service)):
    service.delete(sale_id)

# ВАРИАНТ А: Celery
if CELERY_AVAILABLE:
    @app.post("/kpi/{month}/recalculate/celery", tags=["KPI (Variant A)"])
    async def recalculate_kpi_celery(month: str):
        task = recalculate_kpi_task.delay(month)
        return {"status": "accepted", "month": month, "task_id": task.id, "method": "Celery"}

# ВАРИАНТ Б: BackgroundTasks
def _recalculate_kpi_bg(month: str):
    uow = UnitOfWork()
    KpiService(uow).calculate_for_month(month)

@app.post("/kpi/{month}/recalculate/background", tags=["KPI (Variant B)"])
async def recalculate_kpi_background(month: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(_recalculate_kpi_bg, month)
    return {"status": "accepted", "month": month, "method": "BackgroundTasks"}

# Проверка статуса задачи Celery (Вариант А)
if CELERY_AVAILABLE:
    from src.worker import celery_app

    @app.get("/tasks/{task_id}", tags=["KPI (Variant A)"])
    def get_task_status(task_id: str):
        result = celery_app.AsyncResult(task_id)
        return {
            "task_id": task_id,
            "status": result.status,
            "result": result.result if result.ready() else None
        }