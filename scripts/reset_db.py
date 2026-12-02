"""Очистка всех таблиц базы данных."""
from src.database import SessionLocal
from src.models import Kpi, Sale, Product, Category, User, Role, MetricSetting


def reset_db() -> None:
    """Удаление всех данных из таблиц."""
    with SessionLocal() as session:
        session.query(Kpi).delete()
        session.query(Sale).delete()
        session.query(Product).delete()
        session.query(Category).delete()
        session.query(User).delete()
        session.query(Role).delete()
        session.query(MetricSetting).delete()
        session.commit()
    print("Все таблицы очищены.")


if __name__ == "__main__":
    reset_db()