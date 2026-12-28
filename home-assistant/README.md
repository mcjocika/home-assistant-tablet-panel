# Optional media presets / Opcionális média csomagok

Sanitized versions of the JEDI universal media player and selector packages. They are **examples**, not automatically loadable or tested on a clean HA instance.

- `jedi_zene.yaml.example`: universal player bridge; replace every `media_player.example_tablet` with your own player.
- `jedi_media_lista.yaml.example`: media list helper, requires the bridge and a configured Radio Browser / DLNA source. Replace the sample DLNA server name **and category/track identifiers** with actual identifiers from your own media browser. Generic DLNA object IDs are server-dependent.
- The example layout references `media_player.jedi_zene` and `input_select.jedi_media_valaszto`. If you skip both optional packages, replace these tiles with your own normal media player.

Back up your Home Assistant configuration. Use the supported packages configuration from Home Assistant's documentation, copy a reviewed template to your packages folder without the .example extension, validate configuration and only then reload/restart. Do not overwrite an existing package.

Magyarul: a két fájl a JEDI médialejátszó és választó csomag általánosított mintája. Az `example_tablet` lejátszót, a DLNA szervert és az összes hozzá tartozó kategória/zeneszám azonosítóját a saját rendszered szerint cseréld. A csomagok használata opcionális; ellenőrzés és konfigurációmentés nélkül ne töltsd be. A mintát külön HA példányban még nem teszteltük.
