# JEDI Home Panel — Home Assistant kijelző régi Android tabletekből

[🇬🇧 English](README.md) · [Telepítés](docs/setup.hu.md) · [3D nyomtatható fali keret](hardware/README.hu.md) · [Tápellátási kutatás](docs/power-research.hu.md)

Adj új életet egy régi tabletnek: teljes képernyős, érintésre optimalizált fali Home Assistant vezérlőpanel, nehéz böngészős felület nélkül. Független barkácsprojekt, nem hivatalos Home Assistant-, Tessera- vagy Samsung-termék.

![JEDI Home Panel látványterve](docs/images/jedi-panel-concept.png)

*A projekt eredeti grafikai koncepciója, nem képernyőfotó vagy valódi kameraélőkép.*

![Valódi felszerelt JEDI panel, privát kameraképek kitakarva](docs/images/build/mounted-panel-redacted.webp)

*2026. december 24-i valódi referenciafotó; a kameraképektől és otthoni személyes részletektől megtisztítva.*

**Új:** [LineageOS telepítés](docs/firmware.hu.md) · [JEDI APK adatai](docs/app-build.md) · [Fényképes tápellátási dokumentáció](hardware/power-build.hu.md)

## Referenciarendszer

| Elem | Referenciakonfiguráció |
|---|---|
| Tablet | Samsung Galaxy Tab 3 10.1 LTE, GT-P5220, 1280 × 800 |
| Android | LineageOS 14.1 (Android 7.1.1), 32 bites x86 |
| Panelkliens | Tile Screen 0.30.1-jedi.2 (helyi módosítás) |
| Képernyőkezelő | Tessera Manager 0.4.133 |
| Home Assistant | Home Assistant OS, ESPHome integráció |
| Keret | Saját két részes fali tartó; V2.5 Fusion-forrás és korábbi V2 nyomtatható fájlok |

A referenciapanel natív klienssel működik. A nagy kezelőgombok mellett kamerák, világítás, termosztát, időjárás, óra, energia és média elérhető. A nyilvános mintában oldalanként legfeljebb két periodikusan frissülő kameracsempét konfiguráltunk, összesen hét általános kameraslottal.

## Ismerkedés

1. Olvasd el a [telepítési útmutatót](docs/setup.hu.md). Első körben működő, megfelelő akkumulátorral és eredeti vagy gyártó által támogatott táppal kezdd.
2. A [Tile Screen](https://github.com/tek79/tilescreen) és a [Tessera](https://github.com/agillis/tessera) hivatalos projektjeiből telepítsd az eszközödnek megfelelő kiadásokat.
3. Importáld vagy alakítsd át a [magyar](layouts/jedi-example.hu.layout.json) vagy [angol](layouts/jedi-example.en.layout.json) Tessera mintát, az entitásokat cseréld a sajátjaidra.
4. Ellenőrizd a [nyomtatható tartót](hardware/README.hu.md) a szeletelőben, és próbaillesztés után nyomtasd ki. A V2.5 szerkeszthető forrás és a korábbi V2 STL/STEP külön revízió.
5. Hibakereséshez használd a [csak olvasó ADB eszközöket](tools/README.md).

![A rendszer kapcsolati ábrája](docs/images/architecture.svg)

## Állapot

- **A referenciaeszközön működik:** natív panel, Tessera kapcsolat és felszerelt fali tartó.
- **Elérhető:** kétnyelvű dokumentáció, mintaprofilok, CAD források, korábbi nyomtatható STL/STEP csomag, eredeti illusztrációk és csak olvasó diagnosztikai eszközök.
- **Még nincs itt:** az átadott módosított JEDI APK nyilvános kiadása és annak megfelelő forráskódja (a fejlesztői gép jelenleg offline). Az upstream app kinézete eltérhet.
- **Kísérleti:** akkumulátor nélküli táplálás és AC-állapotjelzés. Felügyelet nélküli 24/7 üzemre nincs igazolva, nem telepítési útmutató.

[Részletes állapot](docs/status.md) · [Tápellátási kutatás](docs/power-research.hu.md)

## Licenc és köszönet

A saját szkriptek, mintakonfigurációk és CAD az AGPL-3.0 licenc alatt kerülnek közlésre. Az upstream Tile Screen és Tessera önálló AGPL-3.0 projektek, saját szerzőkkel. Az eredeti és módosított APK-kat jelenleg nem terjesztjük. A projekt független a Samsung, Home Assistant, ESPHome és Autodesk gyártóktól/projektektől.

A hozzájárulásokat, illesztési tapasztalatokat és reprodukálható hibajelentéseket szívesen fogadjuk. Napló feltöltése előtt lásd: [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md).
