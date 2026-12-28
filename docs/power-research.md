# Battery monitoring – development and measurement results

[🇭🇺 Magyar](power-research.hu.md) · [Home](../README.en.md) · [Illustrated guide](../hardware/power-build.md)

## 1. Initial problem

GT-P5220, kernel: `3.4.34-lineage-gc918a88`, MAX17050 fuel gauge. In the batteryless reference prototype, estimated capacity dropped from 82% to 79% while sampled voltage was 4.024–4.055 V and temperature 28.1–29.8 °C. Simulating AC charging did not stop the decline.

## 2. First software trial

With Android reporting a simulated 100%, kernel telemetry continued updating but BatteryService voltage and temperature readings froze. This method was therefore not selected for permanent use.

Across 151 supplied samples from the extended trial, kernel capacity dropped from 61% to 1% while Android reported 100%. Voltage: 3.982–4.065 V; temperature: 34.8–37.3 °C; health: Good. No shutdown was reported. Samples are discontinuous and no zero-percent result is available.

[Measurement extract (CSV)](measurements/2026-12-28-battery-guard.csv)

## 3. Selective capacity handling

Following the selective V2 trial, Android test mode was successfully restored to normal. BatteryService reported 100%, 4.008 V, 36.1 °C and Good health. The independent fuel gauge reported 1%; live telemetry updates resumed.

## 4. Continuous automatic operation

Installation and reboot of the reference device succeeded according to the owner. Long-term testing is underway. Startup at 0%, outage recovery and long-term electrical safety remain unverified.

[Automatic service and ADB commands](../tools/experimental/service.md)

## 5. Technical background

- [MAX17050 kernel driver](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardware fuel-gauge calculations.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android battery data and graceful shutdown. Test mode also freezes Android temperature updates.
- BMS/power supply: sampled readings cannot rule out short voltage transients; the exact cause of hard shutdown remains unverified.

[Power and assembly](../hardware/power-build.md) · [ADB tools](../tools/README.en.md)
