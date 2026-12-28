# Batteryless operation — measurements and status

[Magyar](power-research.hu.md) · [Hardware and power topology](../hardware/power-build.md)

## Reference system

- GT-P5220, kernel: `3.4.34-lineage-gc918a88`.
- MAX17050, [coulomb-counting configuration](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/arch/x86/configs/lineage_santos10_defconfig).
- SCT2650 DC–DC, reported setting: 4.05 V; original BMS retained, separate wake button.

## 2026-12-28 — measurements

| Trial | Result |
|---|---|
| 16-minute battery sample | 82% → 79%; 4.024–4.055 V; 28.1–29.8 °C |
| FULLCAP / REMCAP_REP | 6754 mAh / 5675 → 5327 mAh (approx. 27 minutes) |
| AC indication simulation | 75% → 72%; kernel discharge estimate continued |
| Android 100% simulation | Kernel telemetry continues updating; live BatteryService restoration possible |
| Battery Guard (300 s) | 263 samples; 67% → 66%; 3.954–4.044 V; 30.7–33.0 °C; Good; restoration: passed |
| Zero-percent trial | Extended supervised testing in progress |
| Stable 24/7 operation | Not validated |

## Functional layers

- [MAX17050 kernel driver](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardware fuel-gauge calculations.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android battery data and graceful shutdown. Test mode also freezes Android temperature updates.
- BMS/power supply: sampled readings cannot rule out short voltage transients; the exact cause of hard shutdown remains unverified.

## Commissioning requirements

The batteryless prototype is not a certified 24/7 supply. Long-term service requires independent overcurrent and thermal protection, transient and fault testing, safe shutdown and recovery. Public [ADB tools](../tools/README.md) are read-only.
