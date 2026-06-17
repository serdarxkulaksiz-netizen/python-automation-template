"""Playwright browser/context fabrikaları.

Bu modül yalnızca "browser/context nasıl oluşturulur" sorusunu cevaplar; yaşam döngüsü
(başlat/kapat) ve trace/video toplama mantığı `conftest.py` fixture'larındadır. Böylece
factory'ler saf ve test edilebilir kalır.
"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Browser, BrowserContext, Playwright

from framework.config.settings import Settings


def launch_browser(playwright: Playwright, settings: Settings) -> Browser:
    """settings.browser (chromium|firefox|webkit) ve headless'a göre tarayıcı başlatır."""
    browser_type = getattr(playwright, settings.browser)
    return browser_type.launch(headless=settings.headless)


def new_context(
    browser: Browser,
    settings: Settings,
    *,
    video_dir: Path | None = None,
) -> BrowserContext:
    """Yeni bir context oluşturur; istenirse video kaydını açar, varsayılan timeout'u uygular."""
    context = browser.new_context(
        record_video_dir=str(video_dir) if video_dir else None,
    )
    context.set_default_timeout(settings.default_timeout)
    return context
