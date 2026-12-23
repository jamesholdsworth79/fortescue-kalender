build:
	cd sources && gftools builder config.yaml
test: build
	fontbakery check-googlefonts -l WARN fonts/ttf/*.ttf --ghmarkdown documentation/fontbakery-report.md
.PHONY: build test
