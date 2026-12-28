# Opcionális médiacsomagok

[🇬🇧 English](README.en.md) · [Főoldal](../README.hu.md)

- [panel_zene.yaml.example](panel_zene.yaml.example): Univerzális médialejátszó; cseréld a `media_player.example_tablet` entitást.
- [panel_media_lista.yaml.example](panel_media_lista.yaml.example): Média-választó; a DLNA szerver, kategóriák és zeneszámok azonosítói rendszerfüggők.

Mindkét csomag opcionális. Ha nem használod, a kijelzőprofil `media_player.panel_zene` és `input_select.panel_media_valaszto` csempéit cseréld saját médialejátszóra. Mentsd a HA konfigurációját, másold a testreszabott csomagot `.example` kiterjesztés nélkül a packages mappába, ellenőrizd a konfigurációt, majd töltsd újra. Ne írd felül a meglévő csomagot. Ellenőrzési állapot: YAML szintaxis ellenőrzött; tiszta HA példányon nem tesztelt.
