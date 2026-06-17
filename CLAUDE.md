# Proje Kuralları (Claude / LLM)

Bu, Java/Selenium'dan geçiş için kurulan **Python + Playwright + Appium** test otomasyon
çekirdeğidir. Aşağıdaki kurallara uy. Detaylı sürüm: [`docs/llm_rules.md`](docs/llm_rules.md).

## Altın kurallar
- **Thin wrapper.** Playwright/Appium'u kalın katmanla sarma; auto-wait + locator API'sini kullan.
- **Test "ne"yi test eder, "nasıl"ı bilmez.** Driver/capability/config detayı `framework/`'tedir.
- **Sır/capability testte olmaz.** `vf:accessKey`, URL, cihaz adı → `.env` + `config/mobile_devices.json`.
- **Dış servise bağımlı test yazma.** Lokal/mock kullan (bundled HTML, `pytest-httpserver`).
- **Tip anotasyonu + docstring + `pathlib`** (cross-platform; `time.sleep` yok).

## Nereye ne yazılır
- Web testi → `tests/web/test_*.py` · API → `tests/api/` · Mobil → `tests/mobile/`
- Web POM → `pages/web/` · Mobil POM → `pages/mobile/`
- Yeni çekirdek yetenek → `framework/<alan>/` · Ortak fixture → `conftest.py`

## Komutlar
- Kurulum: `uv sync --extra dev` (veya `pip install -e ".[dev]"`) + `playwright install chromium`
- Test: `pytest -m web` / `-m api` / `-m mobile`
- Kalite: `ruff check .` · `ruff format .` · `mypy framework`

## Referanslar
- Selector seçimi: [`docs/selector_strategy.md`](docs/selector_strategy.md)
- Geçiş rehberi: [`docs/migration_java_selenium_to_playwright.md`](docs/migration_java_selenium_to_playwright.md)
- AI yol haritası (runtime AI YOK): [`docs/ai_roadmap.md`](docs/ai_roadmap.md)
