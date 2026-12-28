# Battery Guard – automatic startup

[Magyar](boot.hu.md) · [ADB tools](../README.md)

The reference GT-P5220 with LineageOS 14.1 supports executing `/data/local/userinit.sh`. The installer builds on V2 selective capacity override. Voltage, temperature, health, present and charger state remain live. The ten-hour supervised boot trial uses a separate watchdog and restoration on faults. The installer does not change a running V2 trial. Physical-device reboot test: pending.

## Download

Download the self-contained [installer](jedi-install-boot.sh) in Windows CMD:

```cmd
curl.exe -fL -o jedi-install-boot.sh https://raw.githubusercontent.com/mcjocika/home-assistant-jedi-panel/main/tools/experimental/jedi-install-boot.sh
```

## Installation

Push over ADB:

```cmd
adb push jedi-install-boot.sh /data/local/tmp/
```

Install as root:

```cmd
adb shell "su -c 'sh /data/local/tmp/jedi-install-boot.sh'"
```

Success: `BOOT_INSTALLED_NEXT_RESTART`. An existing userinit file is not overwritten; the installer stops in that case.

Verify the installed hook:

```cmd
adb shell "su -c 'ls -l /data/local/userinit.sh /data/local/jedi-panel/jedi-capacity-boot.sh'"
```

## First startup

On the next restart the guard starts via the userinit hook. Restart manually under supervision. If the original charge level reaches 0%, Android may shut down before the startup hook runs.

Query status after startup:

```cmd
adb shell "su -c 'sh /data/local/jedi-panel/jedi-capacity-boot.sh status'"
```

Boot log:

```cmd
adb shell "su -c 'cat /data/local/jedi-panel/boot-launch.log'"
```

Live Android data:

```cmd
adb shell dumpsys battery
```

Expected results: `TRIAL_ACTIVE`, healthd level 100, separate fuel-gauge level, live voltage and temperature, and no `UPDATES STOPPED`.

## Disable

The command below disables the guard and restores original capacity. A low fuel-gauge value may cause the tablet to shut down:

```cmd
adb shell "su -c 'touch /data/local/jedi-panel/disabled'"
```

Re-enable the installed startup hook for the next reboot:

```cmd
adb shell "su -c 'rm -f /data/local/jedi-panel/disabled'"
```

The guard does not automatically restart in the same boot cycle after faults or expiry. [Battery research](../../docs/power-research.md) · [Power arrangement](../../hardware/power-build.md).
