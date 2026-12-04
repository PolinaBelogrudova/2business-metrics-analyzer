import pytest
from datetime import date
from decimal import Decimal
from src.models.sale import Sale

def test_uow_rollback(uow):
    # Пытаемся добавить запись и вызвать ошибку
    with pytest.raises(RuntimeError):
        with uow:
            sale = Sale(
                sale_date=date(2026, 1, 15),
                month="2026-01",
                revenue=Decimal("100.00"),
                cost=Decimal("50.00"),
                orders_count=2,
                user_id=1,
                product_id=1
            )
            uow.sales.add(sale)
            raise RuntimeError("Искусственная ошибка для отката")
            
    # Проверяем, что запись не сохранилась
    assert uow.sales.list_by_month("2026-01") == []