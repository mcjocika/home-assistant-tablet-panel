# Earlier supervised V2 trial

[🇭🇺 Magyar](README.hu.md) · [ADB guide](../README.en.md)

This is the earlier time-limited development trial. Current solution: [continuous service](service.md).

The script temporarily replaces reads of the `capacity` file only. The independent fuel gauge is read from `sec-fuelgauge/capacity` and `batt_read_raw_soc`; voltage, temperature, health, present and charger state remain live. It does not enable or disable BatteryService test mode.


- **Execution:** Root, supervised, up to 2 hours
- **Operating window:** 3.95–4.12 V; 15–40 °C; Good; present=1
- **Out of range or fault:** Watchdog restores the original reading
- **Stop / expiry:** Restores original capacity; low level may shut down the tablet
- **Automatic startup:** Not installed

The operating window defines reference trial abort conditions, not certified hardware limits. [Power documentation](../../hardware/power-build.md).

The separate 90-second bind-mount probe passed on the GT-P5220. The first combined trial ran but the original-capacity bind alias also read 100%. Independent fuel gauge reported 1%, raw SOC 129. The revised V2 script started on the device; after ending the previous BatteryService test mode it reported 100%, 4.008 V and 36.1 °C. Long-term service and 0% remain unverified.


## Operations

Push the script:

```cmd
adb push panel-capacity-trial.sh /data/local/tmp/
```

Start the V2 trial:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh start'"
```

Status, healthd, BatteryService and recent log lines:

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh status'"
```

Stop the trial (restore original capacity):

```cmd
adb shell "su -c 'sh /data/local/tmp/panel-capacity-trial.sh stop'"
```

[Install automatic startup](boot.md).
