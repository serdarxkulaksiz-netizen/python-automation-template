# Test Otomasyon Framework Çekirdeği

Java/Selenium yapısından **Python + Playwright (web) + Appium (mobil)** yapısına geçiş için
kurulmuş, yeniden kullanılabilir, **LLM-dostu** kurumsal test otomasyon çekirdeği.

- **Web testleri:** Playwright · **API testleri:** httpx · **Mobil testleri:** Appium / Visiumfarm
- **Çatı:** pytest · **Raporlama:** Allure · **Config:** pydantic-settings (`.env`)
- **Page Object Model** (web ve mobil ayrı) · **Paralel + retry** · **Docker** · cross-platform (Mac/Windows)

> Bu Faz 1'dir: çalışan çekirdek + örnekler + kurallar. **Çalışma zamanında AI yoktur**;
> mimari ileride AI ve kurumsal CI için temiz bırakılmıştır (bkz. [`docs/ai_roadmap.md`](docs/ai_roadmap.md)).

---

## İçindekiler
1. [Klasör yapısı](#klasör-yapısı)
2. [Önkoşullar](#önkoşullar)
3. [Kurulum (Mac)](#kurulum-mac)
4. [`.env` ayarı](#env-ayarı)
5. [Testleri çalıştırma](#testleri-çalıştırma)
6. [Allure raporu](#allure-raporu)
7. [Mobil testler (Appium / Visiumfarm)](#mobil-testler-appium--visiumfarm)
8. [Akış: Mac → GitHub → Windows](#akış-mac--github--windows)
9. [Yeni senaryo yazma](#yeni-senaryo-yazma)
10. [Kod kalitesi](#kod-kalitesi)
11. [Docker](#docker)
12. [Yeni projeye özelleştirme](#yeni-projeye-özelleştirme)
13. [Sorun giderme](#sorun-giderme)

---

## Klasör yapısı

```
framework/        Çekirdek (importable): config, logging, api, web, mobile, reporting, ai
  config/         pydantic-settings ayarları (settings.py)
  logging/        ortak logger + (no-op) masking katmanı
  api/            httpx ApiClient
  web/            Playwright browser/context fabrikaları
  mobile/         cihaz profili → capability → Appium driver
  reporting/      hata anı artifact toplama + Allure
  ai/             FAZ 2/3 yer tutucu (boş)
pages/            Page Object Model — web/ ve mobile/ ayrı
tests/            web/ · api/ · mobile/ örnek testler + fixtures/web/login.html
config/           mobile_devices.example.json (gerçek dosya .gitignore'da)
docs/             llm_rules, selector_strategy, migration, ai_roadmap
ci/               Jenkins + GitLab scaffold (Faz 2)
.github/workflows/ci.yml   basit GitHub Actions (aktif)
conftest.py       ortak fixture'lar + hook'lar
pyproject.toml    bağımlılıklar + araç ayarları (uv & pip uyumlu)
```

---

## Önkoşullar

| Gereksinim | Web/API | Mobil | Not |
|------------|:------:|:-----:|-----|
| Python 3.11+ | ✅ | ✅ | `python --version` |
| [uv](https://docs.astral.sh/uv/) (önerilir) | ✅ | ✅ | yoksa `pip` kullanılır |
| Appium Server 2.x | – | ✅ | `local` target için (`npm i -g appium`) |
| Android SDK / emülatör | – | ✅ (Android) | Mac & Windows |
| Xcode | – | ✅ (iOS) | **yalnızca Mac** |
| Visiumfarm erişimi | – | ✅ (visiumfarm) | uzak; her iki OS'tan |
| Allure CLI | – | – | yalnızca raporu **görüntülemek** için |

> Playwright tarayıcıları `playwright install` ile gelir; ayrıca Node.js kurmana gerek yoktur.

---

## Kurulum (Mac)

```bash
# 1) uv ile (önerilir)
uv sync --extra dev
uv run playwright install chromium

# (uv yoksa) pip ile:
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
playwright install chromium
```

> **uv.lock:** Repoya henüz eklenmedi. Birebir tekrarlanabilir kurulum için bir kez
> `uv lock` çalıştırıp `uv.lock`'u commit'leyin (Mac & Windows aynı sürümleri kullanır).

---

## `.env` ayarı

```bash
cp .env.example .env      # Windows: copy .env.example .env
```

`.env` boş/varsayılan değerlerle de çalışır: web örneği lokal `login.html`, API örneği lokal
stub kullanır (internet gerekmez). Kendi uygulamanı test ederken `WEB_BASE_URL` / `API_BASE_URL`
ve mobil ayarlarını doldur.

---

## Testleri çalıştırma

```bash
pytest                      # tümü (mobil MOBILE_ENABLED=false ise skip)
pytest -m web               # sadece web
pytest -m api               # sadece API
pytest -m "web or api"      # web + api (CI'da kullanılan)
pytest -m smoke             # sadece smoke
pytest -n auto              # paralel (pytest-xdist)
pytest --reruns 2           # flaky testleri 2 kez tekrar dene (pytest-rerunfailures)
pytest tests/web/test_login_web.py::test_basarili_giris   # tek test
```

> Windows'ta `make` yoktur; yukarıdaki komutları doğrudan (gerekirse `uv run pytest ...`)
> çalıştır. Mac/Linux'ta kısayollar için `make help`.

---

## Allure raporu

```bash
pytest                      # allure-results/ klasörünü üretir
allure serve allure-results # raporu tarayıcıda aç (Allure CLI gerekir)
```

Test **fail** olduğunda Allure'a otomatik eklenir: **screenshot, DOM snapshot, console log,
network log, Playwright trace, video**.

Allure CLI kurulumu: `brew install allure` (Mac) / `scoop install allure` (Windows).

---

## Mobil testler (Appium / Visiumfarm)

Test kodu capability/key **bilmez**; cihaz seçimi `.env` + `config/mobile_devices.json` ile yapılır.

```bash
# 1) Cihaz profillerini hazırla
cp config/mobile_devices.example.json config/mobile_devices.json   # Win: copy ...
#    → vf:accessKey, udid, bundleId/appPackage vb. doldur

# 2) .env'i ayarla
#    MOBILE_ENABLED=true
#    MOBILE_TARGET=visiumfarm        # veya local
#    PLATFORM=ios                    # veya android
#    DEVICE_PROFILE=iphone_15_pro
#    VISIUM_SERVER_URL=...           # visiumfarm için
#    APPIUM_SERVER_URL=http://127.0.0.1:4723   # local için

# 3) Çalıştır
pytest -m mobile
```

- **Hedefler:** `local` (emülatör/simülatör veya `appium:udid` ile fiziksel cihaz) ve
  `visiumfarm` (uzak). `MOBILE_TARGET` ile seçilir.
- **Platform notu:** iOS yalnızca Mac'te; Android local Mac & Windows'ta; Visiumfarm her iki OS'tan.
- `MOBILE_ENABLED=false` iken mobil testler **skip** olur (hata vermez).

Key'in açık tutulması (Faz 1) ve ileride güvenli kaynağa taşınması için bkz.
`framework/mobile/capabilities.py` → `AccessKeyResolver`.

---

## Akış: Mac → GitHub → Windows

Bu çekirdeğin birincil kullanım senaryosu:

### A) Mac'te (oluştur & push)
```bash
git init
git add .
git commit -m "İlk commit: otomasyon framework çekirdeği"
git branch -M main
git remote add origin https://github.com/<kullanıcı>/<repo>.git
git push -u origin main
```
> `.gitignore` sayesinde `.env` ve gerçek `config/mobile_devices.json` push'lanmaz.

### B) Windows iş bilgisayarında (clone & çalıştır)
```powershell
git clone https://github.com/<kullanıcı>/<repo>.git
cd <repo>

# uv ile (önerilir)
uv sync --extra dev
uv run playwright install chromium

# (uv yoksa) pip ile
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
playwright install chromium

copy .env.example .env
uv run pytest -m "web or api"      # veya: pytest -m "web or api"
```

`.gitattributes` satır sonlarını normalize eder; `pathlib` sayesinde yollar her iki OS'ta
çalışır. Web örneği lokal HTML, API örneği lokal stub kullandığından **internet olmadan** geçer.

---

## Yeni senaryo yazma

**Web (60 saniyede):**
```python
# tests/web/test_arama.py
import pytest
from playwright.sync_api import Page, expect
from pages.web.login_page import LoginPage   # kendi POM'unu ekle

@pytest.mark.web
def test_ornek(page: Page, settings) -> None:
    page.goto(settings.web_base_url)
    expect(page.get_by_role("heading")).to_be_visible()
```

**Mobil:** `pages/mobile/` altında `BaseScreen`'ten bir ekran türet, `tests/mobile/` altında
`mobile_driver` fixture'ını kullanan bir test yaz. Ayrıntı: [`docs/llm_rules.md`](docs/llm_rules.md).

> LLM ile kod üretirken `CLAUDE.md`/`AGENTS.md` ve `docs/` otomatik bağlam sağlar.

---

## Kod kalitesi

```bash
ruff check .          # lint
ruff format .         # format
mypy framework        # tip kontrolü
pre-commit install    # commit öncesi otomatik kontrol (bir kez)
```

---

## Docker

```bash
docker compose run --rm tests      # web+api testleri konteynerde; sonuçlar host'a yazılır
```

---

## Yeni projeye özelleştirme

1. **Paket adını değiştir (opsiyonel):** `framework/` jeneriktir. İstersen şirket/proje adıyla
   yeniden adlandır; `pyproject.toml` (`[tool.hatch...] packages`, `known-first-party`, `mypy files`),
   importlar ve `conftest.py` referanslarını güncelle.
2. **Base URL'ler:** `.env` içinde `WEB_BASE_URL` / `API_BASE_URL`.
3. **Cihazlar:** `config/mobile_devices.json` profillerini doldur.
4. **Örnekleri uyarla:** `pages/`, `tests/` içindeki örnekleri kendi uygulamana göre değiştir.
5. **CI:** GitHub Actions hazır; Jenkins/GitLab için `ci/` scaffold'unu Faz 2'de aktive et.

---

## Sorun giderme

| Sorun | Çözüm |
|-------|-------|
| `playwright` tarayıcı bulunamadı | `playwright install chromium` çalıştır |
| `ModuleNotFoundError: framework` | Kök dizinde misin? `pip install -e .` veya `uv sync` |
| Mobil test hep skip | `.env` → `MOBILE_ENABLED=true` |
| `Cihaz profili dosyası bulunamadı` | `config/mobile_devices.json` oluştur (example'dan kopyala) |
| Visiumfarm bağlanmıyor | `VISIUM_SERVER_URL` + profildeki `vf:accessKey` doğru mu? |
| `allure: command not found` | Allure CLI kur (yalnızca rapor görüntüleme için) |
| Windows'ta `make` yok | Doğrudan `uv run pytest ...` kullan |
