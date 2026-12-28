# ADB diagnosztika / ADB diagnostics

[Magyar](#magyar) · [English](#english)

## Fájlok / Files

| Fájl / File | Magyar | English |
|---|---|---|
| [jedi-status.cmd](jedi-status.cmd) | Egyszeri állapot (Windows CMD) | One-shot status (Windows CMD) |
| [jedi-status.sh](jedi-status.sh) | Egyszeri állapot (Linux/macOS) | One-shot status (Linux/macOS) |
| [collect-battery.ps1](collect-battery.ps1) | Időszakos napló (Windows PowerShell) | Periodic logging (Windows PowerShell) |
| [collect-battery.sh](collect-battery.sh) | Időszakos napló (Linux/macOS) | Periodic logging (Linux/macOS) |
| [jedi-capacity-trial.sh](experimental/jedi-capacity-trial.sh) | Célzott, felügyelt V2 próba (Android root) | Selective supervised V2 trial (Android root) |
| [Kísérleti útmutató / Experimental guide](experimental/README.md) | Indítás, állapot, visszaállítás | Start, status, restoration |

## Magyar

Telepítsd a [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools) csomagot. Csatlakozz a saját tablethez USB-n vagy megbízható helyi hálózaton. A naplózók csak olvasnak; root nem szükséges.

Egyszeri állapot (Windows CMD): `tools\jedi-status.cmd`; Linux/macOS: `sh tools/jedi-status.sh`. A naplózók a külön fuel gauge adatokat is rögzítik, ha a fájlok rendelkezésre állnak. A célzott felülbírálás közben a `POWER_SUPPLY_CAPACITY` és a külön `capacity` fájl értéke eltérhet, mert a kernel uevent és a sysfs olvasás külön útvonal.

**Windows PowerShell**

```powershell
.\tools\collect-battery.ps1 -Samples 20 -IntervalSeconds 60 -OutputFile battery-log.txt
```

**Linux / macOS**

```sh
sh tools/collect-battery.sh 20 60 battery-log.txt
```

Több eszköznél állítsd be az `ANDROID_SERIAL` változót. Megszakítás: Ctrl+C. Nyers személyes naplókat ne publikálj.

A külön [kísérleti célzott próba](experimental/README.md) nem naplózó, rootot és felügyeletet igényel.

## English

Install [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools). Connect to your own tablet using USB or a trusted local network. Loggers are read-only and do not require root.

One-shot status (Windows CMD): `tools\jedi-status.cmd`; Linux/macOS: `sh tools/jedi-status.sh`. Loggers also record separate fuel-gauge readings where available. During selective override, `POWER_SUPPLY_CAPACITY` and the separate `capacity` file may differ because kernel uevents and sysfs reads use separate paths.

**Windows PowerShell**

```powershell
.\tools\collect-battery.ps1 -Samples 20 -IntervalSeconds 60 -OutputFile battery-log.txt
```

**Linux / macOS**

```sh
sh tools/collect-battery.sh 20 60 battery-log.txt
```

Set `ANDROID_SERIAL` if multiple devices are connected. Stop with Ctrl+C. Do not publish unredacted personal logs.

The separate [experimental selective trial](experimental/README.md) is not a logger and requires root and supervision.
