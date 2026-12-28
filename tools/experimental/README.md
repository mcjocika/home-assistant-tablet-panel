# Felügyelt, célzott töltöttségvizsgálat / Supervised selective capacity trial

## Magyar

A script kizárólag a `capacity` fájl olvasását helyettesíti ideiglenesen. Az eredeti érték külön bind mounton olvasható; az élő feszültség, hőmérséklet, health, present és töltőállapot változatlan. A BatteryService tesztmódját nem kapcsolja be, nem kapcsolja ki.

A próba legfeljebb két órán át fut, kizárólag felügyelettel. Root szükséges, az eszköz típusát és a tápellátást ellenőrizni kell. Az abortablak (3,95–4,12 V, 15–40 °C, Good, present) a referenciapróba megfigyelt tartományához igazodik, nem minősített biztonsági határérték. A független hardvervédelmek működését nem igazolja. A watchdog és a visszaállítás szoftveres, ezért nem nyújt garanciát hardver- vagy kernelhibára. Hibánál vagy lejáratkor az eredeti töltöttség visszatérése leállást eredményezhet. Nem telepít boot szolgáltatást.

A 90 másodperces külön bind mount próba sikeres a GT-P5220 készüléken; ez az összetett script készüléken még nem tesztelt.

## English

The script temporarily replaces reads of the `capacity` file only. The original value remains readable through a separate bind mount; voltage, temperature, health, present and charger state remain live. It does not enable or disable BatteryService test mode.

The trial lasts at most two hours and requires supervision, root and verification of the device and power arrangement. The abort window (3.95–4.12 V, 15–40 °C, Good, present) is based on the reference trial, not certified safety limits. Independent hardware protection is not validated. The software watchdog and restoration cannot guarantee protection from hardware or kernel failures. Fault or expiry may trigger shutdown when the original capacity returns. It does not install a boot service.

The separate 90-second bind-mount probe passed on the GT-P5220; the combined script has not yet been tested on the physical device.
