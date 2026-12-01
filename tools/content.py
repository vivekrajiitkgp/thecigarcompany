# Detail content for the cards on the home page. Edit text here, then run build.py.
# Style rule: no dashes used as punctuation (commas, colons and semicolons only).

B = "assets/img/brands/"

# slug -> (image path, tile theme, fit, object-position)
# theme: paper (white tile), navy, dark, red;  fit: contain, cover, logo (contain with padding)
ART = {
  "king-edward":           (B + "king-edward.jpg", "paper", "cover", "18% 50%"),
  "blackstone":            (B + "blackstone.jpg", "dark", "cover", "50% 50%"),
  "vasco-da-gama":         (B + "vasco-da-gama.jpg", "paper", "contain", "50% 50%"),
  "montosa":               (B + "montosa.jpg", "paper", "cover", "50% 30%"),
  "buena-vista-incognito": (B + "buena-vista-incognito.png", "navy", "logo", "50% 50%"),
  "carlos-andre-airborne": (B + "carlos-andre-airborne.jpg", "red", "cover", "50% 55%"),
  "oliva":                 (B + "oliva.jpg", "dark", "cover", "50% 18%"),
  "arnold-andre":          (B + "arnold-andre.png", "navy", "logo", "50% 50%"),
  "les-fines-lames":       ("assets/img/les-fines-lames.png", "paper", "logo", "50% 50%"),
  "cedar-and-calf":        ("assets/img/cedar-and-calf.jpg", "dark", "cover", "50% 50%"),
}
# monogram shown when a brand has no artwork yet (drop <slug>.png into assets/img/brands/ to replace it)
MONO = {
  "swisher": "S", "j-cortes": "JC", "imperial-brands": "IB",
  "swisher-sweets": "SS", "handelsgold": "H", "rizla": "R",
  "artista": "A", "barreda": "B",
}
# extra pictures shown in the dialog: (path, alt)
GALLERY = {
  "king-edward": [(B + "king-edward.jpg", "King Edward Imperial and Imperial Chocolate packs")],
  "blackstone": [(B + "blackstone.jpg", "BlackStone Cherry, Vanilla and Wine tip cigarillo packs")],
  "vasco-da-gama": [
    (B + "vasco-da-gama.jpg", "Vasco da Gama Tubos Especiales box"),
    (B + "vasco-da-gama-maduro.jpg", "Vasco da Gama Corona No. 2 Maduro box"),
    (B + "vasco-da-gama-capa-de-oro.jpg", "Vasco da Gama Corona No. 2 Capa de Oro box"),
  ],
  "montosa": [
    (B + "montosa.jpg", "Montosa boxes with a cigar"),
    (B + "montosa-maduro.jpg", "Montosa Maduro boxes with a cigar"),
  ],
  "buena-vista-incognito": [(B + "buena-vista-incognito.png", "Tabaco Incognito emblem")],
  "carlos-andre-airborne": [(B + "carlos-andre-airborne.jpg", "Carlos André Airborne red magnet-sealed case with a cigar")],
  "oliva": [
    (B + "oliva.jpg", "Oliva Serie O tin"),
    (B + "oliva-serie-v-box.jpg", "Oliva Serie V Melanio Maduro wooden box"),
    (B + "nub.jpg", "Nub Maduro pack"),
  ],
  "arnold-andre": [(B + "arnold-andre.png", "Arnold André logo")],
  "les-fines-lames": [("assets/img/les-fines-lames.png", "Les Fines Lames logo")],
  "cedar-and-calf": [("assets/img/cedar-and-calf.jpg", "Cedar and Calf logo")],
}

CATS = {"machine": "Machine made cigars", "handrolled": "Premium handrolled", "ryo": "Roll your own"}

