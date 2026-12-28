# Batteryless power experiment — research only

[Magyar](power-research.hu.md)

**Do not use this as a power-conversion guide or an unattended installation.** Lithium-cell handling, custom power rails and unverified protective circuits can create fire or equipment damage hazards. Do not remove cells, bridge protections, or copy voltage settings based on this report. Use a qualified power design and verify protection under transient load and fault conditions.

## Observations (reference GT-P5220)

The project investigated an existing experimental batteryless tablet. The factory protection board was retained; a separate regulated supply was used. This does not establish that the protections remained effective.

| Measurement | Early | Later |
|---|---:|---:|
| Reported charge level | 82% | 79% |
| Sampled rail voltage range over 16 min | 4.024 V | 4.055 V |
| Reported temperature | 28.1 °C | 29.8 °C |
| Gauge FULLCAP | 6754 mAh | 6754 mAh |
| Gauge REMCAP_REP, over ~27 min | 5675 mAh | 5327 mAh |

The reported capacity decreased by approximately 1 percentage point every 5 minutes. The driver logs are consistent with an accumulated current measurement, although no physical cells were present. Brief voltage dips are not excluded by minute-resolution logs.

The running kernel was identified as 3.4.34-lineage-gc918a88. Its [defconfig](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/arch/x86/configs/lineage_santos10_defconfig) enables the MAX17050 coulomb-counting driver. The alternate configured voltage-tracking branch would also stop reporting real current, so it was not adopted. The [driver](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c) and [Android BatteryService](https://android.googlesource.com/platform/frameworks/base/+/android-7.1.2_r36/services/core/java/com/android/server/BatteryService.java) explain the two software layers.

## Current status

A short supervised AC-reporting proof of concept via an in-memory mount made Android report external power without freezing the other fields. It neither changed the hardware charger nor stopped the fuel gauge's internal count. A failed connection briefly occurred, later recovered. Prior hard shutdowns and the need for full power removal remain unexplained until tested; hardware protection and long-term stability have **not** been validated.

The modification script, hardware wiring recipe, boot partition backup and real home logs are **intentionally not published** while validation is pending. This project publishes only read-only ADB diagnostics.

## Validation gates before any wider release

- Fault behavior and independent electrical/thermal protection verified by a qualified person.
- Supply stability under real load and transients, and safe recovery from a power loss.
- No silent loss of live sensor readings, no disabled protections, and a dependable rollback when a process is killed.
- ADB-independent recovery, sustained supervised operation and a documented long-duration test.

**Update (2026-12-28):** owner confirmed prototype connection points and a five-minute Battery Guard trial successfully restored live updates. See the [photo documentation](../hardware/power-build.md). Survival at 0% and long-term operation remain unverified.
