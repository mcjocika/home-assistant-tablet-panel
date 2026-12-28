# GT-P5220 3D nyomtatható fali keret

[🇬🇧 English](README.md) · [Főoldal](../README.hu.md)

## 1. Tervezési koncepció

A cél egy kompakt, két részből álló fali tartó, hozzáférhető kezelőszervekkel, kamera- és kábelkivágással.

![Korábbi V2 keret CAD előnézete](../docs/images/frame-v2-preview.png)

*Korábbi V2 látványterv, nem a V2.5 geometria.*

## 2. Tervezési fájlok és méretek

- [V2.5 Fusion 360 csomag](Galaxy_Tab3_GT_P5220_V25_Fusion360.zip): szerkeszthető forrás és leírófájl.
- [V2.5 forrás](fusion-v2.5/Galaxy_Tab3_GT_P5220_V25.py): natív Fusion-vázlatok, kihúzások, átmeneti testek, kivágások és lekerekítések, nem importált hálómodell.
- [Korábbi V2 prototípuscsomag](legacy-v2/Galaxy_Tab3_V2_CN1509.zip): elő- és hátlap STL, STEP, Fusion összeállítási referencia, generátor, előnézet. **V2, nem V2.5**. A referenciaalkatrészek nem nyomtatandók; illesztésük nem garantált.

A cél a GT-P5220 (243,1 × 176,1 × 8 mm). A V2.5 külső mérete kb. 249,6 × 232,45 × 40 mm, a névleges kijelzőnyílás 224 × 144 mm további kamera- és gombkivágásokkal. Több méret becsült, nem gyári méretrajzból származik. A felszerelt prototípus használható, de az alsó rész merevsége és USB-kábel helye javítható. A ténylegesen felszerelt pontos revízió nincs dokumentáltan igazolva.

## 3. V2.5 nyomtatási fájlok elkészítése

1. Bontsd ki a V2.5 Fusion csomagot egy külön mappába. Autodesk Fusionben **Szkriptek és bővítmények (Scripts and Add-Ins)** (Shift+S), add hozzá a .py és .manifest fájlt tartalmazó mappát, futtasd a szkriptet.
2. Nézd át az elkészült natív elő- és hátlapot. Mentsd szerkeszthető Fusion-ként, a két nyomtatható alkatrészt külön exportáld STL/3MF vagy STEP formátumba. A tablet- és modulreferencia nem nyomtatandó.
3. Ellenőrizd ténylegesen a szeletelőben a méretet, tiltott területeket, peremet, támasztékot és tájolást. A Bambu Lab P1S névleges nyomtatási térfogata 256 × 256 × 256 mm. Ne kapcsold ki a tiltott területet. A kompakt kivitel 2 mm-es oldalfalait merevség szempontjából próbáld ki.
4. Ellenőrizd a tablet, gombok, kamera, csatlakozók, fali rögzítők és USB-kábel hajlítási ráhagyásának helyét fizikai próbadarabbal. Legyen megfelelő rögzítés, szellőzés és kábel-tehermentesítés. A tápegység önállóan is legyen biztonságos és hozzáférhető. A modell elektronikafészke nem minősített villamos ház.

**V2.5 fájlállapot:** Fusion-forrás elérhető; STL-export generálandó. A V2 STL/STEP külön revízió. A forrás újrafuttatását külön még nem ellenőriztük.

A valódi felszerelés fényképe és a külön akkumulátor nélküli kísérlet: [fényképes tápellátási dokumentáció](power-build.hu.md).

## 4. A felszerelt prototípus

![A felszerelt tablet](../docs/images/build/mounted-panel-redacted.webp)

A tartó használatban van. A pontos felszerelt revízió nem igazolt.
