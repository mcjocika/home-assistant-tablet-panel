# Optional media packages

[🇭🇺 Magyar](README.hu.md) · [Home](../README.en.md)

- [panel_zene.yaml.example](panel_zene.yaml.example): Universal media player; replace `media_player.example_tablet`.
- [panel_media_lista.yaml.example](panel_media_lista.yaml.example): Media selector; DLNA server, category and track IDs are installation-specific.

Both packages are optional. If omitted, replace layout tiles referencing `media_player.panel_zene` and `input_select.panel_media_valaszto` with your own media player. Back up HA configuration, copy the customized package into the packages folder without `.example`, validate and reload. Do not overwrite an existing package. Validation: YAML syntax checked; not tested on a clean HA instance.
