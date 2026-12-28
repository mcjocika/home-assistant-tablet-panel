#!/system/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
ROOT=/data/local/tablet-panel-service
SYS=/sys/class/power_supply/battery
BOOT_ID=$(cat /proc/sys/kernel/random/boot_id 2>/dev/null) || exit 1
case "$BOOT_ID" in ''|*[!0-9a-f-]*) exit 1;; esac
# Remove only known stale state files from previous boot cycles.
for d in "$ROOT"/run-*; do
    [ -d "$d" ] && [ ! -L "$d" ] && [ "$d" != "$ROOT/run-$BOOT_ID" ] || continue
    rm -f "$d/active" "$d/armed" "$d/beat" "$d/beat.tmp" "$d/done" "$d/pid" "$d/stop" "$d/value" "$d/watchdog" "$d/fallback"
    rmdir "$d" 2>/dev/null || true
done
i=0
while [ "$i" -lt 20 ]; do
    [ ! -e "$ROOT/disabled" ] || exit 0
    if [ -r "$SYS/capacity" ] && [ -r "$SYS/voltage_now" ] &&
       [ -r "$SYS/temp" ] && [ -r "$SYS/health" ] && [ -r "$SYS/present" ] &&
       [ -r "$SYS/batt_read_raw_soc" ] && [ -r /sys/class/power_supply/sec-fuelgauge/capacity ]; then
        exec sh "$ROOT/panel-capacity-service.sh" start
    fi
    sleep 1
    i=$((i+1))
done
echo 'BOOT_NOT_STARTED: required telemetry unavailable'
exit 1
