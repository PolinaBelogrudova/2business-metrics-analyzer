from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from src.api.errors import (
    not_found_handler,
    validation_handler,
    conflict_handler,
    domain_handler,
)
from src.domain.exceptions import (
    DomainError,
    NotFoundError,
    ValidationError,
    ConflictError,
)
from src.services.sale_service import SaleService
from src.services.kpi_service import KpiService
from src.schemas.sale import SaleCreate, SaleRead, SaleUpdate
from src.uow import UnitOfWork

app = FastAPI(title="Business Metrics Analyzer")

# Регистрируем обработчики исключений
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

# --- Эндпоинты для KPI ---

def _recalculate_kpi(month: str):
    uow = UnitOfWork()
    KpiService(uow).calculate_for_month(month)

@app.post("/kpi/{month}/recalculate", tags=["KPI"])
async def recalculate_kpi(month: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(_recalculate_kpi, month)
    return {"status": "accepted", "month": month}