# Selector Stratejisi

Kararlı (stabil) testlerin temeli doğru locator seçimidir. Kural: **kullanıcının gördüğü/
eriştiği şeye göre** seç; DOM yapısına veya otomatik üretilen sınıf adlarına bağlanma.

## Web (Playwright) — öncelik sırası

1. **Rol** — `page.get_by_role("button", name="Giriş yap")` (erişilebilirlik temelli, en sağlam)
2. **Label / Placeholder / Text** — `get_by_label("Parola")`, `get_by_placeholder(...)`, `get_by_text(...)`
3. **Test id** — `get_by_test_id("message")` (varsayılan attribute: `data-testid`)
4. **CSS** — `page.locator("css=...")` (yukarıdakiler mümkün değilse)
5. **XPath** — yalnızca son çare (kırılgan, okunması zor)

> İpucu: Uygulama ekibinden kritik elemanlara `data-testid` eklemelerini isteyin. Bu, hem
> testleri sağlamlaştırır hem de gelecekteki self-healing için güvenilir bir çapa olur.

## Mobil (Appium) — öncelik sırası

1. **Accessibility id** — `AppiumBy.ACCESSIBILITY_ID` (platform-bağımsız, tercih edilen)
2. **Id** — Android `AppiumBy.ID` ("paket:id/...")
3. **Predicate / UiAutomator** — iOS `IOS_PREDICATE`, Android `ANDROID_UIAUTOMATOR`
4. **XPath** — son çare (yavaş ve kırılgan)

## Appium mı, Playwright mı? (sık karışan nokta)

| Hedef | Araç |
|-------|------|
| Web uygulaması (masaüstü tarayıcı) | **Playwright** |
| Mobil **web** (mobil tarayıcı / responsive) | **Playwright** (cihaz emülasyonu) |
| **Native** mobil uygulama (iOS/Android app) | **Appium** |

---

## Selector metadata standardı (Faz 2 — self-healing tohumu)

Bugün locator'lar Page Object'lerde doğrudan tanımlanır (thin yaklaşım). Gelecekte AI destekli
self-healing eklenebilsin diye **öneri** olarak şu metadata konvansiyonunu benimseyin:

- Her kritik locator'a **anlamlı bir isim** verin (değişken adı yeterli).
- Birden fazla aday gerekiyorsa **birincil + yedek(ler)** sırasını belge/yorumla netleştirin.
- Locator'ın **neyi** temsil ettiğini docstring/yorumla yazın (AI'ın bağlamı için).

Faz 2'de bu metadata, hata anı artifact'leri (DOM snapshot — bkz.
`framework/reporting/artifacts.py`) ile birleştirilerek "kırılan locator'a alternatif öner"
mekanizmasına girdi olur. Bugün bu **yalnızca konvansiyondur**; runtime'da hiçbir AI çalışmaz.
