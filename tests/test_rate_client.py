import pytest
import httpx
import respx
from httpx import Response
from decimal import Decimal

from src.infrastructure.external.rate_client import RateClient
from src.domain.exceptions import ExternalServiceError

@respx.mock
def test_get_rate_success():
    respx.get("https://api.frankfurter.app/latest").mock(
        return_value=Response(200, json={"rates": {"RUB": 92.5}})
    )
    client = RateClient()
    rate = client.get_rate("USD", "RUB")
    assert rate == Decimal("92.5")

@respx.mock
def test_get_rate_retry_then_fail():
    route = respx.get("https://api.frankfurter.app/latest").mock(
        side_effect=httpx.ConnectError("network error")
    )
    client = RateClient()
    with pytest.raises(ExternalServiceError):
        client.get_rate("USD", "RUB")
    assert route.call_count == 3