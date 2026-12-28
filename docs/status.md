# Status / Állapot

Last documented: 2026-12-28.

| Area / rész | Status / állapot |
|---|---|
| GT-P5220, LineageOS 14.1, JEDI native panel | Reference installation running / referencián működik |
| Exact JEDI source, APK, icon set | APK received, corresponding modified source pending; public binary held / APK megérkezett, módosított forrás hiányzik; nyilvános bináris vár |
| Public import example | Sanitized v04 derivative; JSON validated, not imported on test device / személytelenített minta, JSON ellenőrzött, import nem tesztelt |
| Wall enclosure | Installed reference holder; latest saved CAD V2.5 not independently reprinted / referencia felszerelve, V2.5 külön újranyomtatása nem igazolt |
| V2 legacy STL/STEP | Historical prototype archive / korábbi prototípus |
| Batteryless operation | Research only; unresolved intermittent hard shutdown / kísérlet, megoldatlan teljes leállás |
| ADB tools | Read-only scripts; device-specific support may differ / csak olvasó, eszközfüggő |

## Next / Következő

- Recover the exact modified Tile Screen tree and its version/commit from DEV; review own changes and upstream AGPL obligations before publishing.
- Export V2.5 STL and STEP from Fusion, fit-check and confirm the installed revision.
- Verify public English/Hungarian template import and each placeholder mapping on a clean test Home Assistant instance.
- Publish power-management changes only after the safety and recovery gates in the research note pass.

## 2026-12-28 update

- Actual reference build photos, owner-confirmed prototype power topology, model-specific community ROM/recovery sources and HA OS onboarding documented. No approved batteryless wiring recipe or verified clean install yet.
- Battery Guard 300-second supervised test: 263 samples, 67% to 66% kernel SOC; Android test override restored. Not a 0%-survival or 24/7 test.
- APK manifest package `app.tilescreen`, version `0.30.1-jedi.2`; see [app-build](app-build.md). Public redistribution waits for exact corresponding source.