# ---------------------------------------------------------------- partners
# slug, country, name, brands line, kicker, paragraphs, facts, brand slugs
PARTNERS = [
  dict(slug="swisher", country="USA", name="Swisher",
       brands="King Edward, BlackStone, Swisher Sweets",
       paras=[
         "Swisher is one of the oldest names in American cigars. Its story starts in 1861 in Newark, Ohio, and the company has been based in Jacksonville, Florida since 1924.",
         "King Edward, introduced in the early 20th century, became the best selling cigar in the world by the early 1940s, and Swisher Sweets, launched in 1958, went on to become one of the best known cigar brands in the United States.",
         "Through Swisher we bring machine made cigars and cigarillos with a long track record to Indian trade customers.",
       ],
       facts=[("Founded", "1861, Newark, Ohio"), ("Headquarters", "Jacksonville, Florida, USA"),
              ("Specialty", "Machine made cigars and cigarillos")],
       links=["king-edward", "blackstone", "swisher-sweets"]),
  dict(slug="arnold-andre", country="Germany", name="Arnold André GmbH",
       brands="Handelsgold, Vasco da Gama, Montosa, Buena Vista Incognito, Carlos André Airborne",
       paras=[
         "Arnold André is a German family company, now in its seventh generation. It was founded in 1817 and today has its home in Bünde, the heart of the German cigar industry.",
         "The company covers the full range, from machine made cigars made in Bünde to premium handrolled longfillers made at its own factory in the Dominican Republic, near Santiago de los Caballeros.",
         "Five Arnold André brands are part of our portfolio, each with its own character.",
       ],
       facts=[("Founded", "1817"), ("Headquarters", "Bünde, Germany"),
              ("Own factory", "Dominican Republic"), ("Ownership", "Family company, seventh generation")],
       links=["handelsgold", "vasco-da-gama", "montosa", "buena-vista-incognito", "carlos-andre-airborne"]),
  dict(slug="j-cortes", country="Belgium", name="J. Cortès Cigars NV",
       brands="Oliva",
       paras=[
         "J. Cortès is a Belgian family business founded in 1926 and based in Zwevegem, West Flanders. It is a long established maker of machine made cigars and cigarillos.",
         "In 2016 J. Cortès acquired Oliva Cigar Co., the Nicaraguan maker of premium handrolled cigars, and today the group operates under the name Vandermarliere Cigar Family, with production in Belgium, Nicaragua, the Dominican Republic and Sri Lanka.",
         "From this group we bring Oliva, including the Nub range, to India.",
       ],
       facts=[("Founded", "1926"), ("Headquarters", "Zwevegem, Belgium"),
              ("Premium cigars", "Oliva Cigar Co., Nicaragua (since 2016)"), ("Ownership", "Family company")],
       links=["oliva"]),
  dict(slug="imperial-brands", country="Belgium", name="Imperial Brands",
       brands="RIZLA",
       paras=[
         "Imperial Brands is an international tobacco company, listed on the London Stock Exchange with its group headquarters in Bristol, United Kingdom.",
         "Its portfolio includes RIZLA, the rolling paper brand with French roots that has belonged to Imperial since 1997. RIZLA papers for the world market are produced at a factory in Belgium.",
         "Through Imperial we offer RIZLA papers for roll your own smokers.",
       ],
       facts=[("Group headquarters", "Bristol, United Kingdom"), ("RIZLA owned since", "1997"),
              ("RIZLA papers made in", "Belgium")],
       links=["rizla"]),
]

