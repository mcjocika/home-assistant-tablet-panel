# Installing LineageOS 14.1 — GT-P5220 (LTE)

[Magyar](firmware.hu.md) · [Full setup](setup.md)

## 0. Identify and back up

The reference is **GT-P5220 / santos10lte / 32-bit x86**, LineageOS 14.1 (Android 7.1.1). GT-P5200 (3G) and GT-P5210 (Wi-Fi) are different targets. This is an obsolete unofficial ROM; the matching original release is Alpha 1. Do not expect current security patches. Isolate the tablet on a trusted local network and do not expose it directly to the internet.

Perform firmware installation **on a workbench with an intact original battery, stable supported power, and a USB data cable**, before wall mounting. Back up user data, original firmware and device-specific EFS/BOOT/RECOVERY privately. Establish Download and Recovery mode access first. Flashing may erase data or brick the device.

## 1. Files

| Name | Original source / check |
|---|---|
| `lineage-14.1-20170406-UNOFFICIAL-santos10lte.zip` | [nels83, Android File Host](https://androidfilehost.com/?fid=529152257862717580), published MD5 `2b81e84d299af83ee150d46a7307763f` |
| `twrp-3.0.2-0-santos10lte.tar.md5` | [nels83, Odin format](https://androidfilehost.com/?fid=24591000424946074), MD5 `79619b87eb91287a1b26268fa700b25d` |
| Alternate recovery format | [ZIP for existing recovery](https://androidfilehost.com/?fid=24591000424946077), [IMG for Heimdall](https://androidfilehost.com/?fid=24591000424946075) — do not interchange formats |
| ADB | [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools) |
| Windows USB driver and Odin | Obtain a trustworthy, verifiable device-compatible version; do not use unknown modified installers. |

The ROM date matches the reference kernel's April 6, 2017 date, but exact binary equivalence of the downloaded ROM to the reference has not been verified. We do not mirror the firmware. MD5 checks accidental corruption against the publisher's value, not authenticity. On Windows: `certutil -hashfile lineage-14.1-20170406-UNOFFICIAL-santos10lte.zip MD5`.

## 2. Installation sequence (community recovery procedure)

1. Power off. Enter Download mode (GT-P5220: Volume Down + Home + Power, confirm as prompted). Connect by USB; ensure Odin recognizes the device.
2. Select the matching `santos10lte` TWRP `.tar.md5` in the AP/PDA field. Keep Re-Partition disabled, do not supply a PIT file or flash EFS, modem or bootloader. Disable Auto Reboot so that after success you can enter Recovery directly (Volume Up + Home + Power). Stop if recognition or flashing fails.
3. In TWRP, back up the original system and copy the backup to the PC. Copy the verified ROM ZIP to microSD or supported recovery storage. A clean ROM installation may require Data/System/Cache/Dalvik wipes after backups; **do not wipe internal storage, microSD or EFS**. Follow the specific ROM maintainer's instructions.
4. Install → select the `santos10lte` ROM ZIP → confirm. Reboot System only on success. If it fails, stop and recover from backup. The first boot may take several minutes. Google apps are not required for this panel; any separately needed legitimate package must match x86 / Android 7.1.
5. Check boot, touch, Wi-Fi, sound and normal battery operation. Enable USB debugging if needed and run `adb devices`, `adb shell getprop ro.build.display.id`, `adb shell getprop ro.product.cpu.abi`. Reference build: `lineage_santos10lte-userdebug 7.1.1 NOF27B 7282b955dd test-keys`.

This sequence is based on community documentation; **we have not repeated a fresh install for this repository**. [Community ROM/recovery documentation](https://4pda.to/forum/index.php?showtopic=815066) · [CM14.1 kernel source](https://github.com/santos10-dev/android_kernel_samsung_santos10/tree/cm-14.1). It is separate from the experimental power modification. Proceed to [Home Assistant setup](setup.md) once the system is functional.
