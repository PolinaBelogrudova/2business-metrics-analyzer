import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database import Base
from src.uow import UnitOfWork
from src.models.category import Category
from src.models.product import Product


@pytest.fixture
def uow():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSessionLocal = sessionmaker(bind=engine)

    uow = UnitOfWork(session_factory=TestingSessionLocal)

    with uow:
        category = Category(id=1, category="Test Category")
        uow.session.add(category)
        uow.session.flush()

        product = Product(
            id=1,
            name="Test Product",
            category_id=1,
            price=Decimal("100.00"),
        )
        uow.session.add(product)
        uow.commit()

    yield uow
    Base.metadata.drop_all(engine)