# ---------------------------------------------------------------- brands
# Specs tables: dict(caption, head=[...], rows=[[...]])
BRANDS = [
  dict(slug="king-edward", cat="machine", name="King Edward", maker="Swisher, USA", maker_slug="swisher", origin="",
       desc="Cigars that have stood the test of time, smooth in the draw and slow burning.",
       chips=["Imperial", "Imperial Chocolate"],
       paras=[
         "Only cigars that have stood the test of time can consider themselves royalty. King Edward has been a favourite for generations: subtle in body, smooth in taste and slow burning.",
         "Introduced by Swisher in the early 20th century, King Edward was the best selling cigar in the world by the early 1940s.",
       ],
       facts=[("Maker", "Swisher, USA"), ("Category", "Machine made cigars"), ("Range", "Imperial, Imperial Chocolate")],
       specs=[]),
  dict(slug="blackstone", cat="machine", name="BlackStone", maker="Swisher, USA", maker_slug="swisher", origin="",
       desc="Tip cigarillos made with 100 percent pipe tobacco, with an easy and flavourful draw.",
       chips=["Cherry", "Vanilla", "Wine"],
       paras=[
         "BlackStone tip cigarillos are made with 100 percent pipe tobacco. They give an easy draw and echo the vintage pipe experience, without the mess.",
         "The blends reflect the finer things in life, with inviting aromas and balanced tastes for a smooth smoke that always satisfies.",
       ],
       facts=[("Maker", "Swisher, USA"), ("Format", "Tip cigarillos"), ("Tobacco", "100 percent pipe tobacco"),
              ("Flavours", "Cherry, Vanilla, Wine")],
       specs=[]),
  dict(slug="swisher-sweets", cat="machine", name="Swisher Sweets", maker="Swisher, USA", maker_slug="swisher", origin="",
       desc="Machine made cigars from our partner Swisher.", chips=[],
       paras=[
         "Swisher Sweets was introduced in 1958 and has become one of the best known cigar brands in the United States, with a wide range of machine made cigars and cigarillos.",
         "Please ask us which formats and flavours are available for the Indian market.",
       ],
       facts=[("Maker", "Swisher, USA"), ("Category", "Machine made cigars"), ("Introduced", "1958")],
       specs=[]),
  dict(slug="handelsgold", cat="machine", name="Handelsgold", maker="Arnold André GmbH, Germany", maker_slug="arnold-andre", origin="",
       desc="Machine made cigars from Arnold André.", chips=[],
       paras=[
         "Handelsgold is one of the flagship machine made brands of Arnold André, the family company in Bünde, Germany.",
         "Please ask us for the formats currently available for the Indian market.",
       ],
       facts=[("Maker", "Arnold André GmbH, Germany"), ("Category", "Machine made cigars")],
       specs=[]),
  dict(slug="vasco-da-gama", cat="machine", name="Vasco da Gama", maker="Arnold André GmbH, Germany", maker_slug="arnold-andre", origin="",
       desc="A cigar for precious moments, made with tobaccos from Sumatra and Brazil. Every cigar comes in its own cedar sleeve.",
       chips=["Corona No. 2 Maduro", "Corona No. 2 Capa de Oro", "Tubos Especiales No. 316"],
       paras=[
         "A Vasco da Gama is a cigar for the precious moments in life. It is like a small adventure, a journey of discovery, and a homage to one of the greatest seafarers in history.",
         "Only the best tobaccos from Sumatra and Brazil are used. Wrapped in perfect leaves from these growing areas, the noble filler blend unfolds a full bodied taste. Every single cigar is wrapped in a cedar sleeve.",
       ],
       facts=[("Maker", "Arnold André GmbH, Germany"), ("Category", "Machine made cigars"),
              ("Tobaccos", "Sumatra and Brazil"), ("Presentation", "Individual cedar sleeve")],
       specs=[dict(caption="Formats", head=["Format", "No.", "Length", "Ø", "Weight"],
                   rows=[["Corona No. 2 Maduro", "920", "153 mm", "16.7 mm", "8.20 g"],
                         ["Corona No. 2 Capa de Oro", "921", "153 mm", "16.7 mm", "8.05 g"],
                         ["Tubos Especiales", "316", "153 mm", "16.7 mm", "8.10 g"]])]),
  dict(slug="montosa", cat="handrolled", name="Montosa", maker="Arnold André GmbH, Germany", maker_slug="arnold-andre",
       origin="Handrolled in the Dominican Republic",
       desc="Longfillers from the Cibao Valley: flavourful, delicately spicy and creamy, in a Connecticut Shade blend and a Maduro blend.",
       chips=["Short Robusto", "Robusto", "Toro", "Churchill", "Maduro"],
       paras=[
         "Montosa is the pleasure cigar from the heart of the Dominican Republic: flavourful, delicately spicy and creamy, with a roundness and an easy softness. It is handrolled by people with an innate love for tobacco, handed down from generation to generation.",
         "The master blender searched for more than three years for the precise composition. Montosa comes in two blends: the Connecticut Shade blend, and the Maduro blend, a powerful yet accessible smoke with a full aroma and a full taste.",
       ],
       facts=[("Maker", "Arnold André GmbH, Germany"), ("Category", "Premium handrolled longfillers"),
              ("Origin", "Cibao Valley, Dominican Republic"), ("Box", "20 cigars")],
       specs=[
         dict(caption="Blends", head=["Blend", "Wrapper", "Binder", "Filler"],
              rows=[["Montosa", "Connecticut Shade, Ecuador", "Mexican Sumatra", "Java; Criollo and Piloto, Dominican Republic"],
                    ["Montosa Maduro", "Mexican Sumatra", "Bahia Sumatra", "Nicaragua and Brazil"]]),
         dict(caption="Formats", head=["Format", "Length", "Ø", "Box"],
              rows=[["Short Robusto", "102 mm", "21.3 mm", "20"], ["Robusto", "125 mm", "19.8 mm", "20"],
                    ["Toro", "150 mm", "19.8 mm", "20"], ["Churchill", "170 mm", "19.8 mm", "20"]]),
       ]),
  dict(slug="buena-vista-incognito", cat="handrolled", name="Buena Vista Incognito", maker="Arnold André GmbH, Germany", maker_slug="arnold-andre", origin="",
       desc="Intense, earthy and spicy, with a hint of salty notes. The filler is a rare tobacco whose origin is a closely guarded secret.",
       chips=["Churchill", "Toro", "Robusto", "Short Robusto"],
       paras=[
         "Buena Vista Incognito is a revelation for aficionados of earthy, spicy cigars: intense, earthy and spicy, with a hint of salty notes.",
         "Beyond its flawless craftsmanship, the secret lies in the filler, a tobacco so rare and unique that its origin is known only to a select few. Even the most detailed records simply mark it as incognito.",
         "The tobacco grows in the fertile valleys of an island whose location is kept secret. Each leaf is harvested by hand and carefully stripped after a gentle drying process.",
       ],
       facts=[("Maker", "Arnold André GmbH, Germany"), ("Category", "Premium handrolled"),
              ("Character", "Intense, earthy, spicy"), ("Filler", "A closely guarded secret")],
       specs=[dict(caption="Formats", head=["Format", "Length", "Ø"],
                   rows=[["Churchill", "172 mm", "19.0 mm"], ["Toro", "150 mm", "19.8 mm"],
                         ["Robusto", "125 mm", "19.8 mm"], ["Short Robusto", "100 mm", "21.3 mm"]])]),
  dict(slug="carlos-andre-airborne", cat="handrolled", name="Carlos André Airborne", maker="Arnold André GmbH, Germany", maker_slug="arnold-andre",
       origin="Handrolled in the Dominican Republic",
       desc="A Mexican wrapper matured for five years over a Nicaraguan binder and fillers from the Dominican Republic, Nicaragua and Brazil. Ripe fruit, dark chocolate and roasted almonds.",
       chips=["Short Robusto", "Petit Corona", "Robusto", "Corona Larga", "Toro"],
       paras=[
         "The view from above is breathtaking, and so is the Carlos André Airborne: a skilful tobacco composition with a refined character and a powerful complexity, presented in an elegant red, magnet sealed case.",
         "The reddish brown, silky wrapper has matured for five years. It opens with ripe fruit and a gentle sweetness, contrasted by the fine acidity of dark chocolate, then roasted almonds, spice and leather, dried fruit and a hint of caramel, ending with a touch of fleur de sel.",
         "In aviation, airborne is the moment you leave the ground behind. This cigar is dedicated to that feeling of lightness after take-off.",
       ],
       facts=[("Maker", "Arnold André GmbH, Germany"), ("Origin", "Handrolled in the Dominican Republic"),
              ("Wrapper", "H 2000, Mexico, matured for 5 years"), ("Binder", "Nicaragua"),
              ("Filler", "Dominican Republic, Nicaragua, Brazil")],
       specs=[dict(caption="Formats", head=["Format", "Length", "Ø", "Ring gauge"],
                   rows=[["Short Robusto", "102 mm", "21.3 mm", "54"], ["Petit Corona", "105 mm", "15.48 mm", "39"],
                         ["Robusto", "130 mm", "19.05 mm", "48"], ["Corona Larga", "147 mm", "16.67 mm", "42"]],
                   note="The Toro is also available; please ask us for its dimensions.")]),
  dict(slug="oliva", cat="handrolled", name="Oliva", maker="J. Cortès Cigars NV, Belgium", maker_slug="j-cortes",
       origin="Nicaraguan tobacco",
       desc="Nicaraguan cigars in several series, from the classic Serie O to the full bodied Serie V Melanio.",
       chips=["Serie O", "Serie G", "Serie V Melanio", "Nub"],
       paras=[
         "Oliva makes Nicaraguan cigars in several series. Serie O is a Nicaraguan puro, with Habano tobaccos grown the traditional way in regions such as Estelí, Condega and the Jalapa Valley. Serie G is full bodied under a Cameroon wrapper.",
         "Serie V Melanio is full flavoured yet smooth, built on aged Habano from the Jalapa region. Nub, rolled short and thick, brings a lot of flavour in a small cigar. In 2014 the Serie V Melanio Figurado was named Cigar of the Year by Cigar Aficionado.",
       ],
       facts=[("Maker", "J. Cortès Cigars NV, Belgium"), ("Made in", "Nicaragua"),
              ("Series", "Serie O, Serie G, Serie V Melanio, Nub"), ("Binder and filler", "Nicaragua, all listed cigars")],
       specs=[dict(caption="Formats in the catalogue",
                   head=["Cigar", "Wrapper", "Length", "Ø", "Pack"],
                   rows=[["Serie O Cigarillos", "Ecuador", "102 mm", "15.1 mm", "Tin of 5"],
                         ["Serie O Robusto 5x50", "Ecuador", "127 mm", "19.8 mm", "Box of 20"],
                         ["Serie O Maduro Robusto 5x50", "San Andrés", "127 mm", "19.8 mm", "Box of 20"],
                         ["Serie G Double Robusto 5x54", "Cameroon", "127 mm", "21.3 mm", "Box of 25"],
                         ["Serie V Melanio Maduro Robusto 5x52", "Mexico", "127 mm", "20.5 mm", "Box of 10"],
                         ["Serie V Melanio Robusto 5x52", "Ecuadorian Sumatra", "127 mm", "20.5 mm", "Box of 10"],
                         ["Serie V Melanio Petit Corona No. 4 4.5x46", "Ecuadorian Sumatra", "114 mm", "18.5 mm", "Box of 10"],
                         ["Nub Connecticut 460", "Ecuadorian Connecticut", "102 mm", "23.6 mm", "Box of 24"],
                         ["Nub Maduro 460", "Maduro", "102 mm", "23.6 mm", "Box of 24"]])],
       ),
  dict(slug="rizla", cat="ryo", name="RIZLA", maker="Imperial Brands, Belgium", maker_slug="imperial-brands", origin="",
       desc="Rolling papers for roll your own smokers.", chips=[],
       paras=[
         "RIZLA is a rolling paper brand with French roots, tracing back to the Lacroix family paper makers of the 18th century. The name comes from the French word for rice, riz, and the Lacroix cross.",
         "The brand introduced papers with gum and cut corners in the 1940s, and king size papers in the 1970s. It has been part of Imperial Brands since 1997.",
         "Please ask us about the papers available for the Indian market.",
       ],
       facts=[("Maker", "Imperial Brands"), ("Category", "Roll your own papers"), ("Owned by Imperial since", "1997")],
       specs=[]),
]

