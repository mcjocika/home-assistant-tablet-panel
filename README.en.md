# Home Assistant Tablet Panel — Home Assistant display for old Android tablets

[🇭🇺 Magyar leírás](README.hu.md) · [Tartalomjegyzék / Index](README.md) · [Setup](docs/setup.md) · [3D-printed enclosure](hardware/README.md) · [Power research](docs/power-research.md)

Give an old tablet a second life as a wall-mounted, touch-first Home Assistant control panel, without relying on a heavy browser dashboard. This is an independent DIY project, not an official Home Assistant, Tessera or Samsung product.

![Actual wall-mounted tablet panel, private camera views redacted](docs/images/build/mounted-panel-redacted.webp)

*Installed reference panel.*

**Documentation:** [LineageOS installation](docs/firmware.md) · [Tile Screen APK details](docs/app-build.md) · [Photo build and power topology](hardware/power-build.md)

## Reference installation

| Component | Reference configuration |
|---|---|
| Tablet | Samsung Galaxy Tab 3 10.1 LTE, GT-P5220, 1280 × 800 |
| Android | LineageOS 14.1 (Android 7.1.1), x86 32-bit |
| Panel client | Based on Tile Screen 0.30.1 (local customization) |
| Screen manager | Tessera Manager 0.4.133 |
| Home Assistant | Home Assistant OS with ESPHome integration |
| Enclosure | Custom two-part wall mount; Fusion 360 source V2.5 and earlier printable V2 files |

The reference panel runs a native client. The design prioritizes large controls, quick camera access (at most two periodically refreshed camera tiles per page in the public example), lights, climate, weather, clock, energy and media. The reference household uses seven cameras; the public template has seven generic camera slots.

## Start here

1. Read the [setup guide](docs/setup.md). Use a supported battery and the ordinary charger for the initial setup.
2. Install [Tile Screen](https://github.com/tek79/tilescreen) and [Tessera](https://github.com/agillis/tessera) from their upstream repositories. Choose releases compatible with your device, including x86 if applicable.
3. Customize the [English](layouts/panel-example.en.layout.json) or [Hungarian](layouts/panel-example.hu.layout.json) Tessera example and replace all placeholder entity IDs.
4. Print the [enclosure](hardware/README.md) after checking fit and your slicer's build area. The editable V2.5 source and older V2 STL/STEP archive are distinct revisions.
5. For troubleshooting, use the [read-only ADB diagnostics](tools/README.md).

![Architecture of Home Assistant and the tablet](docs/images/architecture.en.svg)

## Project status

- **Working on the reference installation:** native panel and wall mounting, Tile Screen/Tessera pairing.
- **Provided now:** bilingual documentation, example layouts, CAD scripts, historical printable STL/STEP archive, original design illustrations and read-only diagnostics.
- **Not yet included:** public distribution of the supplied custom APK pending its exact corresponding modified source; corresponding modified source pending.
- **Operational reference:** continuous battery monitoring started automatically after reboot. Long-term testing is underway.

Starting the tablet may require fully disconnecting and restoring external power, followed by manual power-on. An accessible power switch is recommended. Manual startup after a power outage is expected to suffice but remains unverified. Long-term safety of batteryless operation has not been established; normal installation should use an intact battery and supported charger.

See [status and roadmap](docs/status.md) and [power research](docs/power-research.md).

## License and credits

Original scripts, example configurations and CAD in this repository are intended to be released under AGPL-3.0; see [LICENSE](LICENSE). Upstream Tile Screen and Tessera are separately licensed under AGPL-3.0 and belong to their authors. No upstream APK or modified binary is redistributed here. The project is unaffiliated with Samsung, Home Assistant, ESPHome or Autodesk.

Contributions, fit reports and reproducible problems are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before posting logs.
