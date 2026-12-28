#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
set -eu
samples=${1:-20}
interval=${2:-60}
out=${3:-battery-log.txt}
case "$samples" in ''|*[!0-9]*) echo "Invalid samples" >&2; exit 2;; esac
case "$interval" in ''|*[!0-9]*) echo "Invalid interval" >&2; exit 2;; esac
[ "$samples" -gt 0 ] && [ "$interval" -gt 0 ] || exit 2
adb get-state >/dev/null
i=0
while [ "$i" -lt "$samples" ]; do
  report=$(adb shell 'cat /sys/class/power_supply/battery/uevent || exit 1; if test -r /sys/class/power_supply/sec-fuelgauge/capacity; then echo PANEL_FUELGAUGE_CAPACITY=$(cat /sys/class/power_supply/sec-fuelgauge/capacity); fi; if test -r /sys/class/power_supply/battery/batt_read_raw_soc; then echo PANEL_FUELGAUGE_RAW_SOC=$(cat /sys/class/power_supply/battery/batt_read_raw_soc); fi') || exit 1
  { date -u '+%Y-%m-%dT%H:%M:%SZ'; printf '%s\n' "$report" | tr -d '\r' | grep -E '^(POWER_SUPPLY_(STATUS|HEALTH|PRESENT|VOLTAGE_NOW|VOLTAGE_AVG|CURRENT_NOW|CURRENT_AVG|CAPACITY|TEMP|CHARGE_NOW)|PANEL_FUELGAUGE_(CAPACITY|RAW_SOC))=' || true; printf '\n'; } >> "$out"
  i=$((i + 1))
  [ "$i" -ge "$samples" ] || sleep "$interval"
done
printf 'Saved: %s\n' "$out"
