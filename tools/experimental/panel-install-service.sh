#!/system/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
# Continuous service installer. Installation does not reboot or change the current mount.
set -eu
[ "$(id -u)" = 0 ] || { echo ROOT_REQUIRED; exit 1; }
ROOT=/data/local/tablet-panel-service
USERINIT=/data/local/userinit.sh
STAGED=/data/local/userinit.sh.panel-service-new
[ -r /system/etc/init.d/90userinit ] && grep -q /data/local/userinit.sh /system/etc/init.d/90userinit ||
    { echo USERINIT_HOOK_UNAVAILABLE; exit 1; }
[ -r /proc/sys/kernel/random/boot_id ] || { echo BOOT_ID_UNAVAILABLE; exit 1; }
[ ! -e "$ROOT" ] && [ ! -L "$ROOT" ] || { echo EXISTING_SERVICE_DIRECTORY; exit 1; }
[ ! -e "$STAGED" ] && [ ! -L "$STAGED" ] || { echo EXISTING_STAGING_FILE; exit 1; }
hook_hash() {
    result=$(sha256sum "$USERINIT") || return 1
    printf '%s\n' "${result%% *}"
}
previous=none
if [ -e "$USERINIT" ] || [ -L "$USERINIT" ]; then
    [ -f "$USERINIT" ] && [ ! -L "$USERINIT" ] || { echo EXISTING_USERINIT_NOT_OVERWRITTEN; exit 1; }
    command -v sha256sum >/dev/null 2>&1 || exit 1
    previous=$(hook_hash) || exit 1
    case "$previous" in
      a6fad4a3d7c352006d7e0baa7e3b11521127ed8b2fa29093b71d7573f75ceb3d|3ba7aca12f2c6cc5d1761b40f014aa997bef80eb0fb9d2f23609b865512a7cf8) ;;
      *) echo EXISTING_USERINIT_NOT_OVERWRITTEN; exit 1;;
    esac
fi
umask 077
mkdir "$ROOT"
chmod 700 "$ROOT"
cat > "$ROOT/panel-capacity-service.sh" <<'PANEL_SERVICE_GUARD_EOF'
#!/system/bin/sh
# Tablet Panel continuous capacity guard / folyamatos töltöttségfelügyelet.
# SPDX-License-Identifier: AGPL-3.0-only
ROOT=/data/local/tablet-panel-service
BOOT_ID=$(cat /proc/sys/kernel/random/boot_id 2>/dev/null) || exit 2
case "$BOOT_ID" in ''|*[!0-9a-f-]*) exit 2;; esac
BASE=$ROOT/run-$BOOT_ID
SYS=/sys/class/power_supply/battery
CAP=$SYS/capacity
RAW=/sys/class/power_supply/sec-fuelgauge/capacity
RAW_SOC=$SYS/batt_read_raw_soc
VALUE=$BASE/value
LOG=$ROOT/service.log
LOG_LIMIT=262144
LEASE=8

MODE=${1:-}
say() {
    line="$(date '+%Y-%m-%d %H:%M:%S') $*"
    case "$MODE" in
      run|watchdog)
        size=0
        if [ -f "$LOG" ]; then read -r size rest <<EOF_SIZE
$(wc -c < "$LOG")
EOF_SIZE
        fi
        if num "$size" && [ "$size" -ge "$LOG_LIMIT" ]; then
            mv -f "$LOG" "$LOG.1"
        fi
        printf '%s\n' "$line" >> "$LOG"
        ;;
      *) printf '%s\n' "$line";;
    esac
}
num() { case "$1" in ''|*[!0-9]*) return 1;; *) return 0;; esac; }
now() { read -r up rest < /proc/uptime || return 1; printf '%s\n' "${up%%.*}"; }
mounted() {
    while read -r mid parent dev root mp rest; do
        [ "$mp" = "$1" ] && return 0
    done < /proc/self/mountinfo
    return 1
}
telemetry() {
    [ ! -e "$ROOT/disabled" ] || return 1
    voltage=$(cat "$SYS/voltage_now") && temperature=$(cat "$SYS/temp") &&
    health=$(cat "$SYS/health") && present=$(cat "$SYS/present") &&
    original=$(cat "$RAW") && raw_soc=$(cat "$RAW_SOC") || return 1
    num "$voltage" && num "$temperature" && num "$original" && num "$raw_soc" &&
    [ "$original" -le 100 ] && [ "$raw_soc" -le 10000 ] &&
    [ "$voltage" -ge 3950000 ] && [ "$voltage" -le 4120000 ] &&
    [ "$temperature" -ge 150 ] && [ "$temperature" -le 400 ] &&
    [ "$health" = Good ] && [ "$present" = 1 ]
}
cleanup_mounts() {
    # Never unmount an unrelated existing mount.
    if [ -f "$BASE/armed" ] && mounted "$REALCAP"; then
        umount "$CAP" || { mounted "$REALCAP" && return 1; }
    fi
    [ ! -f "$BASE/armed" ] || ! mounted "$REALCAP" || return 1
    rm -f "$BASE/armed" "$BASE/active"
    return 0
}
fail_closed() {
    # If our overlay cannot be removed, request normal low-level shutdown
    # through its backing file instead of leaving a false full indication.
    if [ -f "$BASE/armed" ] && mounted "$REALCAP" && [ -f "$VALUE" ]; then
        printf '0\n' > "$VALUE" && say 'RESTORE_FALLBACK_ZERO'
    fi
}
[ "$(id -u)" = 0 ] || { say 'ROOT_REQUIRED'; exit 2; }
REALCAP=$(readlink -f "$CAP") || exit 2
[ -n "$REALCAP" ] && [ -r "$CAP" ] || exit 2

