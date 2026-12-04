import httpx
from decimal import Decimal
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from src.domain.exceptions import ExternalServiceError

class RateClient:
    BASE_URL = "https://api.frankfurter.app"

    def __init__(self, timeout: float = 5.0):
        self.timeout = timeout

    # Настраиваем retry на сетевые ошибки
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=0.5, max=4),
        retry=retry_if_exception_type((httpx.TransportError, httpx.TimeoutException)),
        reraise=True,
    )
    def _make_request(self, from_currency: str, to_currency: str) -> httpx.Response:
        # Выносим сам запрос в отдельный метод
        return httpx.get(
            f"{self.BASE_URL}/latest",
            params={"from": from_currency, "to": to_currency},
            timeout=self.timeout,
        )

    def get_rate(self, from_currency: str, to_currency: str) -> Decimal:
        try:
            # Вызываем метод с ретраями
            response = self._make_request(from_currency, to_currency)
            response.raise_for_status()
            data = response.json()
            return Decimal(str(data["rates"][to_currency]))
        except (httpx.HTTPError, KeyError) as exc:
            # Оборачиваем в наше доменное исключение только после всех попыток
            raise ExternalServiceError(f"Ошибка получения курса: {exc}") from exc