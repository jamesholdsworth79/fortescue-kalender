import ufoLib2, sys
REPO_URL=sys.argv[1] if len(sys.argv)>1 else "https://github.com/jamesholdsworth79/fortescue-kalender"
ufo=ufoLib2.Font.open('font/FortescueKalender-Regular.ufo')
i=ufo.info
i.familyName="Fortescue Kalender"; i.styleName="Regular"; i.styleMapFamilyName="Fortescue Kalender"; i.styleMapStyleName="regular"
i.versionMajor=1; i.versionMinor=200
i.unitsPerEm=1000; i.xHeight=446; i.capHeight=700; i.ascender=700; i.descender=-300
i.copyright=f"Copyright 2026 The Fortescue Kalender Project Authors ({REPO_URL})"
i.openTypeNameLicense="This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org"
i.openTypeNameLicenseURL="https://openfontlicense.org"
i.openTypeNameDesigner="James Holdsworth"; i.openTypeNameDesignerURL=REPO_URL; i.openTypeNameManufacturer="James Holdsworth"; i.openTypeNameManufacturerURL=REPO_URL
i.openTypeNameDescription="A condensed hand-lettered display face traced from the day-wheel of a German perpetual desk calendar (pre-1945), completed with new drawings."
i.openTypeOS2VendorID="NONE"; i.openTypeOS2Type=[]; i.openTypeOS2WeightClass=400; i.openTypeOS2WidthClass=5
i.openTypeOS2Selection=[7]
i.openTypeOS2TypoAscender=900; i.openTypeOS2TypoDescender=-300; i.openTypeOS2TypoLineGap=0
i.openTypeHheaAscender=900; i.openTypeHheaDescender=-300; i.openTypeHheaLineGap=0
i.openTypeOS2WinAscent=900; i.openTypeOS2WinDescent=300
i.postscriptUnderlinePosition=-150; i.postscriptUnderlineThickness=50
i.postscriptFontName="FortescueKalender-Regular"; i.openTypeNamePreferredFamilyName=None
TOPM=' '.join(n for n in ufo.keys() if n.endswith('comb') and n not in ('cedillacomb','ogonekcomb','commaaccentcomb'))
ufo.features.text=('languagesystem DFLT dflt;\nlanguagesystem latn dflt;\n\n'
 f'@TopMarks = [{TOPM}];\n'
 'lookup DOTLESS { sub i by idotless; sub j by jdotless; sub iogonek by iogonek.dotless; } DOTLESS;\n'
 'feature ccmp {\n  lookupflag UseMarkFilteringSet @TopMarks;\n  sub [i j iogonek]\' lookup DOTLESS @TopMarks;\n} ccmp;\n')
ufo.lib['public.openTypeMeta']={'dlng':['Latn'],'slng':['Latn']}
ufo.save(); print('info set')
