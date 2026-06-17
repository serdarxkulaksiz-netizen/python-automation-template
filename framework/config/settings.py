"""Framework konfigürasyonu — pydantic-settings ile tip güvenli, tek kaynak.

Değerler önce ortam değişkenlerinden, yoksa `.env` dosyasından okunur. Her alanın
makul bir varsayılanı vardır; böylece `.env` olmadan da (örnek/lokal testler için)
çalışır. Erişim her zaman `get_settings()` üzerinden yapılır (cache'li).
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Tüm framework ayarları. Alanlar `.env` içindeki BÜYÜK_HARF anahtarlarla eşleşir."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # .env içinde fazladan anahtar varsa hata verme
        case_sensitive=False,  # WEB_BASE_URL ↔ web_base_url
    )

    # ----- Genel -----
    app_env: Literal["dev", "staging", "prod"] = "dev"
    log_level: str = "INFO"
    artifacts_dir: Path = Path("artifacts")

    # ----- Web (Playwright) -----
    web_base_url: str = ""  # boşsa örnek test lokal login.html kullanır
    browser: Literal["chromium", "firefox", "webkit"] = "chromium"
    headless: bool = True
    default_timeout: int = 30000  # milisaniye

    # ----- API (httpx) -----
    api_base_url: str = ""  # boşsa örnek test lokal stub sunucu kullanır

    # ----- Mobil (Appium / Visiumfarm) -----
    mobile_enabled: bool = False
    mobile_target: Literal["local", "visiumfarm"] = "visiumfarm"
    platform: Literal["ios", "android"] = "ios"
    device_profile: str = "iphone_15_pro"
    mobile_device_config_path: Path = Path("config/mobile_devices.json")
    appium_server_url: str = "http://127.0.0.1:4723"  # local target
    visium_server_url: str = ""  # visiumfarm target (panelden alınır)

    @property
    def mobile_server_url(self) -> str:
        """Seçili mobil hedefe göre kullanılacak Appium endpoint'i döndürür."""
        if self.mobile_target == "visiumfarm":
            return self.visium_server_url
        return self.appium_server_url


@lru_cache
def get_settings() -> Settings:
    """Tekil (cache'li) Settings örneği. Her yerde bunu kullan."""
    return Settings()
