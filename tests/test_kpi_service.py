import pytest
from decimal import Decimal
from src.services.kpi_service import KpiService
from src.models.sale import Sale
from datetime import date

def test_calculate_kpi(uow):
    # Создаем тестовые продажи
    with uow:
        uow.sales.add(Sale(
            sale_date=date(2026, 1, 10), month="2026-01",
            revenue=Decimal("1000.00"), cost=Decimal("600.00"),
            orders_count=10, user_id=1, product_id=1
        ))
        uow.sales.add(Sale(
            sale_date=date(2026, 1, 20), month="2026-01",
            revenue=Decimal("500.00"), cost=Decimal("200.00"),
            orders_count=5, user_id=1, product_id=1
        ))
        uow.commit()

    service = KpiService(uow)
    metrics = service.calculate_for_month("2026-01", user_id=1)

    assert metrics["revenue"] == Decimal("1500.00")
    assert metrics["cost"] == Decimal("800.00")
    assert metrics["profitability"] == Decimal("46.67")
    assert metrics["avg_check"] == Decimal("100.00")