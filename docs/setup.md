# Setup (English)

[🇭🇺 Magyar](setup.hu.md) · [Home](../README.en.md)

## 1. Prepare an old tablet

Start with an operational device and a safe, supported power arrangement. Back up your personal data and verify the exact model and CPU architecture. The reference GT-P5220 is x86, not ARM. Android 7.1 is obsolete: keep the tablet on a trusted network, avoid exposing it directly to the internet, and do not use it to store sensitive accounts.

Reference: GT-P5220 with LineageOS 14.1. The reference device is operational; a full clean reinstall and newer versions have not been independently retested.

See the [model-specific LineageOS installation guide](firmware.md) for ROM and recovery sources and the operation sequence.

## 2. Home Assistant and Tessera

1. Install Home Assistant OS using the [official installation guide](https://www.home-assistant.io/installation/). Reference system: HA OS. Minimum Core/OS version: undetermined. Container/Core alone does not include the Apps store.
2. In HA, Settings → Apps (older releases: Add-ons) → Install app/Add-on Store → three-dot menu → Repositories: add `https://github.com/MaxGramser/homeassistant_espscreen`. Install and start Tessera Screen Manager; enable start on boot and sidebar visibility. Reference Tessera 0.4.133; newer versions may differ.
3. See the [Tessera documentation](https://github.com/agillis/tessera) for version details.
4. Select a compatible APK from the [Tile Screen releases](https://github.com/tek79/tilescreen/releases). If no suitable binary is available, consult the original project's build instructions. Publication of this project's modified APK is deferred until its source has been checked.
5. Install a trusted compatible Tile Screen APK using `adb install -r TileScreen.apk` over USB or the Android package installer. The modified Tile Screen APK details and publication status are [here](app-build.en.md). Open the app and join the same trusted local network as HA. Press Home and select Tile Screen as launcher only after checking how to return to the original launcher.
6. Settings → Devices and services → ESPHome: add the discovered tablet and enable its option to perform Home Assistant actions. The separate ESPHome Device Builder app is optional. If discovery fails, verify LAN reachability and consult the [Tile Screen documentation](https://github.com/tek79/tilescreen).
7. Open Tessera from the sidebar, select the screen, configure pages, save and test entity actions. Make a backup before importing example layouts.

See the [Tessera documentation](https://github.com/agillis/tessera) and [Tile Screen releases](https://github.com/tek79/tilescreen/releases) for compatible versions. Open the paired screen in landscape orientation and start with a 4-column × 3-row grid.

## 3. Layout template

The public layout is derived from the project's v04 example and is not an export of the exact current tablet. In the manager, back up your existing layout before importing [English](../layouts/panel-example.en.layout.json) or [Hungarian](../layouts/panel-example.hu.layout.json). Import support depends on Manager version; if it rejects a template, recreate the page structure in the editor instead.

Replace every `example_` entity with one from your own Home Assistant instance. The built-in clock and energy tile support depend on your version. The optional selector is a separate media integration and is not a universal provided media browser. Replace it with a normal media player tile if you don't use it.

- **Home:** Clock, weather, climate, lighting navigation, two refreshed camera tiles
- **Cameras:** Seven camera slots; only two use live picture refresh; other tiles open on tap
- **Lights:** Generic indoor/outdoor controls
- **Energy:** Example power and metering entities
- **Music & radio:** Media player and optional selection helper

Select **Live picture** only for the two cameras you want to refresh on a page. Other camera tiles should open on demand. On old hardware, start with a slower refresh interval and check memory, responsiveness and camera privacy. The actual live-picture capability varies by firmware and Manager version; the label is not a guarantee of full-rate streaming.

Save and send the layout, then confirm each entity on the tablet. Add media and weather only after the simple clock/light test passes.

[Display layouts](../layouts/README.en.md) · [Media playback](../home-assistant/README.en.md)

## 4. ADB diagnostics (optional)

Android platform tools: [official download](https://developer.android.com/tools/releases/platform-tools). Only enable ADB temporarily on a trusted network; legacy ADB-over-TCP does not provide modern transport protection. Disable remote debugging when it is not needed. Diagnostic scripts in [tools](../tools/README.en.md) use a user-selected device, not a hardcoded IP or credentials. They do not change battery properties or need root.

## 5. Mount and validate

See [hardware enclosure](../hardware/README.md). Check clearances and cable access before wall mounting; make sure the enclosure cannot drop or trap excessive heat. Test the normal power setup and the panel independently before any custom electronics experiment. Batteryless power is not an installation prerequisite. The reference is operational and long-term testing is underway.

See [actual build photographs and reference power topology](../hardware/power-build.md).
