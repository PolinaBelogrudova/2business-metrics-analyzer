import pytest
from datetime import date
from decimal import Decimal

from src.domain.exceptions import NotFoundError
from src.schemas.sale import SaleCreate
from src.services.sale_service import SaleService
from src.models.sale import Sale

# 1. Фейковый репозиторий (вместо реальной БД)
class FakeSaleRepository:
    def __init__(self):
        self.items: dict[int, Sale] = {}
        self._next_id = 1

    def add(self, sale: Sale) -> None:
        sale.id = self._next_id
        self.items[sale.id] = sale
        self._next_id += 1

    def get(self, sale_id: int) -> Sale | None:
        return self.items.get(sale_id)

    def delete(self, sale_id: int) -> None:
        self.items.pop(sale_id, None)

    def list_by_month(self, month: str) -> list[Sale]:
        return [s for s in self.items.values() if s.month == month]

# 2. Фейковый UnitOfWork
class FakeUnitOfWork:
    def __init__(self):
        self.sales = FakeSaleRepository()
        self.committed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        pass

    def commit(self):
        self.committed = True

# 3. Фикстуры
@pytest.fixture
def uow():
    return FakeUnitOfWork()

@pytest.fixture
def service(uow):
    return SaleService(uow)

# 4. Тесты
def test_create_sale_success(service, uow):
    data = SaleCreate(
        sale_date=date(2026, 1, 15),
        month="2026-01",
        revenue=Decimal("100.00"),
        cost=Decimal("50.00"),
        orders_count=2,
        user_id=1,
        product_id=1
    )
    result = service.create(data)
    
    assert result.id == 1
    assert result.revenue == Decimal("100.00")
    assert uow.committed is True

def test_get_sale_not_found(service):
    with pytest.raises(NotFoundError, match="Продажа 999 не найдена"):
        service.get(999)

def test_delete_sale_success(service, uow):
    data = SaleCreate(
        sale_date=date(2026, 1, 15),
        month="2026-01",
        revenue=Decimal("100.00"),
        cost=Decimal("50.00"),
        orders_count=2,
        user_id=1,
        product_id=1
    )
    created = service.create(data)
    service.delete(created.id)
    
    with pytest.raises(NotFoundError):
        service.get(created.id)