"""Appium driver fabrikası — hedefe (local | visiumfarm) göre driver başlatır.

`create_driver(settings)`:
    1. CapabilityBuilder ile cihaz profilinden capability üretir,
    2. platforma göre (ios → XCUITest, android → UiAutomator2) options nesnesi hazırlar,
    3. MOBILE_TARGET'a göre seçilen sunucu URL'ine `webdriver.Remote` ile bağlanır.

Test kodu bu fonksiyonu bile doğrudan çağırmaz; `mobile_driver` fixture'ı çağırır.
"""

from __future__ import annotations

from typing import Any

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

from framework.config.settings import Settings
from framework.logging.logger import get_logger
from framework.mobile.capabilities import CapabilityBuilder
from framework.mobile.profiles import MobileDeviceProfileLoader

log = get_logger(__name__)


def build_capabilities(settings: Settings) -> dict[str, Any]:
    """Settings'teki platform + profile için capability sözlüğü üretir."""
    loader = MobileDeviceProfileLoader(settings.mobile_device_config_path)
    builder = CapabilityBuilder(loader)
    return builder.build(settings.platform, settings.device_profile)


def _build_options(platform: str, capabilities: dict[str, Any]) -> Any:
    options = XCUITestOptions() if platform == "ios" else UiAutomator2Options()
    options.load_capabilities(capabilities)
    return options


def create_driver(settings: Settings) -> webdriver.Remote:
    """Mobil driver oluşturur. Sunucu URL'i tanımsızsa anlamlı hata verir."""
    server_url = settings.mobile_server_url
    if not server_url:
        raise RuntimeError(
            f"MOBILE_TARGET='{settings.mobile_target}' için sunucu URL'i boş. "
            f".env içinde {'VISIUM_SERVER_URL' if settings.mobile_target == 'visiumfarm' else 'APPIUM_SERVER_URL'} ayarlayın."
        )

    capabilities = build_capabilities(settings)
    options = _build_options(settings.platform, capabilities)

    log.info(
        "Appium driver başlatılıyor → target=%s platform=%s profile=%s url=%s",
        settings.mobile_target,
        settings.platform,
        settings.device_profile,
        server_url,
    )
    return webdriver.Remote(command_executor=server_url, options=options)
