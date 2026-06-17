# AI Yol Haritası (Faz 2 / Faz 3)

> **Faz 1'de (bugün) çalışma zamanında AI YOKTUR.** Bu doküman, AI yeteneklerinin ileride
> nereye/nasıl ekleneceğini önceden netleştirir; böylece o gün framework'ün geri kalanını
> değiştirmek gerekmez.

## Faz tanımları

| Faz | Kapsam | Durum |
|-----|--------|-------|
| **1** | LLM-dostu çekirdek: temiz yapı, kurallar, dokümantasyon, örnekler. | ✅ Bu sprint |
| **2** | AI **altyapısı**: failure analysis, self-healing locator, AI test üretimi (offline/yardımcı). | Planlı |
| **3** | **Runtime** AI entegrasyonu: çalışma anında dinamik karar/onarım. | Planlı |

## Faz 1'de bırakılan extension point'ler

1. **`framework/ai/`** — boş yer tutucu paket. AI kodu buraya gelecek; framework'ün geri
   kalanı (test/driver/config) değişmeden entegre olacak.
2. **Hata anı artifact seti** — `framework/reporting/artifacts.py` her fail'de
   screenshot + DOM snapshot + console + network + trace + video toplar. Bu, Faz 2
   "failure analysis" ve "self-healing"in **girdi verisidir**.
3. **Selector metadata standardı** — `docs/selector_strategy.md`. Self-healing'in kırılan
   locator'a alternatif önermesi için konvansiyon bugünden tanımlı.
4. **`AccessKeyResolver` / `MaskingPolicy`** — `framework/mobile/capabilities.py` ve
   `framework/logging/masking.py`. Bugün no-op; AI/otomasyon servislerine güvenli erişim
   gerektiğinde tek noktadan açılır.

## Planlanan yetenekler ve girdileri

| Faz | Yetenek | Girdi | Çıktı | Bağlanacağı yer |
|-----|---------|-------|-------|------------------|
| 2 | Failure analysis | artifact seti | kök-neden özeti | `framework/ai/` + raporlama |
| 2 | Self-healing locator | selector metadata + DOM snapshot | alternatif locator önerisi | `framework/ai/` + POM |
| 2 | AI test üretimi | gereksinim + mevcut POM/örnekler | taslak test/sayfa kodu | IDE/LLM + `docs/llm_rules.md` |
| 3 | Runtime AI | canlı çalıştırma | dinamik karar/onarım | `framework/ai/` (runtime) |

## Tasarım ilkesi

AI eklenirken **test kodu ve mevcut çekirdek değişmemeli.** Entegrasyon yalnızca `framework/ai/`
arayüzleri ve hâlihazırda var olan extension point'ler (artifact çıktısı, selector metadata,
resolver/policy) üzerinden yapılır.
