# Home Assistant Tablet Panel

[🇭🇺 Magyar](README.hu.md) · [Bilingual home](README.md)

## 1. The idea

Why not give an old Android tablet a second life? The goal is a wall-mounted, full-screen, touch-first controller that brings Home Assistant functions together in one place.

## 2. The concept

Large controls, clock, weather, climate, lighting, energy, music, radio and quick access to seven cameras. To reduce the load on older hardware, at most two camera images refresh periodically at once.

![System architecture](docs/images/architecture.en.svg)

## 3. Preparing the tablet

The reference device is a Samsung Galaxy Tab 3 10.1 LTE (GT-P5220) with a 32-bit x86 processor. LineageOS 14.1 (Android 7.1.1) gave it a new purpose. A native panel client replaced the resource-heavy browser approach.

[Firmware and installation](docs/firmware.md)

## 4. Developing the interface

The Tile Screen 0.30.1-based client and Tessera Manager 0.4.133 connect the tablet to Home Assistant OS. Dedicated pages provide access to cameras, lighting, energy and media.

- [Installation and pairing](docs/setup.md)
- [English example layout](layouts/panel-example.en.layout.json)
- [Application details](docs/app-build.en.md)
- [Media](home-assistant/README.en.md)

## 5. Designing the wall enclosure

The custom two-part, 3D-printable enclosure provides wall mounting and cable routing. The earlier V2 prototype was followed by the editable V2.5 Fusion source.

![Earlier V2 enclosure concept](docs/images/frame-v2-preview.png)

- [Enclosure documentation](hardware/README.md)
- [V2.5 Fusion 360 ZIP](hardware/Galaxy_Tab3_GT_P5220_V25_Fusion360.zip)
- [Earlier V2 STL/STEP](hardware/legacy-v2/Galaxy_Tab3_V2_CN1509.zip)

## 6. Power and battery monitoring

The standard installation uses an intact battery and supported USB charger. The reference project also explored a batteryless prototype and continuous battery monitoring. The automatic service worked after reboot; long-term testing is underway. Long-term safety of batteryless operation remains unverified.

![Reference DC–DC module](docs/images/build/buck-front.webp)

- [Illustrated power documentation](hardware/power-build.md)
- [Measurement results](docs/power-research.md)
- [Continuous service](tools/experimental/service.md)
- [ADB diagnostics](tools/README.en.md)

## 7. Operating experience

Starting the tablet may require fully disconnecting and restoring external power, followed by manual power-on. An accessible power switch is recommended. Manual startup after a power outage is expected to suffice but has not yet been verified.

[Project status](docs/status.en.md) · [Contributing](CONTRIBUTING.en.md) · [Security](SECURITY.en.md) · [License](LICENSE.en.md)

## License and credits

Original scripts, example configurations and CAD in this repository are released under AGPL-3.0; see the [official license](LICENSE). Upstream Tile Screen and Tessera are separately licensed under AGPL-3.0 and belong to their authors. No upstream APK or modified binary is redistributed here. Publication of the modified APK is deferred until its corresponding source has been checked. The project is unaffiliated with Samsung, Home Assistant, ESPHome or Autodesk.

Contributions, fit reports and reproducible problems are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.en.md) and [SECURITY.md](SECURITY.en.md) before posting logs.

## 8. The result

An old tablet has become a working wall-mounted Home Assistant control panel. The native interface, cameras and smart-home controls are available on a single device. Long-term testing is underway.

![Actual installed panel](docs/images/build/mounted-panel-redacted.webp)

