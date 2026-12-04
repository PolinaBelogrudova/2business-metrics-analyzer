class DomainError(Exception):
    """Базовое доменное исключение."""

class ValidationError(DomainError):
    """Нарушение бизнес-правил или формата данных."""
    def __init__(self, message: str, field: str | None = None):
        self.field = field
        super().__init__(message)

class NotFoundError(DomainError):
    """Сущность не найдена."""
    pass

class ConflictError(DomainError):
    """Конфликт состояния (например, дубликат)."""
    pass

class ExternalServiceError(DomainError):
    """Ошибка внешнего сервиса."""
    pass