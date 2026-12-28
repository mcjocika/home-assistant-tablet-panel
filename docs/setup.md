# Setup (English)

[Magyar](setup.hu.md)

## 1. Prepare an old tablet

Start with an operational device and a safe, supported power arrangement. Back up your personal data and verify the exact model and CPU architecture. The reference GT-P5220 is x86, not ARM. Android 7.1 is obsolete: keep the tablet on a trusted network, avoid exposing it directly to the internet, and do not use it to store sensitive accounts.

On the reference device, LineageOS 14.1 runs on the GT-P5220. We do not provide a ROM or flashing instructions: installation and recovery are device-specific. A different tablet or LineageOS build may require a different APK, and newer upstream versions have not been tested with this exact device.

## 2. Home Assistant and Tessera

- Use Home Assistant OS (or a supported setup capable of running Tessera Manager).
- Follow the upstream [Tessera installation](https://github.com/agillis/tessera) instructions to install and start Tessera Screen Manager.
- Obtain the appropriate [Tile Screen release](https://github.com/tek79/tilescreen/releases) from its upstream source. Check the release's CPU/Android compatibility; use the upstream build documentation if an appropriate binary is unavailable. The reference JEDI variant is a local fork and not included yet.
- Install the trusted APK, start Tile Screen and follow its pairing procedure. Home Assistant discovers compatible devices through the ESPHome integration. Follow the upstream instructions if discovery fails.
- Open Tessera Screen Manager, select the paired screen, set landscape orientation and use a 4-column × 3-row grid as the starting point.

## 3. Layout template

The public layout is derived from the project's v04 example and is not an export of the exact current tablet. In the manager, back up your existing layout before importing [English](../layouts/jedi-example.en.layout.json) or [Hungarian](../layouts/jedi-example.hu.layout.json). Import support depends on Manager version; if it rejects a template, recreate the page structure in the editor instead.

Replace every `example_` entity with one from your own Home Assistant instance. The built-in clock and energy tile support depend on your version. The optional selector is a separate media integration and is not a universal provided media browser. Replace it with a normal media player tile if you don't use it.

| Page | Purpose |
|---|---|
| Home | Clock, weather, climate, lighting navigation, two refreshed camera tiles |
| Cameras | Seven camera slots; only two use live picture refresh; other tiles open on tap |
| Lights | Generic indoor/outdoor controls |
| Energy | Example power and metering entities |
| Music & radio | Media player and optional selection helper |

Select **Live picture** only for the two cameras you want to refresh on a page. Other camera tiles should open on demand. On old hardware, start with a slower refresh interval and check memory, responsiveness and camera privacy. The actual live-picture capability varies by firmware and Manager version; the label is not a guarantee of full-rate streaming.

Save and send the layout, then confirm each entity on the tablet. Add media and weather only after the simple clock/light test passes.

## 4. ADB diagnostics (optional)

Android platform tools: [official download](https://developer.android.com/tools/releases/platform-tools). Only enable ADB temporarily on a trusted network; legacy ADB-over-TCP does not provide modern transport protection. Disable remote debugging when it is not needed. Diagnostic scripts in [tools](../tools/README.md) use a user-selected device, not a hardcoded IP or credentials. They do not change battery properties or need root.

## 5. Mount and validate

See [hardware enclosure](../hardware/README.md). Check clearances and cable access before wall mounting; make sure the enclosure cannot drop or trap excessive heat. Test the normal power setup and the panel independently before any custom electronics experiment. Batteryless power is an open research item, not an installation prerequisite.
