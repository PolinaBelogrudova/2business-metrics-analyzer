import sys
import os

# Добавляем корневую папку проекта в пути поиска Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database import Base
from src.uow import UnitOfWork

@pytest.fixture
def uow():
    # Создаем in-memory базу данных SQLite
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    # Создаем все таблицы
    Base.metadata.create_all(engine)
    
    # Создаем фабрику сессий
    TestingSessionLocal = sessionmaker(bind=engine)
    
    # Возвращаем UnitOfWork с нашей тестовой фабрикой
    yield UnitOfWork(session_factory=TestingSessionLocal)
    
    # После теста удаляем таблицы
    Base.metadata.drop_all(engine)