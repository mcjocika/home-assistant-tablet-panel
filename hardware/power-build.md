# Power supply – illustrated guide

[🇭🇺 Magyar](power-build.hu.md) · [Home](../README.en.md)

Normal installation requires only an intact battery and supported USB charger. The following photographs document the separate batteryless reference prototype. Long-term electrical safety and complete wiring verification remain unconfirmed.

## 1. Power topology

![Functional power topology](../docs/images/build/power-topology.svg)

## 2. DC–DC module

SCT2650, HW-636B V0.0.5. The reference output setting is 4.05 V, not a universal safety limit. Board markings do not establish continuous load ratings.

![DC–DC module front](../docs/images/build/buck-front.webp)

![DC–DC module reverse and markings](../docs/images/build/buck-back.webp)

## 3. Battery pack and connectors

Original six-wire battery connector:

![Battery pack](../docs/images/build/battery-pack-connector.webp)

Motherboard connector:

![Motherboard connector](../docs/images/build/motherboard-connector.webp)

Protection board retained in the reference:

![Protection board](../docs/images/build/retained-bms.webp)

Wire colors alone do not establish function or polarity. Retaining the protection board does not establish effective protection. Bypassing the BMS is not recommended; the batteryless design is not a general wiring guide.

## 4. Reproducible normal installation sequence (USB-powered)

1. On a workbench with an intact battery, verify software and function: [firmware](../docs/firmware.md) and [setup](../docs/setup.md).
2. Do not charge or dismantle a damaged or swollen pack. Removing the complete battery pack from the tablet is repair work: power off, unplug, and follow the [Tab 3 10.1 battery replacement guide](https://www.ifixit.com/Guide/Samsung%2BGalaxy%2BTab%2B3%2B10.1%2BBattery%2BReplacement/76459) after checking applicability to your exact model. Do not cut, puncture, heat or short cells; use an authorized recycling facility.
3. For the normal solution use a suitable intact original battery and supported 5 V USB charger. Never apply USB 5 V directly to the battery cell connection. Check battery/charger condition and ventilation.
4. Fit-check the [3D enclosure](README.md), cable clearance, mounting and strain relief. Bench-test startup and normal operation before wall mounting.

## 5. ADB – reading live data

With USB data cable and debugging enabled:

```cmd
adb devices
adb shell dumpsys battery
adb shell cat /sys/class/power_supply/battery/uevent
```

Level is percent, voltage is mV and temperature is tenths of a degree Celsius. Kernel VOLTAGE_NOW is in µV. A 100% reading alone does not demonstrate adequate power.

## 6. Automatic battery monitoring

[Installation, status and log checks](../tools/experimental/service.md) · [Measurement results](../docs/power-research.md).

The reference reboot succeeded and the automatic service started. Long-term testing is underway.

## 7. Installed system

Startup may require fully disconnecting and restoring external power, then manually powering on. An accessible power switch is recommended; outage recovery remains unverified.

![Installed panel](../docs/images/build/mounted-panel-redacted.webp)
