# Felügyelt, célzott töltöttségvizsgálat / Supervised selective capacity trial

## Magyar

A script kizárólag a `capacity` fájl olvasását helyettesíti ideiglenesen. A független fuel gauge értéke a `sec-fuelgauge/capacity` és `batt_read_raw_soc` fájlokból olvasható; az élő feszültség, hőmérséklet, health, present és töltőállapot változatlan. A BatteryService tesztmódját nem kapcsolja be, nem kapcsolja ki.

A próba legfeljebb két órán át fut, kizárólag felügyelettel. Root szükséges, az eszköz típusát és a tápellátást ellenőrizni kell. Az abortablak (3,95–4,12 V, 15–40 °C, Good, present) a referenciapróba megfigyelt tartományához igazodik, nem minősített biztonsági határérték. A független hardvervédelmek működését nem igazolja. A watchdog és a visszaállítás szoftveres, ezért nem nyújt garanciát hardver- vagy kernelhibára. Hibánál vagy lejáratkor az eredeti töltöttség visszatérése leállást eredményezhet. Nem telepít boot szolgáltatást.

A 90 másodperces külön bind mount próba sikeres a GT-P5220 készüléken. Az első összetett script futott, de az eredeti értéknek szánt bind mount is 100%-ot jelzett. A független fuel gauge 1%, raw SOC 129 értéket jelzett. A javított V2 script készüléken elindult; 17:05:25-kor a korábbi BatteryService tesztmód kikapcsolása után 100%, 4,008 V és 36,1 °C volt a jelentett állapot. A tartós üzem és a 0% még nem igazolt.

## English

The script temporarily replaces reads of the `capacity` file only. The independent fuel gauge is read from `sec-fuelgauge/capacity` and `batt_read_raw_soc`; voltage, temperature, health, present and charger state remain live. It does not enable or disable BatteryService test mode.

The trial lasts at most two hours and requires supervision, root and verification of the device and power arrangement. The abort window (3.95–4.12 V, 15–40 °C, Good, present) is based on the reference trial, not certified safety limits. Independent hardware protection is not validated. The software watchdog and restoration cannot guarantee protection from hardware or kernel failures. Fault or expiry may trigger shutdown when the original capacity returns. It does not install a boot service.

The separate 90-second bind-mount probe passed on the GT-P5220. The first combined trial ran but the original-capacity bind alias also read 100%. Independent fuel gauge reported 1%, raw SOC 129. The revised V2 script started on the device; at 17:05:25 after ending the previous BatteryService test mode it reported 100%, 4.008 V and 36.1 °C. Long-term service and 0% remain unverified.


## Műveletek / Operations

ADB platform-tools directory; selected device via `ANDROID_SERIAL` if needed.

```cmd
adb push jedi-capacity-trial.sh /data/local/tmp/
adb shell "su -c 'sh /data/local/tmp/jedi-capacity-trial.sh start'"
adb shell "su -c 'sh /data/local/tmp/jedi-capacity-trial.sh status'"
```

Leállítás / Stop (az eredeti töltöttség visszatérése leállást okozhat / restoration of original capacity may trigger shutdown):

```cmd
adb shell "su -c 'sh /data/local/tmp/jedi-capacity-trial.sh stop'"
```

A script nem módosítja a BatteryService tesztmódját és nem telepít automatikus indítást. Ha korábbi BatteryService tesztmód fut, az átállás előtt ellenőrizd a `healthd` jelentett töltöttségét és a V2 `TRIAL_ACTIVE` állapotát. A referencia készüléken a 90userinit támogatja a `/data/local/userinit.sh` indítást; ennek tartós használata nincs validálva.

The script does not change BatteryService test mode or install automatic startup. If an earlier BatteryService test mode is active, verify the level reported by healthd and V2 `TRIAL_ACTIVE` before handover. On the reference device, 90userinit supports launching `/data/local/userinit.sh`; permanent use has not been validated.
