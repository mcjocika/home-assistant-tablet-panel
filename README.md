# Home Assistant Tablet Panel — Home Assistant fali kijelző / wall panel

**[🇭🇺 Magyar útmutató](README.hu.md) | [🇬🇧 English guide](README.en.md)**

Régi Android tablet újrahasznosítása natív, érintéses Home Assistant fali vezérlőként.

Repurpose an old Android tablet as a native, touch-operated Home Assistant wall controller.

![Felszerelt Home Assistant Tablet Panel / Installed Home Assistant Tablet Panel](docs/images/build/mounted-panel-redacted.webp)

## Telepítési útmutató / Installation guide

| Lépés / Step | 🇭🇺 Magyar | 🇬🇧 English |
|---|---|---|
| 1. Referenciarendszer / Reference system | [Áttekintés](README.hu.md) | [Overview](README.en.md) |
| 2. Android / LineageOS 14.1 | [Firmware, TWRP, Odin](docs/firmware.hu.md) | [Firmware, TWRP, Odin](docs/firmware.md) |
| 3. Home Assistant OS / Tessera | [Telepítés, párosítás](docs/setup.hu.md) | [Installation, pairing](docs/setup.md) |
| 4. Home Assistant Tablet Panel APK | [Alkalmazás és verzió](docs/app-build.md#magyar) | [Application and version](docs/app-build.md#english) |
| 5. Kijelzőprofil / Display layout | [Magyar JSON](layouts/panel-example.hu.layout.json) | [English JSON](layouts/panel-example.en.layout.json) |
| 6. 3D nyomtatás / 3D printing | [Fali keret](hardware/README.hu.md) | [Wall enclosure](hardware/README.md) |
| 7. Tápellátás / Power | [Fényképek, kapcsolási rajz](hardware/power-build.hu.md) | [Photos, power diagram](hardware/power-build.md) |
| 8. Akkumulátorkutatás / Battery research | [Vizsgálati eredmények](docs/power-research.hu.md) | [Test results](docs/power-research.md) |
| 9. ADB diagnosztika / ADB diagnostics | [Használat](tools/README.md#magyar) | [Usage](tools/README.md#english) |
| 10. Médialejátszás / Media | [Opcionális csomagok](home-assistant/README.md#magyar) | [Optional packages](home-assistant/README.md#english) |

## Letöltések / Downloads

| Fájl / File | Tartalom / Contents |
|---|---|
| [V2.5 Fusion 360 ZIP](hardware/Galaxy_Tab3_GT_P5220_V25_Fusion360.zip) | Szerkeszthető keretforrás / Editable enclosure source |
| [V2 STL/STEP ZIP](hardware/legacy-v2/Galaxy_Tab3_V2_CN1509.zip) | Korábbi nyomtatható keret / Earlier printable enclosure |
| [Magyar / Hungarian layout](layouts/panel-example.hu.layout.json) | Tessera példaelrendezés / Example layout |
| [Angol / English layout](layouts/panel-example.en.layout.json) | Tessera példaelrendezés / Example layout |
| [Állapot — Windows CMD](tools/panel-status.cmd) | Battery status — Windows CMD |
| [Állapot — Linux/macOS](tools/panel-status.sh) | Battery status — shell |
| [Akkumulátor-napló — Windows](tools/collect-battery.ps1) | Battery logger — PowerShell |
| [Célzott V2 próba / Selective V2 trial](tools/experimental/README.md) | Felügyelt kísérleti eszköz / Supervised experimental tool |
| [Automatikus indítás](tools/experimental/service.hu.md) / [Automatic startup](tools/experimental/service.md) | Battery Guard boot telepítő / boot installer |
| [Akkumulátor-napló — Linux/macOS](tools/collect-battery.sh) | Battery logger — shell |

## Referenciakonfiguráció / Reference configuration

| Elem / Component | Verzió / Version |
|---|---|
| Tablet | Samsung Galaxy Tab 3 10.1 LTE GT-P5220, x86 |
| Android | LineageOS 14.1 / Android 7.1.1 |
| Tile Screen | 0.30.1 alapú / based on 0.30.1 |
| Tessera Screen Manager | 0.4.133 |
| Home Assistant | Home Assistant OS + ESPHome integration |

## Projektinformáció / Project information

[Állapot / Status](docs/status.md) · [Közreműködés / Contributing](CONTRIBUTING.md) · [Biztonság / Security](SECURITY.md) · [Licenc / License](LICENSE)

A cellamentes tápellátás kísérleti; a normál telepítéshez ép gyári akkumulátor és támogatott USB-töltő szükséges. / Batteryless power is experimental; normal installation uses an intact battery and supported USB charger.