case "${1:-}" in
status)
    say 'KERNEL / SYSFS'
    printf 'fuelgauge_capacity='; cat "$RAW"
    printf 'fuelgauge_raw_soc='; cat "$RAW_SOC"
    for p in capacity voltage_now temp health present; do printf '%s=' "$p"; cat "$SYS/$p"; done
    say 'HEALTHD'; dumpsys batteryproperties
    say 'BATTERYSERVICE'; dumpsys battery
    if [ -f "$BASE/active" ] && mounted "$REALCAP" && [ ! -f "$BASE/stop" ]; then
        main=$(cat "$BASE/pid" 2>/dev/null); wd=$(cat "$BASE/watchdog" 2>/dev/null)
        if num "$main" && num "$wd" && kill -0 "$main" 2>/dev/null && kill -0 "$wd" 2>/dev/null; then say 'GUARD_ACTIVE'; else say 'GUARD_NOT_VERIFIED'; fi
    else say 'GUARD_INACTIVE'; fi
    tail -n 8 "$LOG" 2>/dev/null || true
    exit 0;;
start)
    [ -d "$ROOT" ] && [ ! -e "$ROOT/disabled" ] || { say 'BOOT_GUARD_DISABLED_OR_NOT_INSTALLED'; exit 2; }
    [ ! -e "$BASE" ] || { say 'EXISTING_GUARD_DIRECTORY; inspect status first'; exit 2; }
    mounted "$REALCAP" && { say 'EXISTING_CAPACITY_MOUNT'; exit 2; }
    telemetry || { say 'ABORT_TELEMETRY'; exit 2; }
    command -v nohup >/dev/null 2>&1 || exit 2
    umask 077; mkdir "$BASE" || exit 2
    if command -v setsid >/dev/null 2>&1; then
        nohup setsid sh "$0" run </dev/null >/dev/null 2>&1 &
    else
        nohup sh "$0" run </dev/null >/dev/null 2>&1 &
    fi
    i=0
    while [ "$i" -lt 12 ]; do
        if [ -f "$BASE/active" ] && [ ! -f "$BASE/stop" ]; then say 'GUARD_STARTED'; exit 0; fi
        [ ! -f "$BASE/done" ] || break
        sleep 1; i=$((i+1))
    done
    : > "$BASE/stop"; say 'START_NOT_VERIFIED; stop requested'; tail -n 8 "$LOG"; exit 1;;
stop)
    [ -d "$BASE" ] || { say 'NO_GUARD'; exit 0; }
    : > "$BASE/stop" || exit 1
    i=0
    while [ "$i" -lt 12 ] && [ ! -f "$BASE/done" ]; do sleep 1; i=$((i+1)); done
    if [ -f "$BASE/done" ] && ! mounted "$REALCAP"; then
        say 'RESTORED'; exit 0
    fi
    say 'RESTORATION_NOT_VERIFIED; inspect status'; exit 1;;
watchdog)
    trap '' HUP
    trap ': > "$BASE/stop"' INT TERM
    printf '%s\n' "$$" > "$BASE/watchdog" || exit 2
    main=$2; start=$3; num "$main" && num "$start" || exit 2
    while [ ! -f "$BASE/done" ]; do
        tick=$(now) || break
        beat=$(cat "$BASE/beat" 2>/dev/null) || break
        num "$tick" && num "$beat" || break
        kill -0 "$main" 2>/dev/null || break
        [ ! -f "$BASE/stop" ] && [ "$tick" -ge "$beat" ] &&
        [ $((tick-beat)) -le "$LEASE" ] &&
        telemetry || break
        sleep 1
    done
    if [ ! -f "$BASE/done" ]; then
        : > "$BASE/stop"
        say 'WATCHDOG_RESTORE'
        # Retry until reverted, including transient cleanup errors.
        while [ ! -f "$BASE/done" ]; do
            if cleanup_mounts; then : > "$BASE/done"; say 'WATCHDOG_RESTORED'; break; fi
            [ -f "$BASE/fallback" ] || { fail_closed; : > "$BASE/fallback"; }
            say 'WATCHDOG_RESTORE_RETRY'; sleep 1
        done
    fi
    exit 0;;
run) ;;
*) say 'Usage: start | status | stop'; exit 2;;
esac

