# Home Assistant Tablet Panel

**[🇭🇺 Magyar útmutató](README.hu.md) · [🇬🇧 English guide](README.en.md)**


<img width="1586" height="992" alt="jedi-panel-concept" src="https://github.com/user-attachments/assets/2b8760b0-bcac-4559-ab76-aabfb3bd0781" />

## 1. Az ötlet / The idea

Miért ne kaphatna új életet egy régi Android tablet? A cél egy falra szerelhető, teljes képernyős, érintésre optimalizált okosotthon-vezérlő, amely a Home Assistant funkcióit egyetlen helyen teszi elérhetővé.

Why not give an old Android tablet a second life? The goal is a wall-mounted, full-screen, touch-first controller that brings Home Assistant functions together in one place.

## 2. A koncepció / The concept

Nagy kezelőgombok, óra, időjárás, termosztát, világítás, energia, zene, rádió és hét kamera gyors elérése. A régi hardver terhelésének csökkentésére egyszerre legfeljebb két kamerakép frissül rendszeresen.

Large controls, clock, weather, climate, lighting, energy, music, radio and quick access to seven cameras. To reduce the load on older hardware, at most two camera images refresh periodically at once.

![Rendszerkoncepció / System architecture](docs/images/architecture.svg)

## 3. A tablet előkészítése / Preparing the tablet

A referencia egy Samsung Galaxy Tab 3 10.1 LTE (GT-P5220), 32 bites x86 processzorral. A LineageOS 14.1 (Android 7.1.1) rendszerrel új feladatot kapott. A nehézkes böngészős megoldások helyett natív panelkliensre tértünk át.

The reference device is a Samsung Galaxy Tab 3 10.1 LTE (GT-P5220) with a 32-bit x86 processor. LineageOS 14.1 (Android 7.1.1) gave it a new purpose. A native panel client replaced the resource-heavy browser approach.

**[Firmware és telepítés](docs/firmware.hu.md) · [Firmware and installation](docs/firmware.md)**

## 4. A kezelőfelület fejlesztése / Developing the interface

A Tile Screen 0.30.1 alapú kliens és a Tessera Manager 0.4.133 kapcsolja össze a tabletet a Home Assistant OS rendszerrel. A felület külön oldalakon jeleníti meg a kamerákat, világítást, energiát és médiát.

The Tile Screen 0.30.1-based client and Tessera Manager 0.4.133 connect the tablet to Home Assistant OS. Dedicated pages provide access to cameras, lighting, energy and media.

- [Telepítés és párosítás](docs/setup.hu.md) · [Installation and pairing](docs/setup.md)
- [Magyar mintaprofil](layouts/panel-example.hu.layout.json) · [English example layout](layouts/panel-example.en.layout.json)
- [Alkalmazás részletei / Application details](docs/app-build.md)
- [Média / Media](home-assistant/README.md)

## 5. A fali keret megtervezése / Designing the wall enclosure

A saját, két részből álló, 3D nyomtatható tartó a tablet falra szerelését és a kábelek elvezetését szolgálja. A korábbi V2 prototípus után elkészült a szerkeszthető V2.5 Fusion-forrás.

The custom two-part, 3D-printable enclosure provides wall mounting and cable routing. The earlier V2 prototype was followed by the editable V2.5 Fusion source.

![Korábbi V2 keret látványterve / Earlier V2 enclosure concept](docs/images/frame-v2-preview.png)

- [Keret dokumentációja](hardware/README.hu.md) · [Enclosure documentation](hardware/README.md)
- [V2.5 Fusion 360 ZIP](hardware/Galaxy_Tab3_GT_P5220_V25_Fusion360.zip)
- [Korábbi V2 STL/STEP / Earlier V2 STL/STEP](hardware/legacy-v2/Galaxy_Tab3_V2_CN1509.zip)

## 6. Tápellátás és akkumulátorfelügyelet / Power and battery monitoring

A normál megoldás ép akkumulátort és támogatott USB-töltőt használ. A referenciaprojektben külön cellamentes prototípus és folyamatos akkumulátorfelügyelet is készült. Az automatikus szolgáltatás újraindítás után működött; a hosszú távú teszt folyamatban van. A cellamentes megoldás tartós biztonsága még nem igazolt.

The standard installation uses an intact battery and supported USB charger. The reference project also explored a batteryless prototype and continuous battery monitoring. The automatic service worked after reboot; long-term testing is underway. Long-term safety of batteryless operation remains unverified.

![Referencia DC–DC modul / Reference DC–DC module](docs/images/build/buck-front.webp)

- [Fényképes tápellátási dokumentáció](hardware/power-build.hu.md) · [Illustrated power documentation](hardware/power-build.md)
- [Mérési eredmények](docs/power-research.hu.md) · [Measurement results](docs/power-research.md)
- [Folyamatos szolgáltatás](tools/experimental/service.hu.md) · [Continuous service](tools/experimental/service.md)
- [ADB diagnosztika / ADB diagnostics](tools/README.md)

## 7. Üzemeltetési tapasztalatok / Operating experience

A tablet indításához szükség lehet a külső tápellátás teljes megszakítására, majd visszakapcsolására és kézi bekapcsolásra. Hozzáférhető tápkapcsoló ajánlott. Áramszünet után várhatóan elegendő a kézi indítás, de ezt még nem igazoltuk.

Starting the tablet may require fully disconnecting and restoring external power, followed by manual power-on. An accessible power switch is recommended. Manual startup after a power outage is expected to suffice but has not yet been verified.

[Projektállapot / Project status](docs/status.md) · [Közreműködés / Contributing](CONTRIBUTING.md) · [Biztonság / Security](SECURITY.md) · [Licenc / License](LICENSE)

## 8. A végeredmény / The result

Egy régi tabletből működő, falra szerelt Home Assistant kezelőpanel lett. A natív kezelőfelület, a kamerák és az okosotthon vezérlése egyetlen eszközön érhető el. A hosszú távú üzemi teszt jelenleg is folyamatban van.

An old tablet has become a working wall-mounted Home Assistant control panel. The native interface, cameras and smart-home controls are available on a single device. Long-term testing is underway.

![A valódi felszerelt panel / Actual installed panel](docs/images/build/mounted-panel-redacted.webp)
