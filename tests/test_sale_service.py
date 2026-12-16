import pytest
from datetime import date
from decimal import Decimal

from src.domain.exceptions import NotFoundError, ValidationError
from src.schemas.sale import SaleCreate, SaleUpdate
from src.services.sale_service import SaleService


def valid_sale_data(**overrides):
    data = dict(
        sale_date=date(2026, 1, 15),
        month="2026-01",
        revenue=Decimal("150000.00"),
        cost=Decimal("80000.00"),
        orders_count=45,
        user_id=3,
        product_id=1,
    )
    data.update(overrides)
    return SaleCreate(**data)


def test_create_valid(uow):
    svc = SaleService(uow)
    result = svc.create(valid_sale_data())
    assert result.id is not None
    assert result.revenue == Decimal("150000.00")


def test_create_negative_revenue():
    with pytest.raises(Exception):
        valid_sale_data(revenue=Decimal("-1.00"))


def test_create_unknown_product(uow):
    svc = SaleService(uow)
    with pytest.raises(ValidationError):
        svc.create(valid_sale_data(product_id=999999))


def test_get_not_found(uow):
    svc = SaleService(uow)
    with pytest.raises(NotFoundError):
        svc.get(999999)


def test_update_sale(uow):
    svc = SaleService(uow)
    created = svc.create(valid_sale_data())
    updated = svc.update(created.id, SaleUpdate(revenue=Decimal("200000.00")))
    assert updated.revenue == Decimal("200000.00")


def test_update_not_found(uow):
    svc = SaleService(uow)
    with pytest.raises(NotFoundError):
        svc.update(999999, SaleUpdate(revenue=Decimal("1.00")))


def test_delete_sale(uow):
    svc = SaleService(uow)
    created = svc.create(valid_sale_data())
    svc.delete(created.id)
    with pytest.raises(NotFoundError):
        svc.get(created.id)


def test_delete_not_found(uow):
    svc = SaleService(uow)
    with pytest.raises(NotFoundError):
        svc.delete(999999)


def test_list_by_month(uow):
    svc = SaleService(uow)
    svc.create(valid_sale_data())
    svc.create(valid_sale_data(sale_date=date(2026, 2, 10), month="2026-02"))
    result = svc.list_by_month("2026-01")
    assert len(result) == 1
    assert result[0].month == "2026-01"