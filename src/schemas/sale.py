from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field, field_validator, ConfigDict

class SaleCreate(BaseModel):
    sale_date: date
    # Месяц можно не передавать, а вычислять в сервисе, но по методичке он валидируется
    month: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    revenue: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    cost: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    orders_count: int = Field(ge=1)
    user_id: int = Field(gt=0)  # Изменили manager_id на user_id
    product_id: int = Field(gt=0)

    @field_validator("month")
    @classmethod
    def month_matches_date(cls, v: str, info):
        sale_date = info.data.get("sale_date")
        if sale_date and v != sale_date.strftime("%Y-%m"):
            raise ValueError("month должен соответствовать sale_date")
        return v

class SaleUpdate(BaseModel):
    revenue: Decimal | None = Field(default=None, gt=0)
    cost: Decimal | None = Field(default=None, ge=0)
    orders_count: int | None = Field(default=None, ge=1)

class SaleRead(BaseModel):
    id: int
    sale_date: date
    month: str
    revenue: Decimal
    cost: Decimal
    orders_count: int
    user_id: int  # Изменили manager_id на user_id
    product_id: int

    model_config = ConfigDict(from_attributes=True)