# ---------------------------------------------------------------- launches
LAUNCH = {
  "les-fines-lames": dict(name="Les Fines Lames", kicker="Premium cigar accessories, launching soon", maker="France",
       paras=["French luxury cigar accessories, designed and made in France. Founded in Marseille in 2015, the brand draws on a family tradition of French cutlery to create refined cutters and accessories.",
              "The Cigar Company is preparing the launch of Les Fines Lames in India."],
       facts=[("Origin", "France"), ("Category", "Premium cigar accessories"), ("Status", "Launching soon")]),
  "cedar-and-calf": dict(name="Cedar & Calf", kicker="Our own brand, launching soon", maker="The Cigar Company",
       paras=["Cedar & Calf is The Cigar Company's own brand of premium cigar accessories, the mark of a modern gentleman.",
              "The collection will be introduced here as the launch approaches."],
       facts=[("Owner", "The Cigar Company"), ("Category", "Premium cigar accessories"), ("Status", "Launching soon")]),
  "artista": dict(name="Artista", kicker="Premium cigars, early 2027", maker="Dominican Republic",
       paras=["A new premium cigar brand from the Dominican Republic, joining our portfolio in early 2027.",
              "Details will follow as the launch approaches."],
       facts=[("Origin", "Dominican Republic"), ("Category", "Premium cigars"), ("Launch", "Early 2027")]),
  "barreda": dict(name="Barreda", kicker="Premium cigars, early 2027", maker="Nicaragua",
       paras=["A new premium cigar brand from Nicaragua, joining our portfolio in early 2027.",
              "Details will follow as the launch approaches."],
       facts=[("Origin", "Nicaragua"), ("Category", "Premium cigars"), ("Launch", "Early 2027")]),
}
