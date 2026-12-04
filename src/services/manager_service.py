from src.domain.exceptions import NotFoundError, ConflictError
from src.uow import UnitOfWork

class ManagerService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def delete(self, manager_id: int) -> None:
        with self.uow:
            # Пока нет UserRepository, используем заглушку
            # В идеале нужно добавить метод get в UserRepository
            # manager = self.uow.users.get(manager_id)
            # if not manager:
            #     raise NotFoundError(f"Менеджер {manager_id} не найден")
            
            # Проверяем, есть ли у менеджера заказы (продажи)
            sales = self.uow.sales.list_by_manager(manager_id) # Нужно добавить метод в репозиторий
            if sales:
                raise ConflictError("Нельзя удалить менеджера с активными заказами")
            
            # self.uow.users.delete(manager_id)
            self.uow.commit()