from decimal import Decimal
from src.uow import UnitOfWork
from src.models.kpi import Kpi

class KpiService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def calculate_for_month(self, month: str, user_id: int = 1) -> dict[str, Decimal]:
        with self.uow:
            revenue = self.uow.sales.total_revenue(month)
            cost = self.uow.sales.total_cost(month)
            orders = self.uow.sales.total_orders(month)

            profitability = (
                (revenue - cost) / revenue * 100 if revenue > 0 
                else Decimal("0.00")
            )
            avg_check = revenue / orders if orders > 0 else Decimal("0.00")

            metrics = {
                "revenue": (1, revenue),
                "cost": (2, cost),
                "profitability": (3, profitability.quantize(Decimal("0.01"))),
                "avg_check": (4, avg_check.quantize(Decimal("0.01"))),
            }

            for name, (metric_id, value) in metrics.items():
                self.uow.kpi.upsert(
                    Kpi(
                        period=month, 
                        metric_id=metric_id, 
                        value=value, 
                        user_id=user_id
                    )
                )
            
            self.uow.commit()
            # Возвращаем только значения для удобства проверки
            return {name: value for name, (_, value) in metrics.items()}