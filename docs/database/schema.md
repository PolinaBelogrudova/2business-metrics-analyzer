# Схема базы данных Business Metrics Analyzer

## 1. ER-диаграмма
Ссылка на файл: ./er_diagram.png

## 2. Таблицы

### roles
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор роли |
| role | VARCHAR(20) | UNIQUE, NOT NULL | Название роли (director, manager, analyst, admin) |

### users
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор пользователя |
| username | VARCHAR(50) | UNIQUE, NOT NULL | Логин |
| email | VARCHAR(100) | UNIQUE, NOT NULL | Email |
| password_hash | VARCHAR(255) | NOT NULL | Хэш пароля |
| role_id | INTEGER | FK → roles.id, NOT NULL | Роль пользователя |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Дата создания |

### categories
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор категории |
| category | VARCHAR(50) | UNIQUE, NOT NULL | Название категории |

### products
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор товара |
| name | VARCHAR(100) | NOT NULL | Название товара |
| category_id | INTEGER | FK → categories.id, NOT NULL | Категория товара |
| price | NUMERIC(10,2) | NOT NULL, >= 0 | Цена |

### sales
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор продажи |
| sale_date | DATE | NOT NULL | Дата продажи |
| revenue | NUMERIC(12,2) | NOT NULL, >= 0 | Выручка |
| cost | NUMERIC(12,2) | NOT NULL, >= 0 | Себестоимость |
| orders_count | INTEGER | NOT NULL, >= 1 | Количество заказов |
| product_id | INTEGER | FK → products.id, NOT NULL | Товар |
| user_id | INTEGER | FK → users.id, NOT NULL | Менеджер |

### reports
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор отчёта |
| report_type | VARCHAR(30) | NOT NULL | Тип отчёта |
| period | VARCHAR(7) | NOT NULL | Период (YYYY-MM) |
| file_path | VARCHAR(255) | NOT NULL | Путь к файлу |
| user_id | INTEGER | FK → users.id, NOT NULL | Создатель |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Дата создания |

### metric_settings
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор настройки |
| metric_name | VARCHAR(50) | UNIQUE, NOT NULL | Название метрики |
| formula | TEXT | NOT NULL | Формула расчёта |
| is_active | BOOLEAN | DEFAULT TRUE | Активна ли |

### kpi
| Колонка | Тип | Ограничения | Описание |
|---------|-----|-------------|----------|
| id | INTEGER | PK, AUTOINCREMENT | Идентификатор KPI |
| period | VARCHAR(7) | NOT NULL | Период (YYYY-MM) |
| metric_id | INTEGER | FK → metric_settings.id, NOT NULL | Метрика |
| value | NUMERIC(12,4) | NOT NULL | Значение |
| calculated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Дата расчёта |
| user_id | INTEGER | FK → users.id, NOT NULL | Кто рассчитал |

## 3. Связи

| Родительская таблица | Дочерняя таблица | Тип | Ключ |
|---------------------|------------------|-----|------|
| roles | users | 1:N | users.role_id → roles.id |
| users | sales | 1:N | sales.user_id → users.id |
| users | reports | 1:N | reports.user_id → users.id |
| users | kpi | 1:N | kpi.user_id → users.id |
| categories | products | 1:N | products.category_id → categories.id |
| products | sales | 1:N | sales.product_id → products.id |
| metric_settings | kpi | 1:N | kpi.metric_id → metric_settings.id |

## 4. Индексы

| Таблица | Индекс | Назначение |
|---------|--------|------------|
| sales | idx_sales_date | Ускорение запросов по дате |
| kpi | idx_kpi_period | Ускорение запросов по периоду |
| reports | idx_reports_period | Ускорение запросов по периоду |

## 5. Нормализация

Схема соответствует **3НФ**:
- Все атрибуты атомарны (1НФ)
- Нет частичных зависимостей от составного ключа (2НФ)
- Нет транзитивных зависимостей: роли, категории и метрики вынесены в отдельные таблицы (3НФ)
- Kpi и Sale не связаны прямым FK — Kpi является агрегатом, рассчитанным за период на основе данных Sale