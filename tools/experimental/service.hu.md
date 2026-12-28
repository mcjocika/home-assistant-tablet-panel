# Battery Guard – folyamatos automatikus üzem

[🇬🇧 English](service.md) · [Főoldal](../../README.hu.md) · [ADB eszközök](../README.hu.md)

A szolgáltatás a V2 célzott töltöttség-felülbírálását használja, időkorlát nélkül. Csak megfelelő tápellátási adatok mellett tartja a panel által olvasott töltöttséget 100%-on. A független töltöttségmérő, feszültség, hőmérséklet és az akkumulátorállapot olvasása változatlan. A felügyeleti folyamat hibánál visszaállítja az eredeti töltöttségadatot; ugyanabban a rendszerindítási ciklusban nincs automatikus újrapróbálkozás. A naplófájlok automatikusan cserélődnek.

Működési feltételek: 3,95–4,12 V, 15–40 °C, jó állapot (Good), present=1 és érvényes független töltöttségmérő adatok. Ezek a referenciapróba feltételei. [Tápellátás](../../hardware/power-build.hu.md).

Kiadási állapot: a V2 célzott átállása működött a referenciaeszközön. A folyamatos indítócsomag szimulált telepítési és hibakezelési próbája sikeres; a készülékes újraindítás a tulajdonos visszajelzése szerint sikeres, a hosszú távú teszt folyamatban van.

## 1. Letöltés

Windows CMD:

```cmd
curl.exe -fL -o panel-install-service.sh https://raw.githubusercontent.com/mcjocika/home-assistant-tablet-panel/main/tools/experimental/panel-install-service.sh
```

## 2. Telepítés

Feltöltés ADB-n:

```cmd
adb push panel-install-service.sh /data/local/tmp/
```

Telepítés:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-install-service.sh'"
```

`SERVICE_INSTALLED_NEXT_RESTART` jelzi a sikeres telepítést. Az ismert korábbi panelindító szkript mentése automatikus, más userinit fájlt a telepítő nem ír felül. Nem módosítja az éppen futó felügyeletet, és nem indítja újra a tabletet.

Ellenőrzés:

```cmd
adb shell "su -c 'ls -l /data/local/userinit.sh /data/local/tablet-panel-service/panel-capacity-service.sh'"
```

## 3. ADB-újraindítás

Sikeres telepítés után, a készülék mellett:

```cmd
adb reboot
```

Várd meg a rendszer és a hálózat felállását. ADB Wi-Fi esetén szükség szerint csatlakozz újra a saját eszközed IP-címével. Ha az eredeti töltöttség eléri a 0%-ot, a készülék a rendszerindító szkript előtt is leállhat.

## 4. Állapot

```cmd
adb shell "su -c 'sh /data/local/tablet-panel-service/panel-capacity-service.sh status'"
```

A megfelelő állapot: `GUARD_ACTIVE`, a healthd töltöttségértéke 100%, élő feszültség és hőmérséklet, független SOC, nincs BatteryService tesztmód.

A rendszerindító naplója:

```cmd
adb shell "su -c 'cat /data/local/tablet-panel-service/boot-launch.log'"
```

A szolgáltatás utolsó 30 naplósora:

```cmd
adb shell "su -c 'tail -n 30 /data/local/tablet-panel-service/service.log'"
```

## 5. Letiltás és visszakapcsolás

Letiltáskor az eredeti töltöttség visszatér; alacsony értéknél a tablet leállhat:

```cmd
adb shell "su -c 'touch /data/local/tablet-panel-service/disabled'"
```

Visszakapcsolás a következő rendszerindításra:

```cmd
adb shell "su -c 'rm -f /data/local/tablet-panel-service/disabled'"
```
