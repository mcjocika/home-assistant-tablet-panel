# ADB diagnosztika / ADB diagnostics

[Magyar](#magyar) · [English](#english)

## Magyar

Telepítsd a [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools) csomagot. Csatlakozz a saját tablethez USB-n vagy megbízható helyi hálózaton. A naplózók csak olvasnak; root nem szükséges.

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
