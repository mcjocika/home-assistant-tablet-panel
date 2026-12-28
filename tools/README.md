# Read-only ADB diagnostics / Csak olvasó ADB-diagnosztika

Use official [ADB](https://developer.android.com/tools/releases/platform-tools). Connect to your own tablet first, using a local trusted network or USB. These scripts select a connected device, collect a limited set of battery telemetry, and modify no settings. No root required. ADB and logs are sensitive: never publish raw logs containing IPs, serials, Wi-Fi information, names or camera images.

Windows PowerShell (from the repository, with adb on PATH):

```powershell
.\tools\collect-battery.ps1 -Samples 20 -IntervalSeconds 60 -OutputFile battery-log.txt
```

Linux / macOS:

```sh
sh tools/collect-battery.sh 20 60 battery-log.txt
```

Set `ANDROID_SERIAL` if multiple devices are connected. Ctrl+C stops logging. Do not use any of these samples as certified electrical safety limits.

Magyarul: először a saját, megbízható eszközödre csatlakozz. A program csak a szükséges akkumulátoradatokat olvassa és időbélyeggel menti, root és beállításmódosítás nélkül. Több eszköz esetén az `ANDROID_SERIAL` környezeti változóval válassz. Nyers naplót ne publikálj személyes/hálózati adatokkal. A mérés nem hitelesített villamos biztonsági vizsgálat.
