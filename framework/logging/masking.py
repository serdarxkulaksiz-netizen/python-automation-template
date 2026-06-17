"""Hassas veri maskeleme katmanı.

ÖNEMLİ — FAZ 1 DAVRANIŞI: Maskeleme **kapalıdır (no-op)**. `mask_sensitive_data`
veriyi hiç değiştirmeden döndürür. Bunun nedeni: bu fazda Visiumfarm access key ve
benzeri alanların log'larda açık kalması kabul edilmiş durumda.

NEDEN YİNE DE BURADA? Çünkü "yarın ihtiyaç olursa tek noktadan açılabilsin" diye
merkezi yapı bugünden hazır. İleride maskeleme açmak için tek yapılacak:
`DEFAULT_POLICY`'ye hassas anahtarları eklemek (kod başka hiçbir yerde değişmez).

Örnek (Faz 2):
    DEFAULT_POLICY = MaskingPolicy(
        sensitive_keys={"vf:accessKey", "authorization", "password", "token"}
    )
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class MaskingPolicy:
    """Hangi alanların maskeleneceğini ve maske değerini tanımlar.

    sensitive_keys boşsa politika "pasif"tir ve hiçbir şey maskelenmez.
    """

    sensitive_keys: set[str] = field(default_factory=set)
    mask: str = "***"

    def is_active(self) -> bool:
        return bool(self.sensitive_keys)

    def _lowered(self) -> set[str]:
        return {k.lower() for k in self.sensitive_keys}


# Varsayılan politika: FAZ 1'de BOŞ → no-op.
DEFAULT_POLICY = MaskingPolicy()


def mask_sensitive_data(data: Any, policy: MaskingPolicy = DEFAULT_POLICY) -> Any:
    """Hassas alanları maskeler.

    Faz 1: politika boş olduğundan veriyi **aynen** döndürür (no-op).
    Politika aktifse dict/list içinde recursive gezerek eşleşen anahtarları maskeler.
    Orijinal veriyi mutasyona uğratmaz (yeni kopya döner).
    """
    if not policy.is_active():
        return data
    return _mask(data, policy._lowered(), policy.mask)


def _mask(data: Any, lowered_keys: set[str], mask: str) -> Any:
    if isinstance(data, dict):
        return {
            key: (mask if key.lower() in lowered_keys else _mask(value, lowered_keys, mask))
            for key, value in data.items()
        }
    if isinstance(data, list):
        return [_mask(item, lowered_keys, mask) for item in data]
    if isinstance(data, tuple):
        return tuple(_mask(item, lowered_keys, mask) for item in data)
    return data
