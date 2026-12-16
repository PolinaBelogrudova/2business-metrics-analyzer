"""Наполнение базы тестовыми данными."""
import random
from datetime import date, timedelta
from decimal import Decimal
from faker import Faker
from sqlalchemy.orm import Session
from src.database import SessionLocal
from src.models import User, Product, Sale, Kpi, MetricSetting, Role, Category

fake = Faker("ru_RU")
Faker.seed(42)  # воспроизводимость данных


def seed_roles(session: Session) -> list[Role]:
    """Создание ролей."""
    roles_data = ["director", "manager", "analyst", "admin"]
    roles = [Role(role=r) for r in roles_data]
    session.add_all(roles)
    session.commit()
    return roles


def seed_users(session: Session, roles: list[Role], count: int = 10) -> list[User]:
    """Создание пользователей."""
    users = []
    for _ in range(count):
        user = User(
            username=fake.unique.user_name(),
            email=fake.unique.email(),
            password_hash=fake.sha256(),
            role_id=random.choice(roles).id,
        )
        users.append(user)
    session.add_all(users)
    session.commit()
    return users


def seed_categories(session: Session) -> list[Category]:
    """Создание категорий."""
    categories_data = ["Электроника", "Одежда", "Продукты", "Бытовая химия", "Книги"]
    categories = [Category(category=c) for c in categories_data]
    session.add_all(categories)
    session.commit()
    return categories


def seed_products(
    session: Session, categories: list[Category], count: int = 20
) -> list[Product]:
    """Создание товаров."""
    products = []
    for _ in range(count):
        product = Product(
            name=fake.catch_phrase(),
            category_id=random.choice(categories).id,
            price=Decimal(str(round(random.uniform(100, 10000), 2))),
        )
        products.append(product)
    session.add_all(products)
    session.commit()
    return products


def seed_sales(
    session: Session,
    users: list[User],
    products: list[Product],
    count: int = 500,
) -> list[Sale]:
    """Создание продаж."""
    managers = [u for u in users if u.role.role in ("manager", "director")]
    if not managers:
        managers = users

    sales = []
    start_date = date(2026, 1, 1)
    for _ in range(count):
        sale_date = start_date + timedelta(days=random.randint(0, 180))
        revenue = Decimal(str(round(random.uniform(1000, 100000), 2)))
        cost = revenue * Decimal(str(round(random.uniform(0.4, 0.9), 2)))
        sale = Sale(
            sale_date=sale_date,
            month=sale_date.strftime("%Y-%m"),
            revenue=revenue,
            cost=cost.quantize(Decimal("0.01")),
            orders_count=random.randint(1, 20),
            user_id=random.choice(managers).id,
            product_id=random.choice(products).id,
        )
        sales.append(sale)
    session.add_all(sales)
    session.commit()
    return sales


def seed_metric_settings(session: Session) -> list[MetricSetting]:
    """Создание настроек метрик."""
    metrics = [
        MetricSetting(
            metric_name="revenue",
            formula="SUM(revenue)",
            is_active=True,
        ),
        MetricSetting(
            metric_name="profitability",
            formula="(revenue - cost) / revenue * 100",
            is_active=True,
        ),
        MetricSetting(
            metric_name="avg_check",
            formula="revenue / orders_count",
            is_active=True,
        ),
        MetricSetting(
            metric_name="conversion",
            formula="orders_count / visits * 100",
            is_active=False,
        ),
    ]
    session.add_all(metrics)
    session.commit()
    return metrics


def main() -> None:
    """Главная функция."""
    session = SessionLocal()
    try:
        roles = seed_roles(session)
        print(f"Создано ролей: {len(roles)}")

        users = seed_users(session, roles, count=10)
        print(f"Создано пользователей: {len(users)}")

        categories = seed_categories(session)
        print(f"Создано категорий: {len(categories)}")

        products = seed_products(session, categories, count=20)
        print(f"Создано товаров: {len(products)}")

        seed_metric_settings(session)
        print("Созданы настройки метрик")

        sales = seed_sales(session, users, products, count=500)
        print(f"Создано продаж: {len(sales)}")

        print(
            f"\nИтого: пользователей – {len(users)}, товаров – {len(products)}, продаж – {len(sales)}"
        )
    finally:
        session.close()


if __name__ == "__main__":
    main()