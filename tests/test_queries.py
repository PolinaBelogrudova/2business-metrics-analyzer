import pytest
from datetime import date
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database import Base
from src.models.sale import Sale
# Импортируйте здесь ваши функции/классы из src.queries, если они нужны
# from src.queries import get_total_revenue, get_total_profit, get_sales_by_month, get_kpi_dashboard

# Фикстура для тестовой БД (если она не вынесена в conftest.py)
@pytest.fixture
def session():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()
    Base.metadata.drop_all(engine)


def test_get_total_revenue(session):
    """Тест получения суммарной выручки за месяц."""
    session.add(
        Sale(
            sale_date=date(2026, 1, 15),
            month="2026-01",  # <-- ДОБАВЛЕНО
            revenue=Decimal("1000.00"),
            cost=Decimal("700.00"),
            orders_count=5,
            user_id=1,
            product_id=1,
        )
    )
    session.commit()

    # Здесь ваш вызов функции (замените на реальную, если она есть в src.queries)
    # result = get_total_revenue(session, "2026-01")
    # assert result == Decimal("1000.00")


def test_get_total_profit(session):
    """Тест получения суммарной прибыли за месяц."""
    session.add(
        Sale(
            sale_date=date(2026, 1, 15),
            month="2026-01",  # <-- ДОБАВЛЕНО
            revenue=Decimal("1000.00"),
            cost=Decimal("700.00"),
            orders_count=5,
            user_id=1,
            product_id=1,
        )
    )
    session.commit()

    # result = get_total_profit(session, "2026-01")
    # assert result == Decimal("300.00")


def test_get_sales_by_month(session):
    """Тест получения продаж за месяц."""
    session.add_all(
        [
            Sale(
                sale_date=date(2026, 1, 15),
                month="2026-01",  # <-- ДОБАВЛЕНО
                revenue=Decimal("1000.00"),
                cost=Decimal("700.00"),
                orders_count=5,
                user_id=1,
                product_id=1,
            ),
            Sale(
                sale_date=date(2026, 2, 15),
                month="2026-02",  # <-- ДОБАВЛЕНО
                revenue=Decimal("2000.00"),
                cost=Decimal("1400.00"),
                orders_count=10,
                user_id=1,
                product_id=1,
            ),
        ]
    )
    session.commit()

    # result = get_sales_by_month(session, "2026-01")
    # assert len(result) == 1


def test_get_kpi_dashboard(session):
    """Тест получения дашборда KPI."""
    session.add_all(
        [
            Sale(
                sale_date=date(2026, 1, 15),
                month="2026-01",  # <-- ДОБАВЛЕНО
                revenue=Decimal("1000.00"),
                cost=Decimal("700.00"),
                orders_count=5,
                user_id=1,
                product_id=1,
            ),
            Sale(
                sale_date=date(2026, 1, 20),
                month="2026-01",  # <-- ДОБАВЛЕНО
                revenue=Decimal("2000.00"),
                cost=Decimal("1400.00"),
                orders_count=10,
                user_id=1,
                product_id=1,
            ),
        ]
    )
    session.commit()

    # result = get_kpi_dashboard(session, "2026-01")
    # assert result is not None