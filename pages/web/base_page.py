"""İnce (thin) web sayfa tabanı.

KURAL — MİNİMUM WRAPPER: Playwright'ı SARMALAMA. Playwright zaten auto-wait, güçlü
locator API'si ve web-first assertion sunar. Eski Selenium alışkanlığıyla her şeyi
saran kalın bir BasePage YAZMA; bu bir anti-pattern'dir.

BasePage'de yalnızca gerçekten her sayfada tekrar eden ortak davranış olur (örn. `open`).
Locator ve aksiyonları doğrudan sayfa sınıflarında Playwright API'siyle yaz.

Selector seçimi için bkz: docs/selector_strategy.md
"""

from __future__ import annotations

from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, url: str) -> None:
        """Verilen URL'i açar."""
        self.page.goto(url)
