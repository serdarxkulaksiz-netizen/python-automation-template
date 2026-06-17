"""Örnek WEB testi (Playwright + Page Object Model).

WEB_BASE_URL boşsa repodaki lokal `login.html` kullanılır → internet gerekmez, deterministik.
Çalıştır:  pytest -m web
"""

from __future__ import annotations

from pathlib import Path

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.web.login_page import LoginPage

# tests/web/test_login_web.py → parents[1] = tests/  →  tests/fixtures/web/login.html
LOCAL_LOGIN = Path(__file__).resolve().parents[1] / "fixtures" / "web" / "login.html"


@allure.feature("Giriş")
@pytest.mark.web
@pytest.mark.smoke
def test_basarili_giris(page: Page, settings) -> None:
    url = settings.web_base_url or LOCAL_LOGIN.as_uri()

    login = LoginPage(page)
    login.open(url)
    login.login("testuser", "Passw0rd!")

    # Playwright web-first assertion: otomatik bekler.
    expect(login.message).to_have_text("Giriş başarılı")


@allure.feature("Giriş")
@pytest.mark.web
def test_gecersiz_giris(page: Page, settings) -> None:
    url = settings.web_base_url or LOCAL_LOGIN.as_uri()

    login = LoginPage(page)
    login.open(url)
    login.login("testuser", "yanlis-parola")

    expect(login.message).to_have_text("Geçersiz kullanıcı adı veya parola")
