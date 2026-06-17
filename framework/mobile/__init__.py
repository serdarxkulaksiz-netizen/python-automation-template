"""Mobil paketi — Appium / Visiumfarm için cihaz profili → capability → driver zinciri.

Akış:
    MobileDeviceProfileLoader  →  JSON/YAML cihaz profillerini okur
    CapabilityBuilder          →  profilden Appium capability sözlüğü üretir (TEK merkez)
    AccessKeyResolver          →  vf:accessKey'in nereden alınacağını belirler (Faz 1: profilden)
    create_driver              →  hedefe (local|visiumfarm) göre Appium driver başlatır

Test kodu bu detayları bilmez; sadece `mobile_driver` fixture'ını kullanır.
"""

from framework.mobile.capabilities import AccessKeyResolver, CapabilityBuilder
from framework.mobile.driver import build_capabilities, create_driver
from framework.mobile.profiles import MobileDeviceProfileLoader

__all__ = [
    "AccessKeyResolver",
    "CapabilityBuilder",
    "MobileDeviceProfileLoader",
    "build_capabilities",
    "create_driver",
]
