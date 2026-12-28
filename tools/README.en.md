# ADB diagnostic tools

[🇭🇺 Magyar](README.hu.md) · [Home](../README.en.md)

The commands require [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools). Loggers and status queries are read-only; set `ANDROID_SERIAL` if multiple devices are connected. Run file commands from the repository root with platform-tools on PATH.

## 1. Connection check

List connected devices:

```cmd
adb devices
```

Android build and kernel version:

```cmd
adb shell getprop ro.build.display.id
adb shell uname -a
```

## 2. Battery and power

Battery state reported by Android:

```cmd
adb shell dumpsys battery
```

Direct healthd data:

```cmd
adb shell dumpsys batteryproperties
```

Kernel battery telemetry:

```cmd
adb shell cat /sys/class/power_supply/battery/uevent
```

Capacity value affected by selective override:

```cmd
adb shell cat /sys/class/power_supply/battery/capacity
```

Independent fuel-gauge charge level and raw SOC on the reference GT-P5220:

```cmd
adb shell cat /sys/class/power_supply/sec-fuelgauge/capacity
adb shell cat /sys/class/power_supply/battery/batt_read_raw_soc
```

All battery readings above in one command, Windows CMD ([panel-status.cmd](panel-status.cmd)):

```cmd
tools\panel-status.cmd
```

Linux/macOS ([panel-status.sh](panel-status.sh)):

```sh
sh tools/panel-status.sh
```

## 3. Periodic logging

20 samples, one per minute, Windows PowerShell ([collect-battery.ps1](collect-battery.ps1)):

```powershell
.\tools\collect-battery.ps1 -Samples 20 -IntervalSeconds 60 -OutputFile battery-log.txt
```

Linux/macOS ([collect-battery.sh](collect-battery.sh)):

```sh
sh tools/collect-battery.sh 20 60 battery-log.txt
```

Independent fuel-gauge readings are included if available. The kernel uevent and separate overridden capacity reading may differ.

## 4. Selective Battery Guard V2

The [supervised V2 trial](experimental/README.en.md) changes only the reported capacity read. The linked guide contains push, start, status and stop commands.

## 5. Automatic startup

The [continuous service guide](experimental/service.md) contains installation, reboot and status commands. The [ten-hour boot trial](experimental/boot.md) remains available separately.
