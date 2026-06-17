# Java/Selenium → Python/Playwright Geçiş Rehberi

Bu doküman, eski **Java + Selenium** framework'ünden bu **Python + Playwright (+ Appium)**
çekirdeğine geçişin mantığını ve adımlarını anlatır.

## Neden geçiş?

- Eski yapı eski ve karmaşık; LLM desteği almak zor.
- Playwright modern: auto-wait, güçlü locator, trace/video, hızlı paralel çalışma.
- Python + temiz mimari → LLM'lerin kod üretmesi çok daha kolay.

## Kavram eşleme tablosu

| Java + Selenium | Python + Playwright | Not |
|-----------------|---------------------|-----|
| `WebDriver driver` | `Page page` | Playwright'ta birim "page"tir |
| `driver.get(url)` | `page.goto(url)` | |
| `By.id / By.cssSelector` + `findElement` | `page.get_by_role/label/test_id`, `page.locator` | Önce role/label/test-id |
| `WebDriverWait` + `ExpectedConditions` | **gerekmez** (auto-wait) | Playwright eylemden önce otomatik bekler |
| `Thread.sleep()` | **asla** | Auto-wait veya `expect(...)` kullan |
| `Assert.assertEquals` | `expect(locator).to_have_text(...)` | Web-first, otomatik retry'lı assertion |
| PageFactory `@FindBy` | POM'da `__init__`'te locator | Annotation yok, açık ve okunur |
| TestNG/JUnit | **pytest** | marker, fixture, parametrize |
| Maven/Gradle | **uv + pyproject.toml** | tek dosyada bağımlılık + araç ayarı |
| Selenium Grid | Playwright paralel (`-n auto`) / Appium hub (mobil) | |
| Mobil: Appium (Java) | **Appium (Python)** | Mobil tarafı Appium ile DEVAM eder |

## En sık yapılan hatalar (yapma!)

1. **Selenium wrapper'ını birebir taşımak.** Playwright'ı saran kalın `BasePage` yazma —
   auto-wait/locator'ı boğar. Bkz. [`selector_strategy.md`](selector_strategy.md), [`llm_rules.md`](llm_rules.md).
2. **Explicit wait taşımak.** `WebDriverWait` mantığını Playwright'a kopyalama; gerek yok.
3. **XPath bağımlılığı.** Selenium'da yaygın olan XPath'leri olduğu gibi taşıma; role/label/test-id'ye çevir.

## Fazlı geçiş planı (öneri)

1. **Faz 1 (bu repo):** Çekirdek + örnek web/api/mobil + kurallar/dokümantasyon hazır.
2. **Pilot:** 1–2 kritik akışı (örn. login + bir ana senaryo) yeni framework'te yaz, kıyasla.
3. **Aşamalı taşıma:** Modül modül; her modülde Selenium testi → Playwright POM'a çevrilir.
4. **Mobil:** Appium testleri Python'a taşınır; cihaz profilleri `mobile_devices.json`'a girer.
5. **CI (Faz 2):** Jenkins/GitLab pipeline'ları (`ci/`) aktive edilir; secret yönetimi eklenir.
6. **Emeklilik:** Eski Java framework yalnızca taşınmamış testler kalmayınca kapatılır.
