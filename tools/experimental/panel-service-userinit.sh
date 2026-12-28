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
