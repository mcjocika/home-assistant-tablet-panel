# ADB diagnosztikai eszközök

[🇬🇧 English](README.en.md) · [Főoldal](../README.hu.md)

A parancsokhoz [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools) szükséges. A naplózók és az állapotlekérdezések csak olvasnak; több eszköznél állítsd be az `ANDROID_SERIAL` változót. A következő fájlparancsokat a repository gyökérkönyvtárából futtasd, a platform-tools legyen a PATH-ban.

## 1. Kapcsolat ellenőrzése

Csatlakoztatott eszközök listája:

```cmd
adb devices
```

Android build és kernel verzió:

```cmd
adb shell getprop ro.build.display.id
adb shell uname -a
```

## 2. Akkumulátor és tápellátás

Android rendszer által látott akkumulátorállapot:

```cmd
adb shell dumpsys battery
```

Healthd közvetlen adatai:

```cmd
adb shell dumpsys batteryproperties
```

Kernel akkumulátor-telemetria:

```cmd
adb shell cat /sys/class/power_supply/battery/uevent
```

A célzott felülbírálással érintett kapacitásérték:

```cmd
adb shell cat /sys/class/power_supply/battery/capacity
```

Független fuel gauge töltöttség és nyers SOC a referencia GT-P5220 készüléken:

```cmd
adb shell cat /sys/class/power_supply/sec-fuelgauge/capacity
adb shell cat /sys/class/power_supply/battery/batt_read_raw_soc
```

Az összes fenti akkumulátoradat egyetlen parancsban, Windows CMD-ből ([panel-status.cmd](panel-status.cmd)):

```cmd
tools\panel-status.cmd
```

Linux/macOS ([panel-status.sh](panel-status.sh)):

```sh
sh tools/panel-status.sh
```

## 3. Időszakos naplózás

20 minta, percenként, Windows PowerShell ([collect-battery.ps1](collect-battery.ps1)):

```powershell
.\tools\collect-battery.ps1 -Samples 20 -IntervalSeconds 60 -OutputFile battery-log.txt
```

Linux/macOS ([collect-battery.sh](collect-battery.sh)):

```sh
sh tools/collect-battery.sh 20 60 battery-log.txt
```

A naplóban a független fuel gauge értékei is szerepelnek, ha elérhetők. A kernel uevent és a külön felülbírált capacity olvasása eltérhet.

## 4. Célzott Battery Guard V2

A [V2 felügyelt próba](experimental/README.hu.md) csak a töltöttség olvasását módosítja. A fájl feltöltése, indítása, állapotlekérdezése és leállítása külön parancsokkal elérhető a hivatkozott útmutatóban.

## 5. Automatikus indítás

A [folyamatos üzemű szolgáltatás útmutatója](experimental/service.hu.md) tartalmazza a telepítési, újraindítási és ellenőrzési parancsokat. A [10 órás indítási próba](experimental/boot.hu.md) külön elérhető.