[ -d "$BASE" ] || exit 2
[ ! -f "$BASE/pid" ] || exit 2
printf '%s\n' "$$" > "$BASE/pid" || exit 2
finish() {
    trap - EXIT INT TERM HUP
    : > "$BASE/stop"
    if num "${wd:-}" && kill -0 "$wd" 2>/dev/null; then
        n=0
        while [ ! -f "$BASE/done" ] && [ "$n" -lt 10 ]; do sleep 1; n=$((n+1)); done
        [ ! -f "$BASE/done" ] || { say 'RESTORED'; return 0; }
    fi
    if cleanup_mounts; then : > "$BASE/done"; say 'RESTORED'; else fail_closed; say 'RESTORE_FAILED; watchdog will retry'; fi
}
trap finish EXIT
trap 'exit 1' INT TERM HUP
mounted "$REALCAP" && exit 2
telemetry || exit 2
[ ! -f "$BASE/stop" ] || exit 2
printf '100\n' > "$VALUE" || exit 2
chmod 644 "$VALUE" || exit 2
start=$(now) && num "$start" || exit 2
printf '%s\n' "$start" > "$BASE/beat" || exit 2
if command -v setsid >/dev/null 2>&1; then
    nohup setsid sh "$0" watchdog "$$" "$start" </dev/null >/dev/null 2>&1 &
else
    nohup sh "$0" watchdog "$$" "$start" </dev/null >/dev/null 2>&1 &
fi
i=0
while [ ! -s "$BASE/watchdog" ] && [ "$i" -lt 4 ]; do sleep 1; i=$((i+1)); done
wd=$(cat "$BASE/watchdog" 2>/dev/null); num "$wd" && kill -0 "$wd" 2>/dev/null || exit 2
[ ! -f "$BASE/stop" ] && telemetry || exit 2
[ ! -f "$BASE/stop" ] && telemetry || exit 2
: > "$BASE/armed" || exit 2
mount -o bind "$VALUE" "$CAP" || exit 2
mounted "$REALCAP" && [ "$(cat "$CAP")" = 100 ] || exit 2
[ ! -f "$BASE/stop" ] || exit 2
: > "$BASE/active" || exit 2
say "START fuelgauge_capacity=$original raw_soc=$raw_soc selective_capacity=100 mode=continuous"
last=-1
while [ ! -f "$BASE/stop" ]; do
    tick=$(now) && num "$tick" || break
    [ "$tick" -ge "$start" ] || break
    kill -0 "$wd" 2>/dev/null && telemetry && mounted "$REALCAP" || break
    [ "$(cat "$CAP")" = 100 ] || break
    printf '%s\n' "$tick" > "$BASE/beat.tmp" && mv "$BASE/beat.tmp" "$BASE/beat" || break
    if [ "$last" -lt 0 ] || [ $((tick-last)) -ge 15 ]; then
        say "fuelgauge_capacity=$original raw_soc=$raw_soc capacity=100 voltage_uv=$voltage temp_tenths_c=$temperature health=$health"
        last=$tick
    fi
    sleep 1
done
say 'GUARD_END'
PANEL_SERVICE_GUARD_EOF
cat > "$ROOT/panel-service-launch.sh" <<'PANEL_SERVICE_LAUNCH_EOF'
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
PANEL_SERVICE_LAUNCH_EOF
cat > "$ROOT/panel-service-userinit.sh" <<'PANEL_SERVICE_USERINIT_EOF'
#!/system/bin/sh
# SPDX-License-Identifier: AGPL-3.0-only
# PANEL continuous guard launcher / rendszerindítási szolgáltatás
ROOT=/data/local/tablet-panel-service
[ ! -e "$ROOT/disabled" ] || exit 0
[ -r "$ROOT/panel-capacity-service.sh" ] || exit 1
command -v nohup >/dev/null 2>&1 || exit 1
# Do not block sysinit; wait only for the expected sysfs files.
if command -v setsid >/dev/null 2>&1; then
    nohup setsid sh "$ROOT/panel-service-launch.sh" </dev/null >"$ROOT/boot-launch.log" 2>&1 &
else
    nohup sh "$ROOT/panel-service-launch.sh" </dev/null >"$ROOT/boot-launch.log" 2>&1 &
fi
exit 0
PANEL_SERVICE_USERINIT_EOF
for p in panel-capacity-service.sh panel-service-launch.sh panel-service-userinit.sh; do
    sh -n "$ROOT/$p"
    chown 0:0 "$ROOT/$p"
    chmod 700 "$ROOT/$p"
done
# Backup only a verified earlier project hook. Refuse changes by other programs.
if [ "$previous" = none ]; then
    [ ! -e "$USERINIT" ] && [ ! -L "$USERINIT" ] || exit 1
else
    [ "$(hook_hash)" = "$previous" ] || exit 1
    cp "$USERINIT" "$ROOT/userinit.previous"
fi
( set -C; cat "$ROOT/panel-service-userinit.sh" > "$STAGED" )
chown 0:0 "$STAGED"
chmod 700 "$STAGED"
if [ "$previous" = none ]; then
    [ ! -e "$USERINIT" ] && [ ! -L "$USERINIT" ] || exit 1
else
    [ "$(hook_hash)" = "$previous" ] || exit 1
fi
mv -f "$STAGED" "$USERINIT"
echo SERVICE_INSTALLED_NEXT_RESTART
