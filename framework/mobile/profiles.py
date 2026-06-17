"""Cihaz profili yükleyici.

Cihaz capability'leri koda gömülmez; `config/mobile_devices.json` (veya .yaml) dosyasında
tutulur. Bu dosya Visiumfarm'ın verdiği capability yapısını AYNEN barındırabilir
(`vf:accessKey`, `appium:udid`, `appium:bundleId`, `appium:appPackage` vb.).

Dosya yapısı:
    {
      "ios":     { "<profil_adı>": { ...capabilities... } },
      "android": { "<profil_adı>": { ...capabilities... } }
    }

Gerçek dosya (.gitignore'da) yoksa anlamlı bir hata + örnek dosyaya yönlendirme verir.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

from framework.logging.logger import get_logger

log = get_logger(__name__)


class MobileDeviceProfileLoader:
    def __init__(self, config_path: str | Path) -> None:
        self._path = Path(config_path)

    def load_raw(self) -> dict[str, Any]:
        """Tüm profil dosyasını dict olarak okur (JSON veya YAML)."""
        if not self._path.exists():
            raise FileNotFoundError(
                f"Cihaz profili dosyası bulunamadı: {self._path}\n"
                f"→ 'config/mobile_devices.example.json' dosyasını "
                f"'config/mobile_devices.json' olarak kopyalayıp doldurun."
            )
        text = self._path.read_text(encoding="utf-8")
        if self._path.suffix.lower() in {".yaml", ".yml"}:
            return yaml.safe_load(text) or {}
        return json.loads(text)

    def get_profile(self, platform: str, profile_name: str) -> dict[str, Any]:
        """Belirli platform + profil adı için capability sözlüğünü döndürür (kopya)."""
        data = self.load_raw()

        platform_profiles = data.get(platform)
        if not platform_profiles:
            raise KeyError(
                f"'{self._path}' içinde '{platform}' platformu tanımlı değil. "
                f"Mevcut platformlar: {sorted(data.keys())}"
            )

        profile = platform_profiles.get(profile_name)
        if profile is None:
            raise KeyError(
                f"'{platform}' altında '{profile_name}' profili yok. "
                f"Mevcut profiller: {sorted(platform_profiles.keys())}"
            )

        log.info("Cihaz profili yüklendi: platform=%s profile=%s", platform, profile_name)
        return dict(profile)  # çağırana güvenli (mutasyona kapalı) kopya
