# Akkumulátor nélküli működés — mérések és állapot

[English](power-research.md) · [Hardver és kapcsolási topológia](../hardware/power-build.hu.md)

## Referenciarendszer

- GT-P5220, kernel: `3.4.34-lineage-gc918a88`.
- MAX17050, [coulomb-counting konfiguráció](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/arch/x86/configs/lineage_santos10_defconfig).
- SCT2650 DC–DC, jelentett beállítás: 4,05 V; gyári BMS megtartva, külön ébresztőgomb.

## 2026-12-28 — mérések

| Vizsgálat | Eredmény |
|---|---|
| 16 perces akkumulátormérés | 82% → 79%; 4,024–4,055 V; 28,1–29,8 °C |
| FULLCAP / REMCAP_REP | 6754 mAh / 5675 → 5327 mAh (kb. 27 perc) |
| AC-jelzés szimulációja | 75% → 72%; a kernel merülése folytatódott |
| Android 100% szimuláció | Kerneladat változatlanul tovább frissül; gyári állapot visszaállítható |
| Battery Guard (300 s) | 263 minta; 67% → 66%; 3,954–4,044 V; 30,7–33,0 °C; Good; visszaállítás: sikeres |
| 0%-os vizsgálat | Hosszú, felügyelt teszt folyamatban |
| Stabil 24/7 működés | Nem igazolt |

## Működési rétegek

- [MAX17050 kernelmeghajtó](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardveres töltöttségszámítás.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android akkumulátoradat és szabályos leállítás. A tesztüzemmód az Android hőmérséklet-frissítését is befagyasztja.
- BMS/tápegység: a mintavétel nem zárja ki a rövid tranziens feszültségesést; a teljes leállás pontos oka még nem igazolt.

## Üzembe helyezési feltételek

A cellamentes prototípus nem minősített 24/7 táplálás. Tartós használathoz független túláram- és hővédelem, tranziens- és hibavizsgálat, biztonságos leállítás és helyreállítás szükséges. A nyilvános [ADB eszközök](../tools/README.md) csak olvasási műveleteket végeznek.
