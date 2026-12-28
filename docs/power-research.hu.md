# Akkumulátor nélküli tápellátási kísérlet — kutatási jegyzet

[English](power-research.md)

**Nem bekötési vagy felügyelet nélküli üzemeltetési útmutató.** Lítiumcellák, egyedi tápellátás és ellenőrizetlen védelmek tüzet vagy eszközkárosodást okozhatnak. Ne távolíts el cellát, ne hidalj át védelmet és ne másolj feszültségbeállítást e jegyzet alapján. A tápellátást ellenőrzött tervezéssel, tranziens- és hibavizsgálatokkal kell igazolni.

## A GT-P5220 referenciaeszközön mért adatok

Egy már átalakított, akkumulátor nélküli tableten végeztük a vizsgálatot. A gyári védőpanel megmaradt, a táplálás külön szabályozott tápegységről történt. Ez önmagában nem igazolja a védelmek hatásosságát.

| Paraméter | Korai érték | Későbbi érték |
|---|---:|---:|
| Kijelzett töltöttség | 82% | 79% |
| Mintavételezett feszültségtartomány 16 perc alatt | 4,024 V | 4,055 V |
| Jelzett hőmérséklet | 28,1 °C | 29,8 °C |
| FULLCAP | 6754 mAh | 6754 mAh |
| REMCAP_REP, kb. 27 perc alatt | 5675 mAh | 5327 mAh |

A jelzett töltöttség nagyjából ötpercenként egy százalékponttal csökkent akkor is, amikor a feszültség nem esett számottevően. A kernel naplója töltésmennyiség-számlálással konzisztens, fizikailag jelen lévő cellák nélkül. A perces mintavétel nem zárja ki a rövid feszültségletöréseket.

A kernel 3.4.34-lineage-gc918a88. A [konfiguráció](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/arch/x86/configs/lineage_santos10_defconfig) szerint a MAX17050 coulomb-counting meghajtó aktív. Az alternatív feszültségkövető ágban az áramkiolvasás is elveszne, ezért azt nem választottuk. A [meghajtó](https://github.com/santos10-dev/android_kernel_samsung_santos10/blob/c918a88/drivers/battery/max17050_fuelgauge.c) és az [Android BatteryService](https://android.googlesource.com/platform/frameworks/base/+/android-7.1.2_r36/services/core/java/com/android/server/BatteryService.java) két külön réteget mutat.

## Jelenlegi állapot

Egy felügyelt, ideiglenes AC-jelzési próba során az Android külső áramot jelzett anélkül, hogy a többi adatot befagyasztottuk volna. Nem módosította a hardveres töltővezérlőt és nem állította meg a töltésszámlálót. Az ADB rövid időre megszakadt, később helyreállt. A korábbi teljes leállások és a hosszú áramtalanítás szükségessége még nem igazolt okú; a védelmek működése és a tartós stabilitás **nem ellenőrzött**.

Az AC-jelzés módosító szkriptje, a bootmentés és a valódi otthoni naplók **nem nyilvánosak**, amíg a validálás nem zárult le. Csak olvasó diagnosztikát közlünk.

## További feltételek

- Független villamos és hővédelem, valamint hibaviselkedés szakember által ellenőrizve.
- Tápstabilitás valós terhelés és tranziens esetén, biztonságos visszaállás.
- Élő mérések és védelmek megőrzése, folyamatkieséskor garantált visszaállás.
- ADB-től független helyreállítás, felügyelt tartós próba és dokumentált hosszú távú teszt.

**Frissítés (2026-12-28):** a tulajdonos megerősítette a prototípus kapcsolási pontjait, és a Battery Guard ötperces próba sikeresen visszaállt. Lásd a [fényképes dokumentációt](../hardware/power-build.hu.md). A 0%-os és tartós működés még nem igazolt.
