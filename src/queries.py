"""Аналитические запросы к базе данных."""
from datetime import date
from decimal import Decimal
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from src.models import Sale, User, Product, Category, Kpi, MetricSetting


def get_sales_by_month(session: Session, month: str) -> list[Sale]:
    """Возвращает все продажи за указанный месяц."""
    stmt = (
        select(Sale)
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
        .order_by(Sale.sale_date)
    )
    return list(session.scalars(stmt).all())


def get_total_revenue(session: Session, month: str) -> Decimal:
    """Возвращает суммарную выручку за месяц."""
    stmt = (
        select(func.sum(Sale.revenue))
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
    )
    result = session.execute(stmt).scalar()
    return Decimal(str(result or 0))


def get_total_profit(session: Session, month: str) -> Decimal:
    """Возвращает суммарную прибыль за месяц."""
    stmt = (
        select(func.sum(Sale.revenue - Sale.cost))
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
    )
    result = session.execute(stmt).scalar()
    return Decimal(str(result or 0))


def get_sales_with_manager_and_product(session: Session, month: str):
    """Возвращает продажи с подгруженными менеджером и товаром (JOIN)."""
    stmt = (
        select(Sale, User.username, Product.name)
        .join(User, Sale.user_id == User.id)
        .join(Product, Sale.product_id == Product.id)
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
    )
    return session.execute(stmt).all()


def get_kpi_dashboard(session: Session, month: str) -> dict:
    """Агрегированный дашборд KPI за месяц."""
    stmt = (
        select(
            func.sum(Sale.revenue).label("total_revenue"),
            func.sum(Sale.cost).label("total_cost"),
            func.sum(Sale.orders_count).label("total_orders"),
            func.avg(Sale.revenue / Sale.orders_count).label("avg_check"),
        )
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
    )
    row = session.execute(stmt).one()
    total_revenue = Decimal(str(row.total_revenue or 0))
    total_cost = Decimal(str(row.total_cost or 0))
    profitability = (
        (total_revenue - total_cost) / total_revenue * 100
        if total_revenue > 0
        else Decimal("0")
    )
    return {
        "total_revenue": total_revenue,
        "total_cost": total_cost,
        "total_orders": row.total_orders or 0,
        "avg_check": Decimal(str(row.avg_check or 0)),
        "profitability": profitability,
    }


def get_top_products_by_revenue(session: Session, month: str, limit: int = 10):
    """Топ-N товаров по выручке за месяц."""
    stmt = (
        select(
            Product.name,
            Category.category,
            func.sum(Sale.revenue).label("total_revenue"),
        )
        .join(Sale, Sale.product_id == Product.id)
        .join(Category, Product.category_id == Category.id)
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
        .group_by(Product.id, Product.name, Category.category)
        .order_by(func.sum(Sale.revenue).desc())
        .limit(limit)
    )
    return session.execute(stmt).all()


def get_revenue_by_category(session: Session, month: str):
    """Выручка по категориям за месяц."""
    stmt = (
        select(
            Category.category,
            func.sum(Sale.revenue).label("total_revenue"),
        )
        .join(Product, Product.category_id == Category.id)
        .join(Sale, Sale.product_id == Product.id)
        .where(func.strftime("%Y-%m", Sale.sale_date) == month)
        .group_by(Category.id, Category.category)
        .order_by(func.sum(Sale.revenue).desc())
    )
    return session.execute(stmt).all()