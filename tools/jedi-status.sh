#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
set -eu
adb get-state >/dev/null
adb shell 'echo KERNEL_SYSFS; cat /sys/class/power_supply/battery/uevent; echo FUELGAUGE_CAPACITY; if test -r /sys/class/power_supply/sec-fuelgauge/capacity; then cat /sys/class/power_supply/sec-fuelgauge/capacity; else echo unavailable; fi; echo FUELGAUGE_RAW_SOC; if test -r /sys/class/power_supply/battery/batt_read_raw_soc; then cat /sys/class/power_supply/battery/batt_read_raw_soc; else echo unavailable; fi; echo HEALTHD; dumpsys batteryproperties; echo BATTERYSERVICE; dumpsys battery'
