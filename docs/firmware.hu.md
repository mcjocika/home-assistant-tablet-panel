# LineageOS 14.1 telepítése — GT-P5220 (LTE)

[🇬🇧 English](firmware.md) · [Főoldal](../README.hu.md) · [Teljes telepítési sorrend](setup.hu.md)

## 0. Azonosítás és mentés

A referencia **GT-P5220 / santos10lte / 32 bites x86**, a 2017-es LineageOS 14.1 (Android 7.1.1) rendszerrel. A GT-P5200 (3G) és GT-P5210 (Wi-Fi) más ROM-ot és helyreállító rendszert igényel. A ROM nem hivatalos, elavult, és az eredeti kiadás Alpha 1. Biztonsági frissítést ne várj tőle. Használj elkülönített, megbízható otthoni hálózatot; a tabletet ne tedd interneten elérhetővé.

A firmware-frissítést **ép gyári akkumulátorral és stabil gyári táplálással, USB-adatkábellel, munkapadon**, a falra szerelés előtt végezd. Mentsd a felhasználói adatokat, a gyári firmware-t és a saját EFS/BOOT/RECOVERY adatokat biztonságos, privát helyre. Ismerd a Download és Recovery mód visszaállítási lehetőségét. A firmware írása törölheti az adatokat és indításképtelenné teheti a készüléket.

## 1. Fájlok

- **`lineage-14.1-20170406-UNOFFICIAL-santos10lte.zip`:** [nels83, Android File Host](https://androidfilehost.com/?fid=529152257862717580), közzétett MD5 `2b81e84d299af83ee150d46a7307763f`
- **`twrp-3.0.2-0-santos10lte.tar.md5`:** [nels83, Odin-formátum](https://androidfilehost.com/?fid=24591000424946074), MD5 `79619b87eb91287a1b26268fa700b25d`
- **TWRP alternatív formátum:** [ZIP meglévő recoveryhez](https://androidfilehost.com/?fid=24591000424946077), [IMG Heimdallhoz](https://androidfilehost.com/?fid=24591000424946075) — ne cseréld fel a formátumokat
- **ADB:** [Google Platform Tools](https://developer.android.com/tools/releases/platform-tools)
- **Windows USB-illesztőprogram és Odin:** Megbízható, ellenőrizhető forrásból, a készülékhez megfelelő verzió. Ismeretlen, módosított Odin-telepítőt ne használj.

A ROM dátuma megegyezik a referencia kernel 2017. április 6-i dátumával. Bináris egyezés: nem ellenőrzött. Letöltés: eredeti forrás. Az MD5 csak a közzétett fájl véletlen sérülésének ellenőrzésére szolgál, nem hiteles digitális aláírás. Windowsban: `certutil -hashfile lineage-14.1-20170406-UNOFFICIAL-santos10lte.zip MD5`.

## 2. Telepítési sorrend (közösségi recovery-eljárás)

1. A tabletet kikapcsolva lépj Download módba (GT-P5220: Hangerő le + Home + Power, majd a képernyőn jelzett megerősítés). Csatlakoztasd USB-n; Odinban ellenőrizd a felismert eszközt.
2. A megfelelő `santos10lte` TWRP `.tar.md5` fájlt az AP/PDA mezőben válaszd ki. A Re-Partition opció legyen kikapcsolva; ne adj meg PIT-et, ne írj EFS-t, modemet vagy bootloadert. Az Auto Reboot kikapcsolásával a sikeres flash után közvetlenül Recovery módba indulj (Hangerő fel + Home + Power). Ha a készülék nem ismerhető fel vagy a firmware írása sikertelen, állj meg.
3. TWRP-ben készíts saját mentést a még eredeti rendszeréről, másold át PC-re. A ROM zipet ellenőrizve tedd microSD-re vagy a recovery által támogatott tárhelyre. Új ROM tiszta telepítésénél ellenőrzött mentés után a recoveryben Data/System/Cache/Dalvik törlése szükséges lehet; **a belső tárhelyet, microSD-t és EFS-t ne töröld**. A konkrét ROM készítőjének utasítása a mérvadó.
4. Install → válaszd a `santos10lte` ROM ZIP-et → erősítsd meg. Sikeres telepítés után Reboot System. Hiba esetén ne erőltesd, térj vissza a mentéshez. Első indulás percekig tarthat. Google-csomag nem szükséges a panelhez; ha külön igény van rá, csak x86 és Android 7.1 kompatibilis legális csomag jöhet szóba.
5. Ellenőrizd az Android indulását, érintést, Wi-Fi-t, hangot és normál akkumulátorkezelést. Az USB-hibakeresés engedélyezése után `adb devices`, `adb shell getprop ro.build.display.id`, `adb shell getprop ro.product.cpu.abi`. A referencia build: `lineage_santos10lte-userdebug 7.1.1 NOF27B 7282b955dd test-keys`.

Forrás: közösségi telepítési dokumentáció. A referencia működik; a leírt teljes újratelepítési eljárást külön még nem ellenőriztük. [Közösségi ROM/recovery leírás](https://4pda.to/forum/index.php?showtopic=815066) · [Kernel forrás CM14.1](https://github.com/santos10-dev/android_kernel_samsung_santos10/tree/cm-14.1). Ez az eljárás nem a tápellátási kísérlet része. Ha működik a rendszer, folytasd a [Home Assistant telepítéssel](setup.hu.md).
