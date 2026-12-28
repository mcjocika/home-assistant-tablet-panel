# Tápellátás és az akkumulátor nélküli prototípus fényképes dokumentációja

[English](power-build.md) · [Kutatási eredmények](../docs/power-research.hu.md)

**A normál JEDI telepítéshez nem szükséges az akkumulátor eltávolítása.** A cellák nélküli referencia prototípus időnként teljesen leáll, ezért nem tekinthető igazoltan biztonságos, reprodukálható 24/7 bekötésnek. A gyári BMS megtartása önmagában nem igazolja a védelem működését. Rajz: prototípus-topológia; kivitelezési minősítés: nincs.

![Funkcionális tápellátási rajz](../docs/images/build/power-topology.hu.svg)

## 1. Alkatrészek és fényképek (2026-12-26)

| Alkatrész | Megfigyelés |
|---|---|
| Gyári akkucsomag | Hatvezetékes csatlakozó (két piros, két kék, két fekete a fotón látható tájolás szerint), középső védőpanel |
| DC–DC | SCT2650 IC-s modul, HW-636B V0.0.5. A felirat: 6–60 V bemenet, 3,3–40 V kimenet, MAX 5 A; ez nem garancia a tényleges tartós terhelhetőségre. [IC adatlap](https://www.silicontent.com/uploads/20251127/caadbd233ed48dd936b59db1f54b0050.pdf) |
| Referencia kimenet | 4,05 V prototípus-beállítás; nem univerzális biztonsági határérték. |
| Ébresztőgomb | B1− pont és a csatlakozó 6. fekete vezetéke közötti nyomógomb. Ez a védelmi kapcsolást is áthidalhatja; alkalmazhatósága és hibaviselkedése ellenőrizetlen. |
| Bemeneti táp | A korábbi kaputelefon-táp üresjárási mérése 23,6 V DC, de terhelhetősége, leválasztása és a végleges betáp nincs igazoltan dokumentálva. Ne terheld tovább a kaputelefon-tápot ellenőrzés nélkül. |

![SCT2650-es referencia DC–DC modul elölnézet](../docs/images/build/buck-front.webp)
![A modul hátoldali feliratai](../docs/images/build/buck-back.webp)

A gyári akkucsomag csatlakozója és középső védőpanelje:

![Gyári akkucsomag](../docs/images/build/battery-pack-connector.webp)
![Alaplapi GT-P5220 csatlakozó](../docs/images/build/motherboard-connector.webp)
![A tulajdonos által már eltávolított cellák után megmaradt védőpanel](../docs/images/build/retained-bms.webp)

## 2. Munkasorrend — reprodukálható normál (USB-tápos) panel

1. Az ép akkumulátoros tablet szoftverét és működését munkapadon ellenőrizd; lásd [firmware](../docs/firmware.hu.md) és [setup](../docs/setup.hu.md).
2. Hibás vagy púpos akkucsomagot ne tölts és ne bonts meg. A teljes akkucsomag kiemelése a készülékből szervizfeladat; kapcsolj ki, húzd ki a töltőt, és kövesd a [Tab 3 10.1 akkucsomagcsere-útmutatót](https://www.ifixit.com/Guide/Samsung%2BGalaxy%2BTab%2B3%2B10.1%2BBattery%2BReplacement/76459) a modellre egyezés ellenőrzése után. Ne vágd, szúrd át, melegítsd vagy rövidre zárd a cellákat; leadás engedélyezett gyűjtőhelyen.
3. A normál megoldásnál megfelelő gyári akkumulátor és támogatott 5 V USB-töltő a tápellátás. Ne vezess 5 V USB-t a cellacsatlakozóra. A gyári akku és töltő állapotát ellenőrizd, biztosíts szellőzést.
4. A [3D-keretet](README.hu.md) próbáld fel a tablet és USB-kábel méretéhez, biztosíts stabil fali rögzítést és tehermentesítést. Először asztalon próbáld ki az indítást és működést, majd szereld fel.

## 3. Megfigyelt cellamentes prototípus (nem jóváhagyott kivitelezési recept)

Prototípus: cellák eltávolítva, gyári BMS megtartva. DC–DC kimenet: B1− / B1+ pontpár. Ébresztőgomb: B1− és 6. fekete vezeték. Kész vezetékezés fényképes ellenőrzése és kék vezetékek funkciója: függőben.

A cellák szétválasztása, a védőpanel átalakítása, az ébresztőgomb alkalmazása és a fali tápegység bekötése csak az adott panel kapcsolásának, polaritásának, NTC/felügyeletének és hibamódjainak ellenőrzése után történhet, megfelelő szakértelemmel. A nyomógomb BMS-védelmet áthidaló működése miatt nem ajánlható tartós áthidalás vagy automatikus ébresztés. A kapcsolási pontok nem univerzálisak. További feltétel: igazolt, megfelelően méretezett tápegység, független túláram- és hővédelem, érintésvédelem, terhelési/tranziens mérés, hibabiztos táplekapcsolás és helyreállítás; csak ezekkel válhat reprodukálhatóvá a kísérlet.

## 4. A 2026-12-28-i Battery Guard próba

A 300 másodperces diagnosztikai próba 263 mintát rögzített. A kernel kapacitása 67%-ról 66%-ra csökkent, miközben az Androidnak 100%-os tesztértéket adtunk. A feszültség 3,954–4,044 V, a jelzett hőmérséklet 30,7–33,0 °C, az állapot Good volt. A teszt végén a valódi Android-frissítések helyreálltak. 0%-os és tranziens vizsgálat: függőben. A teszt a BatteryService hőmérséklet-frissítését is ideiglenesen felfüggeszti, ezért nem adjuk ki állandó megoldásként.
