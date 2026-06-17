"""Ortak pytest fixture'ları ve hook'ları (proje kökü).

Buradaki fixture'lar tüm testlerde kullanılabilir:
    settings        — tekil Settings (config)
    browser         — Playwright tarayıcısı (session)
    page            — Playwright sayfası (function) + hata anında artifact toplama
    api_client      — Settings'ten httpx ApiClient (gerçek API testleri için)
    mobile_driver   — Appium driver (MOBILE_ENABLED=false ise testi skip eder)

Hook'lar:
    pytest_configure         — marker'lar + Allure environment.properties
    pytest_runtest_makereport — her aşamanın sonucunu item'a iliştirir (artifact için)
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from pathlib import Path

import pytest

from framework.config.settings import Settings, get_settings
from framework.logging.logger import get_logger
from framework.reporting import artifacts

log = get_logger("conftest")


# ===========================================================================
# Hook'lar
# ===========================================================================
def pytest_configure(config: pytest.Config) -> None:
    """Allure 'Environment' bilgisini yazar (markers pyproject.toml'da tanımlı)."""
    artifacts.write_allure_environment(get_settings())


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Her test aşamasının (setup/call/teardown) sonucunu item üzerine kaydeder.

    Böylece fixture teardown'ında 'bu test fail oldu mu?' sorusunu yanıtlayıp
    yalnızca hata durumunda artifact toplayabiliriz. (pytest 8+ wrapper API'si.)
    """
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report


def _test_failed(request: pytest.FixtureRequest) -> bool:
    for phase in ("setup", "call"):
        rep = getattr(request.node, f"rep_{phase}", None)
        if rep is not None and rep.failed:
            return True
    return False


def _safe_name(node_name: str) -> str:
    """Test adını dosya adı olarak güvenli hale getirir (Win/Mac uyumlu)."""
    return re.sub(r"[^\w.-]+", "_", node_name)


# ===========================================================================
# Genel fixture'lar
# ===========================================================================
@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


# ===========================================================================
# Web (Playwright)
# ===========================================================================
@pytest.fixture(scope="session")
def _playwright() -> Iterator[object]:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        yield pw


@pytest.fixture(scope="session")
def browser(_playwright: object, settings: Settings) -> Iterator[object]:
    from framework.web.browser import launch_browser

    browser = launch_browser(_playwright, settings)  # type: ignore[arg-type]
    yield browser
    browser.close()


@pytest.fixture
def page(browser: object, settings: Settings, request: pytest.FixtureRequest) -> Iterator[object]:
    """Playwright sayfası. Hata olursa screenshot/DOM/console/network/trace/video toplar."""
    artifacts_dir = Path(settings.artifacts_dir)
    video_dir = artifacts_dir / "videos"
    video_dir.mkdir(parents=True, exist_ok=True)

    context = browser.new_context(record_video_dir=str(video_dir))  # type: ignore[attr-defined]
    context.set_default_timeout(settings.default_timeout)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()

    # Canlı kayıtlar (page açıkken biriktirilir)
    console_logs: list[str] = []
    network_logs: list[str] = []
    page.on("console", lambda msg: console_logs.append(f"[{msg.type}] {msg.text}"))
    page.on(
        "response",
        lambda resp: network_logs.append(f"{resp.status} {resp.request.method} {resp.url}"),
    )

    yield page

    failed = _test_failed(request)
    test_name = _safe_name(request.node.name)

    # 1) Page hâlâ açıkken: screenshot + DOM + console + network
    if failed:
        artifacts.attach_live_web_artifacts(
            page, console_logs, network_logs, artifacts_dir, test_name
        )

    # 2) trace/video context kapandıktan sonra hazır olur.
    #    Disk şişmesin diye SADECE hata durumunda diske yazılır/saklanır.
    trace_path = artifacts_dir / f"{test_name}-trace.zip"
    if failed:
        context.tracing.stop(path=str(trace_path))
    else:
        context.tracing.stop()  # izi diske yazma
    video = page.video
    context.close()

    if failed:
        artifacts.attach_trace(trace_path)
        artifacts.attach_video(video.path() if video else None)
    elif video:
        # Başarılı testin videosunu sakla­ma (Playwright her zaman kaydeder).
        try:
            Path(video.path()).unlink(missing_ok=True)
        except Exception as exc:  # noqa: BLE001
            log.debug("Geçici video silinemedi: %s", exc)


# ===========================================================================
# API (httpx)
# ===========================================================================
@pytest.fixture
def api_client(settings: Settings) -> Iterator[object]:
    """Settings'teki API_BASE_URL'e bağlı ApiClient (gerçek API testleri için).

    (Örnek API testi lokal stub kullandığından kendi istemcisini kurar; bu fixture
    gerçek bir API'yi test ederken kullanılır.)
    """
    from framework.api.client import ApiClient

    client = ApiClient.from_settings(settings)
    yield client
    client.close()


# ===========================================================================
# Mobil (Appium / Visiumfarm)
# ===========================================================================
@pytest.fixture
def mobile_driver(settings: Settings, request: pytest.FixtureRequest) -> Iterator[object]:
    """Appium driver. MOBILE_ENABLED=false ise testi otomatik skip eder.

    Test kodu capability/key detaylarını bilmez; cihaz seçimi .env üzerinden
    (MOBILE_TARGET / PLATFORM / DEVICE_PROFILE) yapılır.
    """
    if not settings.mobile_enabled:
        pytest.skip("MOBILE_ENABLED=false — mobil test atlandı. (.env'de true yapın)")

    from framework.mobile.driver import create_driver

    driver = create_driver(settings)
    try:
        yield driver
    finally:
        # Hata anında ekran görüntüsünü Allure'a ekle
        if _test_failed(request):
            try:
                import allure

                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="mobile-screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as exc:  # noqa: BLE001
                log.warning("Mobil screenshot alınamadı: %s", exc)
        driver.quit()
