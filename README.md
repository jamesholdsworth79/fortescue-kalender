# Fortescue Kalender

![Specimen](documentation/specimen.png)

A condensed hand-lettered display face, traced from the day-wheel and date discs of a pre-1945 German perpetual desk calendar and completed with new drawings. Covers the Google Fonts **GF Latin Core** glyph set (347 glyphs), with kerning and mark positioning.

## Building

```
pip install -r requirements.txt
make build      # cd sources && gftools builder config.yaml
make test       # FontBakery, Google Fonts profile
```

Output: `fonts/ttf/FortescueKalender-Regular.ttf`.

## Sources

* `sources/FortescueKalender-Regular.ufo` is the editable source (open in Glyphs, FontLab, RoboFont or Fontra).
* `sources/tracing/` holds the scripts used to trace the original calendar photographs and generate the UFO, kept for provenance. They need the original photographs, which are not part of this repository.

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See [OFL.txt](OFL.txt).
