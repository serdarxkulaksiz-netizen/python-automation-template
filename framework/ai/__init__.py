"""AI extension point — FAZ 2/3 için yer tutucu paket.

ÖNEMLİ: Bu fazda (Faz 1) burada ÇALIŞAN HİÇBİR KOD YOKTUR ve hiçbir runtime AI
çağrısı yapılmaz. Bu paket bilinçli olarak boş bırakılmıştır; amacı yarın eklenecek
AI yeteneklerinin "nereye" geleceğini bugünden netleştirmektir.

Planlanan yetenekler ve girdileri için bkz: docs/ai_roadmap.md
    - Faz 2: failure analysis, self-healing locator, AI destekli test üretimi (ALTYAPI).
    - Faz 3: gerçek runtime AI entegrasyonu.

Bu paket için tasarım kuralı: AI özellikleri eklendiğinde framework'ün geri kalanı
(test, driver, config) DEĞİŞMEMELİDİR — entegrasyon yalnızca buradaki arayüzler ve
mevcut extension point'ler (örn. reporting/artifacts.py çıktısı) üzerinden olur.
"""
