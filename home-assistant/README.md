# Opcionális médiacsomagok / Optional media packages

[Magyar](#magyar) · [English](#english)

## Magyar

| Fájl | Funkció |
|---|---|
| [panel_zene.yaml.example](panel_zene.yaml.example) | Univerzális médialejátszó; cseréld a `media_player.example_tablet` entitást. |
| [panel_media_lista.yaml.example](panel_media_lista.yaml.example) | Média-választó; a DLNA szerver, kategóriák és zeneszámok azonosítói rendszerfüggők. |

Mindkét csomag opcionális. Ha nem használod, a kijelzőprofil `media_player.panel_zene` és `input_select.panel_media_valaszto` csempéit cseréld saját médialejátszóra. Mentsd a HA konfigurációját, másold a testreszabott csomagot `.example` kiterjesztés nélkül a packages mappába, ellenőrizd a konfigurációt, majd töltsd újra. Ne írd felül a meglévő csomagot. Ellenőrzési állapot: YAML szintaxis ellenőrzött; tiszta HA példányon nem tesztelt.

## English

| File | Function |
|---|---|
| [panel_zene.yaml.example](panel_zene.yaml.example) | Universal media player; replace `media_player.example_tablet`. |
| [panel_media_lista.yaml.example](panel_media_lista.yaml.example) | Media selector; DLNA server, category and track IDs are installation-specific. |

Both packages are optional. If omitted, replace layout tiles referencing `media_player.panel_zene` and `input_select.panel_media_valaszto` with your own media player. Back up HA configuration, copy the customized package into the packages folder without `.example`, validate and reload. Do not overwrite an existing package. Validation: YAML syntax checked; not tested on a clean HA instance.
