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
| Battery Guard V0.3 — extended trial | 11:19:58–16:27:32 CET; 61% → 1%; Android 100%; no shutdown reported |
| Zero-percent trial | 0% not reached in the supplied samples |
| Stable 24/7 operation | Not validated |

## Extended supervised trial — 2026-12-28

[Download measurement extract (CSV)](measurements/2026-12-28-battery-guard.csv)

| Metric | Value |
|---|---|
| Duration to final status query | 5 hours 7 minutes 34 seconds |
| Unique supplied samples | 151 (not a continuous log) |
| Kernel-reported charge level | 61% → 1% |
| Android BatteryService | 100% in every supplied sample |
| Voltage (samples) | 3.982–4.065 V |
| Temperature (samples) | 34.8–37.3 °C |
| Kernel health | Good in every sample |
| 1% samples | 78, from 15:47:48 to 16:27:27 |

Final status: 16:27:32, 1%, 4.015 V, 36.2 °C; Battery Guard running. Android's temperature and voltage readings remained at 34.8 °C and 4.026 V respectively. No result is available for reaching 0%, the end of the test or automatic restart.

### Long-term operation

LineageOS 14.1 BatteryService test mode suspends all live BatteryService updates when the level is overridden. This version's source does not expose separate temperature, voltage or health setters through that shell interface. V0.3 is a supervised, time-limited diagnostic, not a permanent 24/7 service. Long-term operation requires a targeted correction of the false charge estimate, with live safety telemetry, restoration of normal Android behavior on faults and validation of independent hardware protection.

## Selective capacity probe

A temporary bind mount over `/sys/class/power_supply/battery/capacity` passed a 90-second supervised probe. Healthd reported 1% in the first four supplied status samples and 100% in the following fourteen. At 100%, voltage was 4.023–4.031 V and temperature 35.6–35.8 °C; values continued updating, health=2 (Good), present=1 and AC/USB/wireless=0. Unmount succeeded; the previous BatteryService test mode remained active throughout.

LineageOS `healthd` [source](https://github.com/LineageOS/android_system_core/blob/cm-14.1/healthd/BatteryMonitor.cpp) reads charge level and safety telemetry separately. The `90userinit` script supports automatically executing `/data/local/userinit.sh`; permanent installation and automatic restart are not validated. The [supervised selective trial](../tools/experimental/README.md) is experimental.

The combined trial was active at 16:58:34: healthd 100%, 4.021 V, 35.9 °C; BatteryService test mode still active. The attempted original-capacity bind alias showed 100%, while the independent fuel gauge reported 1% and raw SOC 129. V2 reads the independent fuel gauge files directly. This was the V1 trial state.

### V2 handover — 17:05:25 CET

| Data | Result |
|---|---|
| Independent fuel gauge (17:04:34) | 1%, raw SOC 129 |
| Healthd (17:04:34) | 100%, 4.025 V, 36.0 °C |
| BatteryService test-mode restoration (17:05:25) | RESTORED: OK |
| BatteryService after restoration | 100%, 4.008 V, 36.1 °C, Good, present=true |
| AC / USB / wireless | false / false / false |

BatteryService test mode ended; the selective V2 trial operated successfully. Live data updates were restored. Reaching 0%, reboot and long-term 24/7 operation remain unverified. V2 is a two-hour supervised trial started at 17:03:28; automatic startup is not installed.

## Functional layers

- [MAX17050 kernel driver](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardware fuel-gauge calculations.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android battery data and graceful shutdown. Test mode also freezes Android temperature updates.
- BMS/power supply: sampled readings cannot rule out short voltage transients; the exact cause of hard shutdown remains unverified.

## Commissioning requirements

The batteryless prototype is not a certified 24/7 supply. Long-term service requires independent overcurrent and thermal protection, transient and fault testing, safe shutdown and recovery. Public [ADB loggers](../tools/README.md) are read-only; the selective experimental trial is separate.
