# Agent / LLM Kuralları

Bu proje için kurallar [`CLAUDE.md`](CLAUDE.md) ve kanonik kaynak [`docs/llm_rules.md`](docs/llm_rules.md)
dosyalarındadır. Özet:

- **Thin wrapper** — Playwright/Appium'u sarma; auto-wait + locator kullan.
- **Test "ne"yi test eder**; driver/capability/config detayı `framework/`'tedir.
- **Sır/capability testte olmaz** → `.env` + `config/mobile_devices.json`.
- **Dış servise bağımlı test yok** → lokal/mock (bundled HTML, `pytest-httpserver`).
- Tip anotasyonu + docstring + `pathlib`; `time.sleep` yok.

Nereye ne: web testi `tests/web/`, api `tests/api/`, mobil `tests/mobile/`; web POM `pages/web/`,
mobil POM `pages/mobile/`; çekirdek yetenek `framework/<alan>/`; ortak fixture `conftest.py`.

Komutlar: `uv sync --extra dev` → `playwright install chromium` → `pytest -m web|api|mobile`;
kalite: `ruff check .`, `mypy framework`.
