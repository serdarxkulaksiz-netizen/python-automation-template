"""Capability üretimi ve access key çözümleme — TEK merkez.

İki sınıf:

- ``AccessKeyResolver``: Visiumfarm access key'inin (``vf:accessKey``) NEREDEN geleceğini
  belirler. FAZ 1'de basit/no-op: profilde ne yazıyorsa onu kullanır. İleride key'i
  ``.env`` / Jenkins credential / GitLab variable / Vault'tan almak gerekirse SADECE bu
  sınıf değiştirilir; test ve driver katmanı hiç etkilenmez.

- ``CapabilityBuilder``: cihaz profilinden nihai Appium capability sözlüğünü üretir.
  Test kodu capability detaylarını bilmez; yalnızca builder çıktısını kullanır.
"""

from __future__ import annotations

from typing import Any

from framework.logging.logger import get_logger
from framework.mobile.profiles import MobileDeviceProfileLoader

log = get_logger(__name__)


class AccessKeyResolver:
    """Visiumfarm access key çözümleyici.

    FAZ 1: profildeki ``vf:accessKey`` değerini olduğu gibi döndürür (no-op).
    Yarın farklı bir kaynak gerekirse yalnızca ``resolve`` metodu değişir.
    """

    KEY_FIELD = "vf:accessKey"

    def resolve(self, raw_capabilities: dict[str, Any]) -> str | None:
        # Faz 1: değeri profilden al, hiçbir şey yapma.
        return raw_capabilities.get(self.KEY_FIELD)


class CapabilityBuilder:
    """Cihaz profilinden Appium capability sözlüğü üreten tek nokta."""

    def __init__(
        self,
        loader: MobileDeviceProfileLoader,
        key_resolver: AccessKeyResolver | None = None,
    ) -> None:
        self._loader = loader
        self._key_resolver = key_resolver or AccessKeyResolver()

    def build(self, platform: str, profile_name: str) -> dict[str, Any]:
        """Profili okur, access key'i çözümler ve nihai capability dict'ini döndürür."""
        capabilities = self._loader.get_profile(platform, profile_name)

        resolved_key = self._key_resolver.resolve(capabilities)
        if resolved_key is not None:
            capabilities[AccessKeyResolver.KEY_FIELD] = resolved_key

        log.debug("Capability üretildi (platform=%s, profile=%s)", platform, profile_name)
        return capabilities
