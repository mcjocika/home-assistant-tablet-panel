# Telepítési útmutató

[🇬🇧 English](setup.md) · [Főoldal](../README.hu.md)

## 1. Tablet előkészítése

Kezdj működő eszközzel, biztonságos, gyártó által támogatott táplálással. Mentsd a saját adataidat, azonosítsd a pontos modellt és processzorarchitektúrát. A referencia GT-P5220 x86, **nem ARM**. Az Android 7.1 elavult; ne tedd közvetlenül elérhetővé az interneten, ne tárolj rajta érzékeny fiókokat.

A referencia GT-P5220 LineageOS 14.1 rendszert használ. Tiszta telepítés és újabb upstream verziók ellenőrzése: függőben.

A részletes, modellegyezéssel, ROM- és TWRP-forrásokkal kiegészített leírás: [LineageOS telepítése](firmware.hu.md).

## 2. Home Assistant és Tessera

1. A referencia Home Assistant OS. Támogatott gépre a [Home Assistant OS telepítési útmutató](https://www.home-assistant.io/installation/) alapján telepítsd. Core/OS minimumverzió: nincs megállapítva. A Core/Container önmagában nem rendelkezik Apps/Bővítmények áruházzal; a következő útmutató HA OS-re vonatkozik.
2. HA: Beállítások → Alkalmazások (korábbi verzió: Bővítmények) → Telepítés/Áruház → hárompontos menü → Tárolók → add hozzá `https://github.com/MaxGramser/homeassistant_espscreen` címet. Telepítsd a Tessera Screen Managert, indítsd, engedélyezd az indítást rendszerinduláskor és az oldalsávban megjelenítést. A referencia Tessera 0.4.133; mai verziók eltérhetnek.
3. Tessera verziók és részletek: [upstream dokumentáció](https://github.com/agillis/tessera).
4. A [Tile Screen kiadásokból](https://github.com/tek79/tilescreen/releases) válaszd ki az Android-verziódnak és CPU-dnak megfelelő APK-t. Ha nincs megfelelő bináris, az upstream fordítási útmutató alapján dolgozz. Tile Screen APK: kiadás függőben.
5. A fejlesztői APK adatai és kiadási állapota: [Tile Screen APK](app-build.hu.md). Telepítsd az eszközödnek megfelelő ellenőrzött APK-t `adb install -r TileScreen.apk` paranccsal USB-n vagy a helyi Android csomagtelepítővel. Indítsd, csatlakozz ugyanahhoz a megbízható helyi hálózathoz, mint a HA. A Home gombbal válaszd Tile Screent alapértelmezett kezdőképernyőnek, ha már ellenőrizted a visszatérést.
6. HA → Beállítások → Eszközök és szolgáltatások → ESPHome: add hozzá a felfedezett tabletet, majd a konfigurációjában engedélyezd a Home Assistant-műveletek végrehajtását. Ha nem látszik, ellenőrizd a helyi hálózatot, eszközfelfedezést és a verzióhoz tartozó [Tile Screen dokumentációt](https://github.com/tek79/tilescreen). Külön ESPHome Device Builder bővítmény nem kötelező.
7. A Tessera Screen Managerben válaszd ki a párosított kijelzőt, fekvő tájolást és kezdésként 4 oszlop × 3 sor elrendezést.

## 3. Elrendezés

A [magyar](../layouts/panel-example.hu.layout.json) és [angol](../layouts/panel-example.en.layout.json) minta a projekt v04 elrendezéséből készült, nem a jelenlegi tablet változatlan exportja. A meglévő elrendezést mentsd, mielőtt importálod. Ha a verziód nem fogadja el a JSON-t, építsd fel az oldalakat a szerkesztőben.

Minden `example_` entitást cserélj a saját Home Assistant entitásodra. Az óra és energia beépített csempék támogatása verziófüggő. A médiaválasztó opcionális külön segédentitás; ha nincs ilyen, helyettesítsd hagyományos médialejátszó csempével.

- **Főoldal:** Óra, időjárás, termosztát, világítás navigáció, két frissülő kamera
- **Kamerák:** Hét kamerahely, csak kettő időszakosan frissül, a többi érintésre nyitható
- **Világítás:** Általános beltéri/kültéri vezérlés
- **Energia:** Teljesítmény- és mérőentitások
- **Zene és rádió:** Médialejátszó, opcionális választó

Az élőkép (Live picture) beállítást csak a két folyamatosan frissülő kamerához használd. A többinél érintésre nyíljon meg a kép. Régi tableten lassabb frissítéssel kezdj, majd nézd az erőforrásigényt. Ez időszakosan frissített kép; nem garantáltan teljes képsebességű videófolyam.

Mentsd és küldd a kijelzőre, majd próbálj ki minden entitást. Médiát és időjárást csak az egyszerű óra/világítás próba után adj hozzá.

[Kijelzőprofilok](../layouts/README.hu.md) · [Médialejátszás](../home-assistant/README.hu.md)

## 4. Opcionális ADB

[Google platform-tools](https://developer.android.com/tools/releases/platform-tools). A régi vezeték nélküli ADB-t csak megbízható helyi hálózaton és átmenetileg használd; nincs modern transzportvédelme. Használat után kapcsold ki. A [diagnosztikai eszközök](../tools/README.hu.md) csak olvasnak; nem módosítják az akkumulátoradatokat, és nem igényelnek rootot.

## 5. Keret, felszerelés

A [keret dokumentációja](../hardware/README.hu.md) alapján ellenőrizd az illesztést, a kábelhelyet, fali rögzítést és a szellőzést. A normál táplálást és a panelt külön teszteld. Akkumulátor nélküli tápellátás nem feltétel; az még külön kutatási téma.

A felszerelt referencia fotói és a külön akkumulátor nélküli kísérlet: [fényképes tápellátási dokumentáció](../hardware/power-build.hu.md).
