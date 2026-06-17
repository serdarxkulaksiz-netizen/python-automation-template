"""Kurumsal test otomasyon framework çekirdeği (Faz 1).

Alt paketler:
    config     — pydantic-settings tabanlı konfigürasyon (tek kaynak).
    logging    — ortak logger + (Faz 1'de no-op) hassas veri maskeleme katmanı.
    api        — httpx tabanlı ince API istemcisi.
    web        — Playwright browser/context fabrikaları.
    mobile     — Appium / Visiumfarm cihaz profili → capability → driver zinciri.
    reporting  — hata anında artifact toplama (screenshot/trace/video/DOM/...) + Allure.
    ai         — Faz 2/3 için extension point (şu an placeholder, runtime AI YOK).

Tasarım ilkesi: test kodu mümkün olduğunca "ince" kalır; tüm karmaşıklık (driver,
capability, config, raporlama) bu çekirdekte toplanır. Böylece hem bakım kolaylaşır
hem de LLM'ler kodu doğru yerde/standartta üretebilir.
"""

__version__ = "0.1.0"
