# Tápellátás – fényképes útmutató

[🇬🇧 English](power-build.md) · [Főoldal](../README.hu.md)

A normál telepítéshez ép akkumulátor és támogatott USB-töltő elegendő. Az alábbi képek a külön cellamentes referenciaprototípust dokumentálják. A tartós villamos biztonság és a teljes vezetékezés ellenőrzése még nem igazolt.

## 1. A tápellátás felépítése

![Funkcionális tápellátási rajz](../docs/images/build/power-topology.hu.svg)

## 2. A DC–DC modul

SCT2650, HW-636B V0.0.5. A referencia kimeneti beállítása 4,05 V; ez nem általános biztonsági határérték. A modul felirata nem igazolja a tartós terhelhetőséget.

![DC–DC modul elölnézete](../docs/images/build/buck-front.webp)

![DC–DC modul hátoldala és feliratai](../docs/images/build/buck-back.webp)

## 3. Akkucsomag és csatlakozók

A gyári akkucsomag hatvezetékes csatlakozója:

![Akkucsomag](../docs/images/build/battery-pack-connector.webp)

Az alaplapi csatlakozó:

![Alaplapi csatlakozó](../docs/images/build/motherboard-connector.webp)

A referenciában megtartott védőpanel:

![Védőpanel](../docs/images/build/retained-bms.webp)

A vezetékek színe önmagában nem igazolja a funkciót vagy polaritást. A védőpanel megtartása önmagában nem igazolja a védelmet. A BMS áthidalása nem ajánlott; a cellamentes kialakítás nem általános bekötési útmutató.

## 4. Munkasorrend — reprodukálható normál (USB-tápos) panel

1. Az ép akkumulátoros tablet szoftverét és működését munkapadon ellenőrizd; lásd [Firmware telepítése](../docs/firmware.hu.md) és [Rendszerbeállítás](../docs/setup.hu.md).
2. Hibás vagy púpos akkucsomagot ne tölts és ne bonts meg. A teljes akkucsomag kiemelése a készülékből szervizfeladat; kapcsolj ki, húzd ki a töltőt, és kövesd a [Tab 3 10.1 akkucsomagcsere-útmutatót](https://www.ifixit.com/Guide/Samsung%2BGalaxy%2BTab%2B3%2B10.1%2BBattery%2BReplacement/76459) a modellre egyezés ellenőrzése után. Ne vágd, szúrd át, melegítsd vagy rövidre zárd a cellákat; leadás engedélyezett gyűjtőhelyen.
3. A normál megoldásnál megfelelő gyári akkumulátor és támogatott 5 V USB-töltő a tápellátás. Ne vezess 5 V USB-t a cellacsatlakozóra. A gyári akku és töltő állapotát ellenőrizd, biztosíts szellőzést.
4. A [3D-keretet](README.hu.md) próbáld fel a tablet és USB-kábel méretéhez, biztosíts stabil fali rögzítést és tehermentesítést. Először asztalon próbáld ki az indítást és működést, majd szereld fel.

## 5. ADB – az élő adatok kiolvasása

USB-adatkábellel, engedélyezett hibakeresés mellett:

```cmd
adb devices
adb shell dumpsys battery
adb shell cat /sys/class/power_supply/battery/uevent
```

A töltöttség (`level`) százalék, a feszültség (`voltage`) mV, a hőmérséklet (`temperature`) tized °C. A kernel VOLTAGE_NOW értéke µV. A 100%-os kijelzés önmagában nem bizonyít megfelelő tápellátást.

## 6. Automatikus akkumulátorfelügyelet

[Telepítés, állapot és napló ellenőrzése](../tools/experimental/service.hu.md) · [Mérési eredmények](../docs/power-research.hu.md).

A referencia újraindítása sikeres volt, az automatikus szolgáltatás elindult. A hosszú távú próba folyamatban van.

## 7. A felszerelt rendszer

Indításhoz szükség lehet a külső táp teljes megszakítására, visszakapcsolására és kézi indításra. Hozzáférhető tápkapcsoló ajánlott; áramszünet utáni működés még nem igazolt.

![Felszerelt panel](../docs/images/build/mounted-panel-redacted.webp)
