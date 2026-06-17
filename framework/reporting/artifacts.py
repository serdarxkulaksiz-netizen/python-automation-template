"""Hata anında artifact toplama ve Allure'a ekleme.

Toplanan artifact seti (test FAIL olduğunda):
    - screenshot   (PNG)
    - DOM snapshot (HTML — page.content)
    - console log  (TEXT)
    - network log  (TEXT)
    - Playwright trace (ZIP — DOM/network/console anlık görüntülerini de içerir)
    - video        (WEBM)

NOT: screenshot/DOM/console/network "page hâlâ açıkken" toplanmalıdır; trace ve video ise
context kapandıktan SONRA hazır olur. Bu yüzden conftest fixture'ı iki aşamada çağırır.

Bu artifact'ler aynı zamanda FAZ 2'de planlanan AI destekli "failure analysis / self-healing"
mekanizmasının veri kaynağıdır (bkz. docs/ai_roadmap.md).
"""

from __future__ import annotations

from pathlib import Path

import allure
from playwright.sync_api import Page

from framework.config.settings import Settings
from framework.logging.logger import get_logger

log = get_logger(__name__)


def attach_live_web_artifacts(
    page: Page,
    console_logs: list[str],
    network_logs: list[str],
    artifacts_dir: Path,
    test_name: str,
) -> None:
    """Page açıkken toplanan artifact'leri Allure'a ekler (screenshot, DOM, console, network)."""
    artifacts_dir = Path(artifacts_dir)
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    # Screenshot
    png_path = artifacts_dir / f"{test_name}.png"
    try:
        page.screenshot(path=str(png_path), full_page=True)
        allure.attach.file(
            str(png_path), name="screenshot", attachment_type=allure.attachment_type.PNG
        )
    except Exception as exc:  # noqa: BLE001 — artifact toplama testi düşürmemeli
        log.warning("Screenshot alınamadı: %s", exc)

    # DOM snapshot
    try:
        allure.attach(
            page.content(), name="dom-snapshot", attachment_type=allure.attachment_type.HTML
        )
    except Exception as exc:  # noqa: BLE001
        log.warning("DOM snapshot alınamadı: %s", exc)

    # Console & network log
    allure.attach(
        "\n".join(console_logs) or "(console kaydı yok)",
        name="console-log",
        attachment_type=allure.attachment_type.TEXT,
    )
    allure.attach(
        "\n".join(network_logs) or "(network kaydı yok)",
        name="network-log",
        attachment_type=allure.attachment_type.TEXT,
    )


def attach_trace(trace_path: str | Path) -> None:
    """Playwright trace.zip dosyasını Allure'a ekler (varsa)."""
    path = Path(trace_path)
    if path.exists():
        allure.attach.file(str(path), name="playwright-trace", extension="zip")


def attach_video(video_path: str | Path | None) -> None:
    """Context videosunu Allure'a ekler (varsa)."""
    if not video_path:
        return
    path = Path(video_path)
    if path.exists():
        allure.attach.file(str(path), name="video", attachment_type=allure.attachment_type.WEBM)


def write_allure_environment(
    settings: Settings, results_dir: str | Path = "allure-results"
) -> None:
    """Allure raporunun 'Environment' bölümü için environment.properties üretir."""
    results = Path(results_dir)
    results.mkdir(parents=True, exist_ok=True)
    lines = [
        f"App.Env={settings.app_env}",
        f"Web.BaseUrl={settings.web_base_url or '(lokal login.html)'}",
        f"Api.BaseUrl={settings.api_base_url or '(lokal stub)'}",
        f"Browser={settings.browser}",
        f"Headless={settings.headless}",
        f"Mobile.Enabled={settings.mobile_enabled}",
        f"Mobile.Target={settings.mobile_target}",
        f"Mobile.Platform={settings.platform}",
        f"Mobile.DeviceProfile={settings.device_profile}",
    ]
    (results / "environment.properties").write_text("\n".join(lines), encoding="utf-8")
