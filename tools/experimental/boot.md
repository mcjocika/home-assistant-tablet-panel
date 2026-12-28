# Battery Guard – earlier time-limited boot trial

[Magyar](boot.hu.md) · [ADB tools](../README.en.md) · [Continuous service version](service.md)

The reference GT-P5220 with LineageOS 14.1 supports executing `/data/local/userinit.sh`. The installer builds on V2 selective capacity override. Voltage, temperature, health, present and charger state remain live. The ten-hour supervised boot trial uses a separate watchdog and restoration on faults. The installer does not change a running V2 trial. A separate reboot test of this earlier package is unverified; reboot of the current continuous service succeeded.

## 1. Download

Open the self-contained [installer](panel-install-boot.sh) and select GitHub’s **Download raw file** button.


## 2. Installation

Push over ADB:

```cmd
adb push panel-install-boot.sh /data/local/tmp/
```

Install as root:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-install-boot.sh'"
```

Success: `BOOT_INSTALLED_NEXT_RESTART`. An existing userinit file is not overwritten; the installer stops in that case.

Verify the installed hook:

```cmd
adb shell "su -c 'ls -l /data/local/userinit.sh /data/local/tablet-panel/panel-capacity-boot.sh'"
```

## 3. First startup

On the next restart the guard starts via the userinit hook. Restart manually under supervision. If the original charge level reaches 0%, Android may shut down before the startup hook runs.

Query status after startup:

```cmd
adb shell "su -c 'sh /data/local/tablet-panel/panel-capacity-boot.sh status'"
```

Boot log:

```cmd
adb shell "su -c 'cat /data/local/tablet-panel/boot-launch.log'"
```

Live Android data:

```cmd
adb shell dumpsys battery
```

Expected results: `TRIAL_ACTIVE`, healthd level 100, separate fuel-gauge level, live voltage and temperature, and no `UPDATES STOPPED`.

## 4. Disable

The command below disables the guard and restores original capacity. A low fuel-gauge value may cause the tablet to shut down:

```cmd
adb shell "su -c 'touch /data/local/tablet-panel/disabled'"
```

Re-enable the installed startup hook for the next reboot:

```cmd
adb shell "su -c 'rm -f /data/local/tablet-panel/disabled'"
```

The guard does not automatically restart in the same boot cycle after faults or expiry. [Battery research](../../docs/power-research.md) · [Power arrangement](../../hardware/power-build.md).
