"""httpx tabanlı ince API istemcisi.

- base_url, ortak header ve timeout yönetir.
- Her istek/yanıtı loglar; gövdeyi maskeleme katmanından geçirir (Faz 1: no-op).
- get/post/put/patch/delete kısayolları sunar.
- Context manager olarak kullanılabilir (``with ApiClient(...) as api:``).

Test kodu doğrudan httpx detaylarıyla uğraşmaz; bu sınıfı kullanır.
"""

from __future__ import annotations

from typing import Any

import httpx

from framework.config.settings import Settings, get_settings
from framework.logging.logger import get_logger
from framework.logging.masking import DEFAULT_POLICY, MaskingPolicy, mask_sensitive_data

log = get_logger(__name__)


class ApiClient:
    def __init__(
        self,
        base_url: str = "",
        *,
        timeout: float = 30.0,
        headers: dict[str, str] | None = None,
        masking_policy: MaskingPolicy = DEFAULT_POLICY,
    ) -> None:
        self._masking = masking_policy
        self._client = httpx.Client(base_url=base_url, timeout=timeout, headers=headers or {})

    @classmethod
    def from_settings(cls, settings: Settings | None = None) -> ApiClient:
        """Settings'ten (API_BASE_URL, DEFAULT_TIMEOUT) bir istemci üretir."""
        settings = settings or get_settings()
        return cls(base_url=settings.api_base_url, timeout=settings.default_timeout / 1000)

    def request(self, method: str, url: str, **kwargs: Any) -> httpx.Response:
        log.info("→ %s %s", method, url)
        body = kwargs.get("json")
        if body is not None:
            # Maskeleme katmanından geçir (Faz 1'de veriyi değiştirmez).
            log.debug("  body: %s", mask_sensitive_data(body, self._masking))
        response = self._client.request(method, url, **kwargs)
        log.info("← %s %s [%s]", method, url, response.status_code)
        return response

    def get(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("PUT", url, **kwargs)

    def patch(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("PATCH", url, **kwargs)

    def delete(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("DELETE", url, **kwargs)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> ApiClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()
