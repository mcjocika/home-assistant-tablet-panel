# Home Assistant Tablet Panel — Home Assistant fali kijelző / wall panel

**[🇭🇺 Magyar útmutató](README.hu.md) | [🇬🇧 English guide](README.en.md)**

Régi Android tablet újrahasznosítása natív, érintéses Home Assistant fali vezérlőként.

Repurpose an old Android tablet as a native, touch-operated Home Assistant wall controller.

![Felszerelt Home Assistant Tablet Panel / Installed Home Assistant Tablet Panel](docs/images/build/mounted-panel-redacted.webp)

## Telepítés lépésről lépésre / Installation step by step

1. **Referenciarendszer / Reference system:** [Magyar](README.hu.md) · [English](README.en.md)
2. **Android / LineageOS:** [Magyar](docs/firmware.hu.md) · [English](docs/firmware.md)
3. **Home Assistant és Tessera / Home Assistant and Tessera:** [Magyar](docs/setup.hu.md) · [English](docs/setup.md)
4. **Panelalkalmazás / Panel application:** [Magyar](docs/app-build.md#magyar) · [English](docs/app-build.md#english)
5. **Kijelzőprofil / Display layout:** [Magyar](layouts/panel-example.hu.layout.json) · [English](layouts/panel-example.en.layout.json)
6. **Fali keret / Wall enclosure:** [Magyar](hardware/README.hu.md) · [English](hardware/README.md)
7. **Tápellátás / Power supply:** [Magyar](hardware/power-build.hu.md) · [English](hardware/power-build.md)
8. **Akkumulátorfelügyelet / Battery monitoring:** [Magyar](tools/experimental/service.hu.md) · [English](tools/experimental/service.md)
9. **Diagnosztika / Diagnostics:** [Magyar](tools/README.md#magyar) · [English](tools/README.md#english)
10. **Média / Media:** [Magyar](home-assistant/README.md#magyar) · [English](home-assistant/README.md#english)

## Üzemeltetés / Operation

A referenciapanel működik, az automatikus akkumulátorfelügyelet újraindítás után is elindult. A hosszú távú üzemi teszt folyamatban van. A tablet indításához szükség lehet a külső tápellátás teljes megszakítására, majd visszakapcsolására és kézi bekapcsolásra. Hozzáférhető tápkapcsoló beépítése ajánlott. Áramszünet után a kézi indítás várhatóan elegendő, de ezt még nem igazoltuk.

The reference panel is operational, and automatic battery monitoring started after reboot. Long-term testing is underway. Starting the tablet may require fully disconnecting and restoring external power, followed by manual power-on. An accessible power switch is recommended. Manual startup after a power outage is expected to suffice but has not yet been verified.

## Letöltések / Downloads

| Fájl / File | Tartalom / Contents |
|---|---|
| [V2.5 Fusion 360 ZIP](hardware/Galaxy_Tab3_GT_P5220_V25_Fusion360.zip) | Szerkeszthető keretforrás / Editable enclosure source |
| [V2 STL/STEP ZIP](hardware/legacy-v2/Galaxy_Tab3_V2_CN1509.zip) | Korábbi nyomtatható keret / Earlier printable enclosure |
| [Magyar / Hungarian layout](layouts/panel-example.hu.layout.json) | Tessera példaelrendezés / Example layout |
| [Angol / English layout](layouts/panel-example.en.layout.json) | Tessera példaelrendezés / Example layout |
| [Állapot — Windows CMD](tools/panel-status.cmd) | Akkumulátorállapot / Battery status — Windows CMD |
| [Állapot — Linux/macOS](tools/panel-status.sh) | Akkumulátorállapot / Battery status — shell |
| [Akkumulátor-napló — Windows](tools/collect-battery.ps1) | Akkumulátornapló / Battery logger — PowerShell |
| [Célzott V2 próba / Selective V2 trial](tools/experimental/README.md) | Felügyelt kísérleti eszköz / Supervised experimental tool |
| [Automatikus indítás](tools/experimental/service.hu.md) / [Automatic startup](tools/experimental/service.md) | Battery Guard boot telepítő / boot installer |
| [Akkumulátor-napló — Linux/macOS](tools/collect-battery.sh) | Akkumulátornapló / Battery logger — shell |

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
