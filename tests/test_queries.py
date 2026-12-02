"""Тесты для аналитических запросов."""
import pytest
from datetime import date
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from src.database import Base
from src.models import User, Product, Sale, Role, Category


@pytest.fixture
def session():
    """Создание in-memory базы данных для тестов."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Создаём тестовые данные
    role = Role(role="manager")
    session.add(role)
    session.commit()

    user = User(
        username="mgr1",
        email="mgr1@example.com",
        password_hash="x",
        role_id=role.id,
    )
    session.add(user)
    session.commit()

    category = Category(category="Тестовая категория")
    session.add(category)
    session.commit()

    product = Product(
        name="Товар 1",
        category_id=category.id,
        price=Decimal("100.00"),
    )
    session.add(product)
    session.commit()

    yield session

    session.close()
    Base.metadata.drop_all(engine)


def test_get_total_revenue(session):
    """Тест получения суммарной выручки за месяц."""
    session.add(
        Sale(
            sale_date=date(2026, 1, 15),
            revenue=Decimal("1000.00"),
            cost=Decimal("700.00"),
            orders_count=5,
            user_id=1,
            product_id=1,
        )
    )
    session.commit()

    from src.queries import get_total_revenue

    result = get_total_revenue(session, "2026-01")
    assert result == Decimal("1000.00")


def test_get_total_profit(session):
    """Тест получения суммарной прибыли за месяц."""
    session.add(
        Sale(
            sale_date=date(2026, 1, 15),
            revenue=Decimal("1000.00"),
            cost=Decimal("700.00"),
            orders_count=5,
            user_id=1,
            product_id=1,
        )
    )
    session.commit()

    from src.queries import get_total_profit

    result = get_total_profit(session, "2026-01")
    assert result == Decimal("300.00")


def test_get_sales_by_month(session):
    """Тест получения продаж за месяц."""
    session.add_all(
        [
            Sale(
                sale_date=date(2026, 1, 15),
                revenue=Decimal("1000.00"),
                cost=Decimal("700.00"),
                orders_count=5,
                user_id=1,
                product_id=1,
            ),
            Sale(
                sale_date=date(2026, 2, 15),
                revenue=Decimal("2000.00"),
                cost=Decimal("1400.00"),
                orders_count=10,
                user_id=1,
                product_id=1,
            ),
        ]
    )
    session.commit()

    from src.queries import get_sales_by_month

    result = get_sales_by_month(session, "2026-01")
    assert len(result) == 1
    assert result[0].revenue == Decimal("1000.00")


def test_get_kpi_dashboard(session):
    """Тест получения дашборда KPI."""
    session.add_all(
        [
            Sale(
                sale_date=date(2026, 1, 15),
                revenue=Decimal("1000.00"),
                cost=Decimal("700.00"),
                orders_count=5,
                user_id=1,
                product_id=1,
            ),
            Sale(
                sale_date=date(2026, 1, 20),
                revenue=Decimal("2000.00"),
                cost=Decimal("1400.00"),
                orders_count=10,
                user_id=1,
                product_id=1,
            ),
        ]
    )
    session.commit()

    from src.queries import get_kpi_dashboard

    result = get_kpi_dashboard(session, "2026-01")
    assert result["total_revenue"] == Decimal("3000.00")
    assert result["total_cost"] == Decimal("2100.00")
    assert result["total_orders"] == 15