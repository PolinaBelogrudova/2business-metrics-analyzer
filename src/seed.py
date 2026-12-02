import random
from datetime import datetime, timedelta
from faker import Faker
from src.database import SessionLocal
from src.models import Role, User, Category, Product, Sale, MetricSetting, Kpi, Report

fake = Faker('ru_RU')

def clear_db(session):
    """Очистка таблиц перед заполнением (порядок важен из-за FK)"""
    session.query(Report).delete()
    session.query(Kpi).delete()
    session.query(Sale).delete()
    session.query(Product).delete()
    session.query(Category).delete()
    session.query(User).delete()
    session.query(Role).delete()
    session.query(MetricSetting).delete()
    session.commit()

def seed_roles(session):
    roles_data = ["director", "manager", "analyst", "admin"]
    roles = [Role(role=r) for r in roles_data]
    session.add_all(roles)
    session.commit()
    return roles

def seed_users(session, roles):
    users = [
        User(
            username=fake.user_name(),
            email=fake.email(),
            password_hash="hashed_password_123",
            role_id=random.choice(roles).id,
        )
        for _ in range(10)
    ]
    session.add_all(users)
    session.commit()
    return users

def seed_categories(session):
    cats_data = ["Электроника", "Одежда", "Продукты", "Книги", "Мебель"]
    categories = [Category(category=c) for c in cats_data]
    session.add_all(categories)
    session.commit()
    return categories

def seed_products(session, categories):
    products = [
        Product(
            name=fake.catch_phrase(),
            category_id=random.choice(categories).id,
            price=round(random.uniform(100, 50000), 2)
        )
        for _ in range(50)
    ]
    session.add_all(products)
    session.commit()
    return products

def seed_sales(session, products, users):
    sales = []
    start_date = datetime(2025, 1, 1)
    for _ in range(200):
        sale_date = start_date + timedelta(days=random.randint(0, 365))
        revenue = round(random.uniform(1000, 100000), 2)
        cost = revenue * random.uniform(0.4, 0.8)
        sales.append(
            Sale(
                sale_date=sale_date.date(),
                revenue=revenue,
                cost=round(cost, 2),
                orders_count=random.randint(1, 50),
                product_id=random.choice(products).id,
                user_id=random.choice(users).id,
            )
        )
    session.add_all(sales)
    session.commit()
    return sales

def seed_metrics(session):
    metrics_data = [
        {"name": "Выручка", "formula": "SUM(revenue)"},
        {"name": "Прибыль", "formula": "SUM(revenue) - SUM(cost)"},
        {"name": "Маржинальность", "formula": "(SUM(revenue) - SUM(cost)) / SUM(revenue)"},
        {"name": "Средний чек", "formula": "SUM(revenue) / COUNT(orders)"},
    ]
    metrics = [
        MetricSetting(metric_name=m["name"], formula=m["formula"], is_active=True)
        for m in metrics_data
    ]
    session.add_all(metrics)
    session.commit()
    return metrics

def seed_kpis(session, metrics, users):
    kpis = [
        Kpi(
            period=f"2025-{random.randint(1, 12):02d}",
            metric_id=random.choice(metrics).id,
            value=round(random.uniform(1000, 500000), 4),
            user_id=random.choice(users).id,
        )
        for _ in range(50)
    ]
    session.add_all(kpis)
    session.commit()
    return kpis

def seed_reports(session, users):
    reports = [
        Report(
            report_type=random.choice(["daily", "weekly", "monthly"]),
            period=f"2025-{random.randint(1, 12):02d}",
            file_path=f"/reports/report_{fake.uuid4()}.pdf",
            user_id=random.choice(users).id,
        )
        for _ in range(20)
    ]
    session.add_all(reports)
    session.commit()
    return reports

def main():
    print("Начинаем генерацию тестовых данных...")
    with SessionLocal() as session:
        clear_db(session)
        print("База очищена.")
        
        roles = seed_roles(session)
        print(f"Создано ролей: {len(roles)}")
        
        users = seed_users(session, roles)
        print(f"Создано пользователей: {len(users)}")
        
        categories = seed_categories(session)
        print(f"Создано категорий: {len(categories)}")
        
        products = seed_products(session, categories)
        print(f"Создано товаров: {len(products)}")
        
        sales = seed_sales(session, products, users)
        print(f"Создано продаж: {len(sales)}")
        
        metrics = seed_metrics(session)
        print(f"Создано метрик: {len(metrics)}")
        
        kpis = seed_kpis(session, metrics, users)
        print(f"Создано KPI: {len(kpis)}")
        
        reports = seed_reports(session, users)
        print(f"Создано отчетов: {len(reports)}")
        
    print("Генерация успешно завершена!")

if __name__ == "__main__":
    main()