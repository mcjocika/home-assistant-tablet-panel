# Korábbi felügyelt V2 próba

[🇬🇧 English](README.en.md) · [ADB útmutató](../README.hu.md)

Ez a fejlesztés korábbi, időkorlátos próbája. A jelenlegi megoldás: [folyamatos szolgáltatás](service.hu.md).

A script kizárólag a `capacity` fájl olvasását helyettesíti ideiglenesen. A független fuel gauge értéke a `sec-fuelgauge/capacity` és `batt_read_raw_soc` fájlokból olvasható; az élő feszültség, hőmérséklet, health, present és töltőállapot változatlan. A BatteryService tesztmódját nem kapcsolja be, nem kapcsolja ki.


- **Futtatás:** Root, felügyelt, legfeljebb 2 óra
- **Működési tartomány:** 3,95–4,12 V; 15–40 °C; Good; present=1
- **Határértéken kívül vagy hibánál:** A watchdog visszaállítja az eredeti adatot
- **Leállítás / lejárat:** Eredeti töltöttség visszaállítása; alacsony értéknél a tablet leállhat
- **Automatikus indítás:** Nem telepített

A működési tartomány a referenciapróba megszakítási feltétele, nem a hardver minősített határértéke. [Tápellátási dokumentáció](../../hardware/power-build.hu.md).

A 90 másodperces külön bind mount próba sikeres a GT-P5220 készüléken. Az első összetett script futott, de az eredeti értéknek szánt bind mount is 100%-ot jelzett. A független fuel gauge 1%, raw SOC 129 értéket jelzett. A javított V2 script készüléken elindult; a korábbi BatteryService tesztmód kikapcsolása után 100%, 4,008 V és 36,1 °C volt a jelentett állapot. A tartós üzem és a 0% még nem igazolt.

## Műveletek

A script feltöltése:

```cmd
adb push panel-capacity-trial.sh /data/local/tmp/
```

A V2 próba indítása:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh start'"
```

Állapot, healthd, BatteryService és az utolsó naplósorok:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh status'"
```

Próba leállítása (eredeti töltöttség visszaállítása):

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh stop'"
```

[Automatikus indítás telepítése](boot.hu.md).
