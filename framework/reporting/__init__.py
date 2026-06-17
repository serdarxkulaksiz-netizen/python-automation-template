"""Raporlama paketi — hata anı artifact toplama + Allure ekleme."""

from framework.reporting.artifacts import (
    attach_live_web_artifacts,
    attach_trace,
    attach_video,
    write_allure_environment,
)

__all__ = [
    "attach_live_web_artifacts",
    "attach_trace",
    "attach_video",
    "write_allure_environment",
]
