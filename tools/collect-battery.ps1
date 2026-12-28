# SPDX-License-Identifier: AGPL-3.0-only
param(
  [ValidateRange(1,100000)][int]$Samples = 20,
  [ValidateRange(1,86400)][int]$IntervalSeconds = 60,
  [string]$OutputFile = "battery-log.txt",
  [string]$Adb = "adb"
)
$ErrorActionPreference = 'Stop'
& $Adb get-state | Out-Null
if ($LASTEXITCODE -ne 0) { throw 'ADB device not connected' }
for ($i=0; $i -lt $Samples; $i++) {
    $data = & $Adb shell 'cat /sys/class/power_supply/battery/uevent || exit 1; if test -r /sys/class/power_supply/sec-fuelgauge/capacity; then echo PANEL_FUELGAUGE_CAPACITY=$(cat /sys/class/power_supply/sec-fuelgauge/capacity); fi; if test -r /sys/class/power_supply/battery/batt_read_raw_soc; then echo PANEL_FUELGAUGE_RAW_SOC=$(cat /sys/class/power_supply/battery/batt_read_raw_soc); fi'
    if ($LASTEXITCODE -ne 0) { throw 'ADB read failed' }
    $lines = @((Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ'))
    $lines += $data | Where-Object { $_ -match '^(POWER_SUPPLY_(STATUS|HEALTH|PRESENT|VOLTAGE_NOW|VOLTAGE_AVG|CURRENT_NOW|CURRENT_AVG|CAPACITY|TEMP|CHARGE_NOW)|PANEL_FUELGAUGE_(CAPACITY|RAW_SOC))=' }
    $lines += ''
    Add-Content -LiteralPath $OutputFile -Value $lines -Encoding utf8
    if ($i -lt $Samples-1) { Start-Sleep -Seconds $IntervalSeconds }
}
Write-Host "Saved: $OutputFile"
