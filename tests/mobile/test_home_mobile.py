"""Örnek MOBİL test (Appium / Visiumfarm) — İSKELET.

Bu test gerçek bir cihaz/sunucu gerektirir:
    - Lokal: bilgisayarında çalışan bir Appium sunucusu + emülatör/simülatör veya
      USB/Wi-Fi ile bağlı fiziksel cihaz.
    - Visiumfarm: VISIUM_SERVER_URL + cihaz profilindeki vf:accessKey.

Varsayılan olarak MOBILE_ENABLED=false → bu test SKIP olur (hata vermez). Çalıştırmak için:
    1) .env içinde MOBILE_ENABLED=true ve MOBILE_TARGET / PLATFORM / DEVICE_PROFILE ayarla,
    2) config/mobile_devices.json içinde ilgili profili doldur,
    3) pytest -m mobile

Test kodu capability/key BİLMEZ; sadece `mobile_driver` fixture'ını kullanır.
"""

from __future__ import annotations

import allure
import pytest

from pages.mobile.home_screen import HomeScreen


@allure.feature("Mobil Ana Ekran")
@pytest.mark.mobile
def test_ana_ekran_acilir(mobile_driver) -> None:
    home = HomeScreen(mobile_driver)
    # İSKELET doğrulaması: gerçek uygulamanızda bir locator görünürlüğüyle değiştirin.
    assert home.is_loaded()
