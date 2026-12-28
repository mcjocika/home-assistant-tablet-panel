# Home Assistant Tablet Panel

[🇬🇧 English](README.en.md) · [Kétnyelvű főoldal](README.md)

## 1. Az ötlet

Miért ne kaphatna új életet egy régi Android tablet? A cél egy falra szerelhető, teljes képernyős, érintésre optimalizált okosotthon-vezérlő, amely a Home Assistant funkcióit egyetlen helyen teszi elérhetővé.

## 2. A koncepció

Nagy kezelőgombok, óra, időjárás, termosztát, világítás, energia, zene, rádió és hét kamera gyors elérése. A régi hardver terhelésének csökkentésére egyszerre legfeljebb két kamerakép frissül rendszeresen.

![Rendszerkoncepció](docs/images/architecture.hu.svg)

## 3. A tablet előkészítése

A referencia egy Samsung Galaxy Tab 3 10.1 LTE (GT-P5220), 32 bites x86 processzorral. A LineageOS 14.1 (Android 7.1.1) rendszerrel új feladatot kapott. A nehézkes böngészős megoldások helyett natív panelkliensre tértünk át.

[Firmware és telepítés](docs/firmware.hu.md)

## 4. A kezelőfelület fejlesztése

A Tile Screen 0.30.1 alapú kliens és a Tessera Manager 0.4.133 kapcsolja össze a tabletet a Home Assistant OS rendszerrel. A felület külön oldalakon jeleníti meg a kamerákat, világítást, energiát és médiát.

- [Telepítés és párosítás](docs/setup.hu.md)
- [Magyar mintaprofil](layouts/panel-example.hu.layout.json)
- [Alkalmazás részletei](docs/app-build.hu.md)
- [Média](home-assistant/README.hu.md)

## 5. A fali keret megtervezése

A saját, két részből álló, 3D nyomtatható tartó a tablet falra szerelését és a kábelek elvezetését szolgálja. A korábbi V2 prototípus után elkészült a szerkeszthető V2.5 Fusion-forrás.

![Korábbi V2 keret látványterve](docs/images/frame-v2-preview.png)

- [Keret dokumentációja](hardware/README.hu.md)
- [V2.5 Fusion 360 ZIP](hardware/Galaxy_Tab3_GT_P5220_V25_Fusion360.zip)
- [Korábbi V2 STL/STEP](hardware/legacy-v2/Galaxy_Tab3_V2_CN1509.zip)

## 6. Tápellátás és akkumulátorfelügyelet

A normál megoldás ép akkumulátort és támogatott USB-töltőt használ. A referenciaprojektben külön cellamentes prototípus és folyamatos akkumulátorfelügyelet is készült. Az automatikus szolgáltatás újraindítás után működött; a hosszú távú teszt folyamatban van. A cellamentes megoldás tartós biztonsága még nem igazolt.

![Referencia DC–DC modul](docs/images/build/buck-front.webp)

- [Fényképes tápellátási dokumentáció](hardware/power-build.hu.md)
- [Mérési eredmények](docs/power-research.hu.md)
- [Folyamatos szolgáltatás](tools/experimental/service.hu.md)
- [ADB diagnosztika](tools/README.hu.md)

## 7. Üzemeltetési tapasztalatok

A tablet indításához szükség lehet a külső tápellátás teljes megszakítására, majd visszakapcsolására és kézi bekapcsolásra. Hozzáférhető tápkapcsoló ajánlott. Áramszünet után várhatóan elegendő a kézi indítás, de ezt még nem igazoltuk.

[Projektállapot](docs/status.hu.md) · [Közreműködés](CONTRIBUTING.hu.md) · [Biztonság](SECURITY.hu.md) · [Licenc](LICENSE.hu.md)

## Licenc és köszönet

A saját szkriptek, mintakonfigurációk és CAD az AGPL-3.0 licenc alatt kerülnek közlésre. A Tile Screen és a Tessera önálló AGPL-3.0 licencű projektek, saját szerzőkkel. Az eredeti és módosított APK-kat jelenleg nem terjesztjük. A módosított APK közzététele a hozzá tartozó forráskód ellenőrzése után történhet. A projekt független a Samsung, Home Assistant, ESPHome és Autodesk gyártóktól/projektektől.

A hozzájárulásokat, illesztési tapasztalatokat és reprodukálható hibajelentéseket szívesen fogadjuk. Napló feltöltése előtt lásd: [Közreműködés](CONTRIBUTING.hu.md), [Biztonság](SECURITY.hu.md).

## 8. A végeredmény

Egy régi tabletből működő, falra szerelt Home Assistant kezelőpanel lett. A natív kezelőfelület, a kamerák és az okosotthon vezérlése egyetlen eszközön érhető el. A hosszú távú üzemi teszt jelenleg is folyamatban van.

![A valódi felszerelt panel](docs/images/build/mounted-panel-redacted.webp)

