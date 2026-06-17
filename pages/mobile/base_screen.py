"""İnce mobil ekran tabanı (Appium Page Object Model).

Web tarafındaki BasePage gibi burada da Appium driver'ı kalın bir katmanla SARMALAMA.
Yalnızca her ekranda tekrar eden ortak yardımcılar (örn. explicit wait) burada olur.

NOT: Mobil (native uygulama) = Appium; web/mobil-web = Playwright. Ayrım için bkz:
docs/selector_strategy.md ve docs/migration_java_selenium_to_playwright.md
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from selenium.webdriver.support.ui import WebDriverWait

if TYPE_CHECKING:
    from appium.webdriver.webdriver import WebDriver


class BaseScreen:
    def __init__(self, driver: WebDriver, timeout: float = 15.0) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
