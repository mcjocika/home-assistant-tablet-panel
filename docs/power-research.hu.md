# Akkumulátorfelügyelet – a fejlesztés és a mérési eredmények

[🇬🇧 English](power-research.md) · [Főoldal](../README.hu.md) · [Fényképes útmutató](../hardware/power-build.hu.md)

## 1. A kiindulási probléma

GT-P5220, kernel: `3.4.34-lineage-gc918a88`, MAX17050 töltöttségmérő. A referencia cellamentes prototípusában a becsült töltöttség 82%-ról 79%-ra csökkent, miközben a mért feszültség 4,024–4,055 V, a hőmérséklet 28,1–29,8 °C volt. A hálózati töltés jelzésének szimulációja nem állította meg a csökkenést.

## 2. Az első szoftveres próba

Az Android 100%-os tesztértéke mellett a kernel tovább mérte az adatokat, de a BatteryService feszültség- és hőmérsékletjelzése befagyott. Ezért ezt a módszert nem választottuk tartós megoldásnak.

A hosszabb próba 151 közölt mintájában a kernel 61%-ról 1%-ra csökkent, az Android 100%-ot mutatott. Feszültség: 3,982–4,065 V; hőmérséklet: 34,8–37,3 °C; állapot: jó (Good). Leállást nem jelentettek. A minták nem folytonosak, 0%-os eredmény nincs.

[Mérési kivonat (CSV)](measurements/2026-12-28-battery-guard.csv)

## 3. Célzott töltöttségkezelés

A V2 célzott próba után az Android tesztmódját sikeresen megszüntettük. A BatteryService 100%-ot, 4,008 V-ot, 36,1 °C-ot és jó (Good) állapotot mutatott. A független töltöttségmérő 1%-ot jelzett; az élő adatfrissítés helyreállt.

## 4. Folyamatos automatikus működés

A folyamatos szolgáltatás telepítése és a referencia újraindítása sikeres volt a tulajdonos visszajelzése alapján. A hosszú távú próba folyamatban van. A 0%-os indítás, áramszünet utáni helyreállás és a tartós villamos biztonság még nem igazolt.

[Automatikus szolgáltatás és ADB-parancsok](../tools/experimental/service.hu.md)

## 5. Műszaki háttér

- [MAX17050 kernelmeghajtó](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c): hardveres töltöttségszámítás.
- [Android BatteryService](https://github.com/LineageOS/android_frameworks_base/blob/cm-14.1/services/core/java/com/android/server/BatteryService.java): Android akkumulátoradat és szabályos leállítás. A tesztüzemmód az Android hőmérséklet-frissítését is befagyasztja.
- BMS/tápegység: a mintavétel nem zárja ki a rövid tranziens feszültségesést; a teljes leállás pontos oka még nem igazolt.

[Tápellátás és szerelés](../hardware/power-build.hu.md) · [ADB eszközök](../tools/README.hu.md)
