# Business Metrics Analyzer

Проект для анализа бизнес-метрик и KPI компании ООО "Ритейл-Аналитика". Реализует хранение, обработку и аналитику данных о продажах, пользователях и показателях эффективности.


## 📖 Описание проекта

**Business Metrics Analyzer** — это система для сбора, хранения и анализа бизнес-метрик. Проект реализует:

- Хранение данных о продажах, товарах, пользователях и KPI
- Аналитические запросы (выручка, прибыль, средний чек, маржинальность)
- Генерацию тестовых данных для разработки
- Миграции базы данных через Alembic
- Покрытие кода тестами (pytest)

## 📁 Структура проекта
business-metrics-analyzer
- .gitignore # Исключённые файлы (*.db, pycache, .venv)
- README.md # Документация проекта
- requirements.txt # Зависимости Python
- alembic.ini # Конфигурация Alembic
- pytest.ini # Конфигурация pytest и coverage
- alembic/ # Миграции базы данных/ env.py # Окружение Alembic / script.py.mako # Шаблон миграций/ versions/ # Файлы миграций / 0d46a534c076_init_tables.py
- src/ # Исходный код / init.py / database.py # Подключение к БД (SQLAlchemy) / queries.py # Аналитические запросы / seed.py # Скрипт генерации данных / domain/ # Доменный слой / services/ # Сервисный слой / repositories/ # Слой Repository
- models/ # Модели SQLAlchemy 2.0 / init.py / role.py # Роли пользователей / user.py # Пользователи / category.py # Категории товаров / product.py # Товары / sale.py # Продажи / report.py # Отчёты / metric_setting.py # Настройки метрик / kpi.py # KPI показатели
- scripts/ # Скрипты / seed_data.py # Генерация тестовых данных (Faker) / reset_db.py # Очистка базы данных
- tests/ # Тесты / init.py / test_queries.py # Тесты аналитических запросов
- docs/ # Документация
- control_questions.md # Контрольные вопросы
- architecture/ # Архитектура проекта / README.md # C4-диаграммы, паттерны, ADR
- database/ er_diagram.png # ER-диаграмма / schema.md # Описание схемы БД




