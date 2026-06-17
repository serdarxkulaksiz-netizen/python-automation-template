"""Örnek web Page Object: Login sayfası.

Bu örnek repodaki lokal `tests/fixtures/web/login.html` ile çalışır (internet gerekmez).
Locator'lar selector önceliğine uygun seçilmiştir: önce role / label / test-id.
Kendi uygulamanı eklerken bu dosyayı şablon olarak kullan.
"""

from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.web.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Locator önceliği: role > label > test-id > css/xpath (son çare)
        self.username: Locator = page.get_by_label("Kullanıcı adı")
        self.password: Locator = page.get_by_label("Parola")
        self.submit: Locator = page.get_by_role("button", name="Giriş yap")
        self.message: Locator = page.get_by_test_id("message")

    def login(self, username: str, password: str) -> None:
        """Kullanıcı adı + parola girip giriş yapar."""
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()
