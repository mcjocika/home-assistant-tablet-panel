#!/system/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
ROOT=/data/local/tablet-panel
SYS=/sys/class/power_supply/battery
i=0
while [ "$i" -lt 20 ]; do
    [ ! -e "$ROOT/disabled" ] || exit 0
    if [ -r "$SYS/capacity" ] && [ -r "$SYS/voltage_now" ] &&
       [ -r "$SYS/temp" ] && [ -r "$SYS/health" ] && [ -r "$SYS/present" ] &&
       [ -r "$SYS/batt_read_raw_soc" ] && [ -r /sys/class/power_supply/sec-fuelgauge/capacity ]; then
        exec sh "$ROOT/panel-capacity-boot.sh" start
    fi
    sleep 1
    i=$((i+1))
done
echo 'BOOT_NOT_STARTED: required telemetry unavailable'
exit 1
