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
| Battery Guard V0.3 — hosszú próba | 11:19:58–16:27:32 CET; 61% → 1%; Android 100%; nem jelentettek leállást |
| 0%-os vizsgálat | A közölt mintákban nem érte el a 0%-ot |
| Stabil 24/7 működés | Nem igazolt |

## Hosszú, felügyelt próba – 2026-12-28

[Letölthető mérési kivonat (CSV)](measurements/2026-12-28-battery-guard.csv)

| Mutató | Érték |
|---|---|
| Időtartam a státuszlekérdezésig | 5 óra 7 perc 34 másodperc |
| Egyedi, közölt minták | 151 (nem folytonos napló) |
| Kernel által jelentett töltöttség | 61% → 1% |
| Android BatteryService | Minden közölt mintában 100% |
| Feszültség (minták) | 3,982–4,065 V |
| Hőmérséklet (minták) | 34,8–37,3 °C |
| Kernel health | Good, minden mintában |
| 1%-os minták | 78, 15:47:48 és 16:27:27 között |

Az utolsó státusz: 16:27:32, 1%, 4,015 V, 36,2 °C; Battery Guard futott. Az Android hőmérsékletjelzése eközben 34,8 °C-on, a feszültségjelzése 4,026 V-on maradt. A 0% eléréséről, a teszt végét követő állapotról és az automatikus újraindításról nincs mérési eredmény.

### Tartós üzem

A LineageOS 14.1 BatteryService tesztmódjában a töltöttség felülbírálása az összes élő BatteryService-adat frissítését felfüggeszti. A verzió forráskódjában a hőmérséklet, feszültség és health külön nem állítható be ezzel a shell felülettel. A V0.3 felügyelt, időkorlátos diagnosztikai eszköz, nem telepíthető állandó 24/7 szolgáltatásként. A tartós megoldás követelménye a téves töltöttségbecslés célzott kezelése, élő védelmi adatokkal, hibánál normál Android-működésre visszatéréssel, valamint a független hardvervédelmek igazolásával.

## Célzott capacity-próba

A `/sys/class/power_supply/battery/capacity` fájl ideiglenes bind mountja 90 másodperces felügyelt próbában sikeres. A healthd a közölt 18 státuszmintából az első négyben 1%-ot, a következő tizennégyben 100%-ot jelzett. A 100%-os mintákban a feszültség 4,023–4,031 V, a hőmérséklet 35,6–35,8 °C; az értékek frissültek, health=2 (Good), present=1, AC/USB/wireless=0. A próba leválasztása sikeres, a korábbi BatteryService tesztmód közben aktív maradt.

A LineageOS `healthd` [forráskódja](https://github.com/LineageOS/android_system_core/blob/cm-14.1/healthd/BatteryMonitor.cpp) külön olvassa a töltöttség- és védelmi adatokat. A `90userinit` script a `/data/local/userinit.sh` automatikus futtatását támogatja; tartós telepítés és automatikus újraindítás nem igazolt. A [felügyelt célzott próba](../tools/experimental/README.md) kísérleti.

Az összetett próba 16:58:34-kor aktív volt: healthd 100%, 4,021 V, 35,9 °C; BatteryService tesztmód még aktív. Az eredetinek szánt bind-mount alias 100%-ot mutatott, a külön fuel gauge 1%-ot, a raw SOC 129-et. A V2 közvetlenül a független fuel gauge fájlokat olvassa. Ez a V1-próba előtti állapot.

### V2 átállás — 17:05:25 CET

| Adat | Eredmény |
|---|---|
| Független fuel gauge (17:04:34) | 1%, raw SOC 129 |
| Healthd (17:04:34) | 100%, 4,025 V, 36,0 °C |
| BatteryService tesztmód visszaállítása (17:05:25) | RESTORED: OK |
| BatteryService a visszaállítás után | 100%, 4,008 V, 36,1 °C, Good, present=true |
| AC / USB / wireless | false / false / false |

A BatteryService tesztmód megszűnt; a célzott V2 próba működött. Az élő adatfrissítés helyreállt. A 0% elérése, újraindítás és tartós 24/7 működés nem igazolt. A V2 kétórás felügyelt próba, 17:03:28-kor indult; automatikus indulás nincs telepítve.

## Működési rétegek

- [MAX17050 kernelmeghajtó](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardveres töltöttségszámítás.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android akkumulátoradat és szabályos leállítás. A tesztüzemmód az Android hőmérséklet-frissítését is befagyasztja.
- BMS/tápegység: a mintavétel nem zárja ki a rövid tranziens feszültségesést; a teljes leállás pontos oka még nem igazolt.

## Üzembe helyezési feltételek

A cellamentes prototípus nem minősített 24/7 táplálás. Tartós használathoz független túláram- és hővédelem, tranziens- és hibavizsgálat, biztonságos leállítás és helyreállítás szükséges. A nyilvános [ADB naplózók](../tools/README.md) csak olvasási műveleteket végeznek; a célzott kísérleti teszt elkülönített eszköz.
