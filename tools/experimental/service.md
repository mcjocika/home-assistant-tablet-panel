# Battery Guard – continuous automatic operation

[🇭🇺 Magyar](service.hu.md) · [Home](../../README.en.md) · [ADB tools](../README.en.md)

The service uses the V2 selective capacity override without a time limit. It exposes 100% capacity only while supply telemetry is within the configured window. Independent fuel-gauge, voltage, temperature and battery-health readings remain live. A watchdog restores the original capacity on faults; there is no automatic retry within the same boot cycle. Logs rotate automatically.

Operating conditions: 3.95–4.12 V, 15–40 °C, Good, present=1 and valid independent fuel-gauge data. These are reference trial conditions. [Power arrangement](../../hardware/power-build.md).

Release state: the V2 selective handover succeeded on the reference device. Simulated installation and fault-handling tests of the continuous startup package passed; physical-device reboot succeeded according to the owner; long-term testing is underway.

## 1. Download

Windows CMD:

```cmd
curl.exe -fL -o panel-install-service.sh https://raw.githubusercontent.com/mcjocika/home-assistant-tablet-panel/main/tools/experimental/panel-install-service.sh
```

## 2. Installation

Push over ADB:

```cmd
adb push panel-install-service.sh /data/local/tmp/
```

Install:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-install-service.sh'"
```

`SERVICE_INSTALLED_NEXT_RESTART` indicates success. A recognized previous panel startup hook is backed up; unrelated userinit files are not overwritten. The installer does not change the running guard or reboot the device.

Verify installation:

```cmd
adb shell "su -c 'ls -l /data/local/userinit.sh /data/local/tablet-panel-service/panel-capacity-service.sh'"
```

## 3. ADB restart

After successful installation, while present at the device:

```cmd
adb reboot
```

Wait for the system and network to come up. For ADB over Wi-Fi, reconnect with your own device IP if needed. If original capacity reaches 0%, the device may shut down before the boot hook runs.

## 4. Status

```cmd
adb shell "su -c 'sh /data/local/tablet-panel-service/panel-capacity-service.sh status'"
```

Expected state: `GUARD_ACTIVE`, healthd level 100, live voltage and temperature, separate SOC, and no BatteryService test mode.

Boot log:

```cmd
adb shell "su -c 'cat /data/local/tablet-panel-service/boot-launch.log'"
```

Last 30 service log lines:

```cmd
adb shell "su -c 'tail -n 30 /data/local/tablet-panel-service/service.log'"
```

## 5. Disable and re-enable

Disabling restores the original capacity; a low value may shut down the device:

```cmd
adb shell "su -c 'touch /data/local/tablet-panel-service/disabled'"
```

Re-enable for the next boot:

```cmd
adb shell "su -c 'rm -f /data/local/tablet-panel-service/disabled'"
```
