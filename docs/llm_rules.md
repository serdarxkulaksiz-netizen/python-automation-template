# LLM & Geliştirici Kuralları

Bu dosya, framework'te kod üretirken (insan veya LLM) uyulması gereken **kanonik** kuralları
içerir. `CLAUDE.md` ve `AGENTS.md` bunun kısa özetidir. Amaç: kod her zaman **doğru yerde,
doğru standartta** üretilsin; böylece LLM'ler bağlamı kolay anlasın.

---

## 1. Altın kurallar

1. **Thin wrapper.** Playwright veya Appium driver'ını kalın bir katmanla SARMALAMA.
   Playwright zaten auto-wait + güçlü locator + web-first assertion sunar. Eski Selenium
   alışkanlığıyla yazılan ağır BasePage bir anti-pattern'dir.
2. **Test kodu "ne"yi test eder, "nasıl"ı bilmez.** Driver kurulumu, capability, key, config
   gibi detaylar `framework/` katmanındadır. Testler sadece fixture + Page Object kullanır.
3. **Sır ve capability testte olmaz.** `vf:accessKey`, URL, cihaz adı vb. test dosyalarına
   yazılmaz; `.env` + `config/mobile_devices.json` + `framework/` üzerinden gelir.
4. **Dış servise bağımlı test yazma.** Örnekler lokal/mock'tur (bundled HTML, `pytest-httpserver`).
5. **Her şey tip-anotasyonlu ve docstring'li.** `from __future__ import annotations` kullan.
6. **Cross-platform.** Yollar her zaman `pathlib.Path`; hardcode `/` yok.

---

## 2. Klasör mantığı — ne nereye?

| Eklemek istediğin | Konum |
|-------------------|-------|
| Web testi | `tests/web/test_*.py` |
| API testi | `tests/api/test_*.py` |
| Mobil testi | `tests/mobile/test_*.py` |
| Web sayfa nesnesi (POM) | `pages/web/*.py` |
| Mobil ekran nesnesi (POM) | `pages/mobile/*.py` |
| Ortak fixture/hook | `conftest.py` |
| Yeni çekirdek yetenek (client, util, driver) | `framework/<alan>/` |
| Cihaz profili | `config/mobile_devices.json` (örnek: `*.example.json`) |

---

## 3. Yeni WEB testi nasıl eklenir?

1. Gerekirse `pages/web/` altına bir Page Object ekle (bkz. `pages/web/login_page.py`).
2. `tests/web/test_<özellik>.py` oluştur.
3. `page` fixture'ını al, Page Object'i kullan, **Playwright `expect`** ile doğrula:

```python
import pytest
from playwright.sync_api import Page, expect
from pages.web.login_page import LoginPage

@pytest.mark.web
def test_giris(page: Page, settings) -> None:
    login = LoginPage(page)
    login.open(settings.web_base_url)
    login.login("user", "pass")
    expect(login.message).to_have_text("Giriş başarılı")
```

## 4. Yeni Page Object (web) nasıl yazılır?

- `BasePage`'ten türet, locator'ları `__init__`'te tanımla (selector önceliği için
  bkz. [`selector_strategy.md`](selector_strategy.md)).
- Aksiyonları anlamlı metotlara koy (`login`, `add_to_cart` ...). Assertion'ı testte yap.

## 5. Yeni API testi nasıl eklenir?

- `framework.api.ApiClient` kullan. Gerçek API için `api_client` fixture'ı; izole test için
  `pytest-httpserver` ile lokal stub (bkz. `tests/api/test_users_api.py`).

## 6. Yeni mobil testi / ekranı nasıl eklenir?

- Ekran nesnesi: `pages/mobile/` altında `BaseScreen`'ten türet; locator'lar `AppiumBy` ile.
- Test: `mobile_driver` fixture'ını al. Cihaz seçimi `.env` (MOBILE_TARGET/PLATFORM/DEVICE_PROFILE).
- `MOBILE_ENABLED=false` ise testler otomatik **skip** olur.

---

## 7. İsimlendirme & stil

- Dosya/fonksiyon: `snake_case`. Sınıf: `PascalCase`.
- Test fonksiyonları açıklayıcı (Türkçe olabilir): `test_basarili_giris`.
- Marker kullan: `@pytest.mark.web | api | mobile | smoke | regression`.
- Lint/format: `ruff`. Tip: `mypy framework`. Commit öncesi: `pre-commit`.

## 8. Yapma (anti-pattern'ler)

- ❌ `time.sleep()` ile bekleme (Playwright auto-wait / Appium WebDriverWait kullan).
- ❌ Testte `webdriver.Remote(...)` veya capability sözlüğü kurma.
- ❌ Locator'ları kırılgan XPath ile yazma (son çare; bkz. selector_strategy).
- ❌ `.env` veya `mobile_devices.json` (gerçek) commit'leme.
- ❌ Playwright/Appium'u gizleyen kalın wrapper sınıfları.
