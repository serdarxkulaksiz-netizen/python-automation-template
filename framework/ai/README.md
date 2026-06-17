# `framework/ai/` — AI Extension Point (Faz 2/3)

> **Bu klasör Faz 1'de bilinçli olarak boştur. Çalışan kod ve runtime AI çağrısı YOKTUR.**

Amaç: ileride eklenecek AI yeteneklerinin **nereye** geleceğini bugünden sabitlemek, böylece
o gün geldiğinde framework'ün geri kalanını (test, driver, config) değiştirmek gerekmesin.

## Neden şimdi boş?

Faz 1'in hedefi LLM'lerin **kod üretmesini kolaylaştıran** temiz bir çekirdek. Yani LLM
desteği "kod yazım aşamasında" (insan + IDE/LLM) alınır — çalışma zamanında değil. Bu yüzden:

- Kurallar `CLAUDE.md` / `AGENTS.md` ve `docs/llm_rules.md`'dedir.
- Selector standardı `docs/selector_strategy.md`'dedir (self-healing'in geleceği yer).
- Hata anı artifact'leri (`framework/reporting/artifacts.py`) AI'ın gelecekte tüketeceği veridir.

## Planlanan yetenekler

| Faz | Yetenek | Girdi | Çıktı |
|-----|---------|-------|-------|
| 2 | Failure analysis | artifact seti (screenshot/DOM/console/network/trace) | hata kök-neden özeti |
| 2 | Self-healing locator | selector metadata + DOM snapshot | önerilen alternatif locator |
| 2 | AI test üretimi | gereksinim + mevcut POM | taslak test/sayfa kodu |
| 3 | Runtime AI | canlı çalıştırma | dinamik karar/onarım |

Detay: [`docs/ai_roadmap.md`](../../docs/ai_roadmap.md)
