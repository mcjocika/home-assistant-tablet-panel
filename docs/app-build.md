# JEDI APK / JEDI alkalmazás

The original developer supplied `JEDI-Home-Panel-0.2-dev.apk`. The archive and manifest were inspected on 2026-12-28; the APK is not currently distributed here. / A fejlesztő átadta a fájlt, az archívum és a manifest ellenőrizve; a binárist egyelőre nem terjesztjük nyilvánosan.

| Field / mező | Value / érték |
|---|---|
| Filename | `JEDI-Home-Panel-0.2-dev.apk` |
| Manifest package | `app.tilescreen` |
| Manifest version | `0.30.1-jedi.2` |
| Display name | JEDI Home Panel |
| Size | 1,426,981 bytes |
| SHA-256 | `315bbc0df8c7e607ee6b2934c4496da694fa1596a43eea6cab3569df560b63c1` |
| Archive test | Passed / sikeres ZIP CRC |

The filename's `0.2-dev` is not the manifest version. A limited scan found no JWT or common private IPv4 literals in the DEX or bundled translation JSON; this is not a full security or signature verification. Camera, microphone, location and other permissions occur in the manifest. Review permissions before installing.

The modified client is based on [Tile Screen](https://github.com/tek79/tilescreen), licensed AGPL-3.0. We must obtain the exact corresponding modified source, assets, build instructions and license notices before public binary redistribution (AGPL section 6). The original development directory is not available in this repository yet. Do not treat upstream source alone as the corresponding source of the modified APK. Until then use the upstream [releases](https://github.com/tek79/tilescreen/releases) or build instructions and expect visual differences. / A módosított APK közzétételéhez szükség van a hozzá tartozó pontos forrásra, buildleírásra és licencinformációkra; addig az upstream kiadások használhatók, a külső megjelenés eltérhet.

Once an audited APK is available from the correct developer, use `adb install -r <apk-file>` over USB or Android's local package installer. Back up layout/settings first. If signing keys differ, do not uninstall or overwrite automatically; resolve signature compatibility and preserve data. Choose Tile Screen as Home launcher only after confirming that the ordinary launcher remains recoverable. The reference custom APK is already known to run on the reference tablet; the supplied file was not independently installed for this documentation update.
