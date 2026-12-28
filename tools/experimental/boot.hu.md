# Battery Guard – automatikus indítás

[English](boot.md) · [ADB eszközök](../README.md)

A GT-P5220 LineageOS 14.1 referencia támogatja a `/data/local/userinit.sh` futtatását. A telepítő a V2 célzott töltöttség-felülbírálására épül. A feszültség, hőmérséklet, health, present és töltőállapot élő adat marad. A 10 órás felügyelt rendszerindítási próba külön watchdogot és hibánál visszaállítást használ. A futó V2-t a telepítő nem módosítja. Készülékes újraindítási teszt: függőben.

## Letöltés

Windows CMD-ben letölthető az egyfájlos [telepítő](jedi-install-boot.sh):

```cmd
curl.exe -fL -o jedi-install-boot.sh https://raw.githubusercontent.com/mcjocika/home-assistant-jedi-panel/main/tools/experimental/jedi-install-boot.sh
```

## Telepítés

Feltöltés ADB-n:

```cmd
adb push jedi-install-boot.sh /data/local/tmp/
```

Telepítés root jogosultsággal:

```cmd
adb shell "su -c 'sh /data/local/tmp/jedi-install-boot.sh'"
```

Sikeres telepítés: `BOOT_INSTALLED_NEXT_RESTART`. A meglévő userinit fájl nincs felülírva; ilyen esetben a telepítő megáll.

A telepített hook ellenőrzése:

```cmd
adb shell "su -c 'ls -l /data/local/userinit.sh /data/local/jedi-panel/jedi-capacity-boot.sh'"
```

## Első indítás

A következő újraindításkor a guard a userinit hookból indul. Az újraindítás kézzel, felügyelet mellett történjen. Az eredeti töltöttség 0%-ánál az Android esetleg még az indítóhook előtt leállhat.

Indítás után állapotlekérdezés:

```cmd
adb shell "su -c 'sh /data/local/jedi-panel/jedi-capacity-boot.sh status'"
```

A rendszerindítás naplója:

```cmd
adb shell "su -c 'cat /data/local/jedi-panel/boot-launch.log'"
```

Android élő adatai:

```cmd
adb shell dumpsys battery
```

A sikeres működés jele: `TRIAL_ACTIVE`, healthd level 100, a fuel gauge külön értéke, frissülő feszültség és hőmérséklet, valamint nincs `UPDATES STOPPED`.

## Kikapcsolás

A következő parancs letiltja a guardot és visszaállítja az eredeti töltöttséget. Alacsony fuel gauge értéknél ez a tablet leállását okozhatja:

```cmd
adb shell "su -c 'touch /data/local/jedi-panel/disabled'"
```

A telepített automatikus indítás visszakapcsolása a következő rendszerindításra:

```cmd
adb shell "su -c 'rm -f /data/local/jedi-panel/disabled'"
```

A guard hibánál vagy időkorlátnál nem indul újra automatikusan ugyanabban a rendszerindítási ciklusban. [Akkumulátorkutatás](../../docs/power-research.hu.md) · [Tápellátás](../../hardware/power-build.hu.md).
