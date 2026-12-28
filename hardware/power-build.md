# Power and batteryless prototype photo documentation

[Magyar](power-build.hu.md) · [Research](../docs/power-research.md)

**Normal JEDI installation does not require battery removal.** The batteryless reference prototype sometimes shuts down completely and is not a validated, reproducible 24/7 power design. Keeping the original battery protection board alone does not demonstrate effective protection. The diagram records the owner's reported prototype topology, not approval to construct it.

![Functional power topology](../docs/images/build/power-topology.svg)

## 1. Components and actual photos (2026-12-26)

| Part | Observation |
|---|---|
| Original battery pack | Six-wire connector (two red, two blue, two black in the pictured orientation) and central protection board |
| DC–DC | Owner used an SCT2650-based module; pictured board reads HW-636B V0.0.5, 6–60 V input, 3.3–40 V output, MAX 5 A. The marking does not establish continuous board-level ratings. [IC datasheet](https://www.silicontent.com/uploads/20251127/caadbd233ed48dd936b59db1f54b0050.pdf) |
| Reference output | Owner reported 4.05 V setting, not a universal tablet supply voltage or safety limit |
| Wake button | Owner reported a momentary button between B1− and the sixth black connector wire. This may bridge a protection switching path; its behavior and suitability are unverified. |
| Input supply | A prior intercom supply measured 23.6 V DC unloaded; capacity, isolation and actual final source have not been independently documented. Do not load an intercom supply without verification. |

![Referenced DC–DC module front](../docs/images/build/buck-front.webp)
![Board markings on reverse](../docs/images/build/buck-back.webp)

![Original battery pack connector](../docs/images/build/battery-pack-connector.webp)
![GT-P5220 motherboard connector](../docs/images/build/motherboard-connector.webp)
![Retained protection board after the owner removed cells](../docs/images/build/retained-bms.webp)

## 2. Reproducible normal installation sequence (USB-powered)

1. On a workbench with an intact battery, verify software and function: [firmware](../docs/firmware.md) and [setup](../docs/setup.md).
2. Do not charge or dismantle a damaged or swollen pack. Removing the complete battery pack from the tablet is repair work: power off, unplug, and follow the [Tab 3 10.1 battery replacement guide](https://www.ifixit.com/Guide/Samsung%2BGalaxy%2BTab%2B3%2B10.1%2BBattery%2BReplacement/76459) after checking applicability to your exact model. Do not cut, puncture, heat or short cells; use an authorized recycling facility.
3. For the normal solution use a suitable intact original battery and supported 5 V USB charger. Never apply USB 5 V directly to the battery cell connection. Check battery/charger condition and ventilation.
4. Fit-check the [3D enclosure](README.md), cable clearance, mounting and strain relief. Bench-test startup and normal operation before wall mounting.

## 3. Observed batteryless prototype (not an approved wiring recipe)

The owner removed the cells and retained the original protection module. They confirmed the DC–DC output at the B1− / B1+ pair (negative and positive as labeled), and a wake button between B1− and the sixth black connector wire. The pictures show the original connector and separate protection board; **the completed wiring has not been independently photographed/verified**. The diagram records the owner's account. The two blue wires and complete pinout have not been confirmed; no instructions are given for them.

Separating cells, altering the protection module, installing a wake button and wiring the wall supply require verification of the exact circuit, polarity, temperature sensing, and fault behavior by a competent practitioner. The button may bypass the BMS protection path; continuous bridging or automatic wake is not recommended. These connection points are not universal. A rated supply, independent overcurrent and thermal protection, suitable insulation/enclosure, load and transient testing, fault-safe shutdown and recovery validation are required before the experimental build can be called reproducible.

## 4. Battery Guard trial on 2026-12-28

The 300-second supervised diagnostic recorded 263 samples. Kernel capacity dropped from 67% to 66% while Android was given a simulated 100% reading. Sampled voltage was 3.954–4.044 V, indicated temperature 30.7–33.0 °C, health Good. Real Android updates were restored on completion. Operation at 0% and long-term stability have not been demonstrated, and sampled voltage cannot rule out brief transient dips. The test also temporarily freezes BatteryService temperature updates, so it is not distributed as an unattended solution.
