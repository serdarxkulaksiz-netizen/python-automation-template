"""Örnek mobil ekran (iskelet) — Page Object Model.

Bu bir İSKELETtir: gerçek uygulamanıza göre locator'ları ve aksiyonları doldurun.
Appium'da locator stratejisi platforma göre değişebilir:
    - Android: AppiumBy.ID ("com.example:id/title"), AppiumBy.ACCESSIBILITY_ID, ...
    - iOS:     AppiumBy.ACCESSIBILITY_ID ("title"), AppiumBy.IOS_PREDICATE, ...

Tercih sırası: accessibility id (platform-bağımsız) > id > predicate/uiautomator > xpath (son çare).
"""

from __future__ import annotations

from pages.mobile.base_screen import BaseScreen


class HomeScreen(BaseScreen):
    # --- Örnek locator'lar (kendi uygulamanıza göre değiştirin) -----------------
    # TITLE = (AppiumBy.ACCESSIBILITY_ID, "title")

    def is_loaded(self) -> bool:
        """Ekranın açıldığını doğrular.

        İSKELET: şu an sadece aktif bir Appium oturumu olup olmadığına bakar.
        Gerçek kullanımda bir locator'ın görünürlüğünü bekleyin, örn.:
            self.wait.until(EC.visibility_of_element_located(self.TITLE))
            return True
        """
        return self.driver.session_id is not None
