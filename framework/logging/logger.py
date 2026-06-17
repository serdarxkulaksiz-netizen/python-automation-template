"""Ortak, yapılandırılmış logging kurulumu.

Tüm modüller `get_logger(__name__)` ile logger alır. İlk çağrıda kök logger bir kez
yapılandırılır (LOG_LEVEL ayarına göre). pytest log yakalamasıyla uyumludur.
"""

from __future__ import annotations

import logging
import sys

from framework.config.settings import get_settings

_LOG_FORMAT = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
_DATE_FORMAT = "%H:%M:%S"
_HANDLER_FLAG = "_framework_handler"  # aynı handler'ı iki kez eklememek için işaret


def _configure_root() -> None:
    settings = get_settings()
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    root = logging.getLogger()
    root.setLevel(level)

    # Bizim eklediğimiz handler zaten varsa tekrar ekleme (çift log'u önler).
    already = any(getattr(h, _HANDLER_FLAG, False) for h in root.handlers)
    if not already:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter(_LOG_FORMAT, _DATE_FORMAT))
        setattr(handler, _HANDLER_FLAG, True)
        root.addHandler(handler)


def get_logger(name: str) -> logging.Logger:
    """İsimlendirilmiş logger döndürür (kök yapılandırmayı garanti ederek)."""
    _configure_root()
    return logging.getLogger(name)
