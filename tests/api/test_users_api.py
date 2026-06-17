"""Örnek API testi (httpx ApiClient + LOKAL stub sunucu).

Dış servise bağımlılık YOK: `pytest-httpserver` ile süreç içinde gerçek bir HTTP sunucu
ayağa kalkar, ApiClient ona bağlanır. Böylece test hızlı, deterministik ve CI-safe olur.
Çalıştır:  pytest -m api
"""

from __future__ import annotations

import allure
import pytest

from framework.api.client import ApiClient


@allure.feature("Kullanıcılar API")
@pytest.mark.api
def test_kullanici_listesi(httpserver) -> None:
    # Lokal stub: /users çağrısına sabit JSON döndür
    httpserver.expect_request("/users").respond_with_json(
        [{"id": 1, "name": "Ada Lovelace", "email": "ada@example.com"}]
    )

    with ApiClient(base_url=httpserver.url_for("")) as api:
        response = api.get("/users")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Ada Lovelace"
    assert {"id", "name", "email"} <= data[0].keys()


@allure.feature("Kullanıcılar API")
@pytest.mark.api
def test_kullanici_olustur(httpserver) -> None:
    httpserver.expect_request("/users", method="POST").respond_with_json(
        {"id": 101, "name": "Grace Hopper"}, status=201
    )

    payload = {"name": "Grace Hopper"}
    with ApiClient(base_url=httpserver.url_for("")) as api:
        response = api.post("/users", json=payload)

    assert response.status_code == 201
    assert response.json()["id"] == 101
