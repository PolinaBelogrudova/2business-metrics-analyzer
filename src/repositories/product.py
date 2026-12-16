from sqlalchemy.orm import Session

from src.models.product import Product
from src.repositories.base import AbstractRepository


class SqlProductRepository(AbstractRepository[Product]):
    def __init__(self, session: Session):
        self.session = session

    def add(self, product: Product) -> None:
        self.session.add(product)

    def get(self, product_id: int) -> Product | None:
        return self.session.get(Product, product_id)

    def delete(self, product_id: int) -> None:
        product = self.get(product_id)
        if product:
            self.session.delete(product)