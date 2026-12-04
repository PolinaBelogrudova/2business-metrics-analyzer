# RateClient

## Контракт API
Клиент обращается к публичному API курсов валют: `https://api.frankfurter.app/latest?from={from}&to={to}`.
Возвращает курс валюты в виде `Decimal`.

## Стратегия retry
Для устойчивости к сетевым сбоям используется библиотека `tenacity`.
- **Количество попыток:** 3 (`stop_after_attempt(3)`).
- **Задержка:** экспоненциальная (`wait_exponential(multiplier=0.5, max=4)`).
- **Тип ошибок для повтора:** `httpx.TransportError`, `httpx.TimeoutException`.

Если все 3 попытки завершились неудачей, выбрасывается доменное исключение `ExternalServiceError`, которое затем маппится в HTTP-код `502 Bad Gateway` (или `500`).