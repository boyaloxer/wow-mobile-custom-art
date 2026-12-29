# Copyright (C) 2026 boyaloxer
# SPDX-License-Identifier: GPL-2.0-only
"""Makes the fonts in Fonts/ from open fonts. python3 tools/make_fonts.py <folder with the unpacked @expo-google-fonts packages>  (needs fonttools)
The phone is laid out for Inter. So that another font can take its place everywhere, each is brought to Inter's measure:
  size    its small letters as tall as Inter's, but no text wider than it is in Inter
  height  the same room above and below the line, so text sits where Inter's does
Nothing is redrawn: only the font's own scale (units per em) and its line measures change."""
import glob, os, sys
from fontTools.ttLib import TTFont
from fontTools import subset
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "Fonts")
INTER = os.path.join(os.environ.get("WOWMOBILE") or os.path.join(HERE, "..", "..", "wow-mobile"), "Media", "fonts", "Inter-%s.ttf")
FONTS = {"rounded": ("nunito", "Rounded"), "book": ("lora", "Book"), "tale": ("alegreya", "Tale"), "gothic": ("grenze-gotisch", "Gothic"), "comic": ("comic-neue", "Comic"),
         "hand": ("caveat", "Handwriting"), "pixel": ("vt323", "Terminal"), "mono": ("inconsolata", "Typewriter"), "clear": ("atkinson-hyperlegible", "Easy to read")}
WEIGHTS = {"Regular": ("400Regular",), "Medium": ("500Medium", "600SemiBold", "400Regular"), "Bold": ("700Bold", "400Regular")}
# what the phone's texts look like: words, capitals, numbers
TEXTS = ["The quick brown fox jumps over the lazy dog and settles down for the night", "Auction House Prices Settings Watchlist Notifications Black Lotus", "0123456789 1,284g 73s 62c +13.0% -4.1% 160g 71s 23,190"]
KEEP = list(range(0x20, 0x180)) + list(range(0x400, 0x460)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC, 0x2122, 0xB7, 0xD7]

def widths(f):
    cmap, hmtx, em = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return [sum(hmtx[cmap[ord(c)]][0] for c in t) / em for t in TEXTS]
def small(f): # how tall an x is
    g = f["glyf"][f.getBestCmap()[ord("x")]]; return g.yMax / f["head"].unitsPerEm

def level_figures(f): # numbers of one height, where the font's usual ones go up and down
    if "GSUB" not in f: return
    t, by = f["GSUB"].table, {}
    for feature in t.FeatureList.FeatureRecord:
        if feature.FeatureTag == "lnum":
            for n in feature.Feature.LookupListIndex:
                for sub in t.LookupList.Lookup[n].SubTable: by.update(getattr(getattr(sub, "ExtSubTable", sub), "mapping", {}))
    for c in f["cmap"].tables:
        if c.isUnicode():
            for d in range(0x30, 0x3A): c.cmap[d] = by.get(c.cmap[d], c.cmap[d])

def main(src):
    os.makedirs(OUT, exist_ok=True)
    for old in glob.glob(OUT + "/*-OFL.txt"): os.remove(old)
    for old in glob.glob(OUT + "/*.ttf"): os.remove(old)
    for id, (package, label) in FONTS.items():
        at = glob.glob(f"{src}/*{package}-[0-9]*/package") [0]; made = {}
        for w, names in WEIGHTS.items():
            made[w] = TTFont([p for n in names for p in glob.glob(f"{at}/{n}/*.ttf")][0]); level_figures(made[w])
        # one scale for the whole family
        k = min(min([small(TTFont(INTER % w)) / small(f)] + [a / b for a, b in zip(widths(TTFont(INTER % w)), widths(f))]) for w, f in made.items())
        for w, f in made.items():
            o = subset.Options(); o.hinting = False; o.layout_features = ["kern", "mark", "mkmk", "ccmp", "locl"]; o.name_IDs = ["*"]; o.notdef_outline = True; o.drop_tables += ["DSIG"]
            s = subset.Subsetter(o); s.populate(unicodes=KEEP); s.subset(f)
            em = round(f["head"].unitsPerEm / k); f["head"].unitsPerEm = em
            i = TTFont(INTER % w); r = em / i["head"].unitsPerEm; m = lambda v: round(v * r)
            f["hhea"].ascent, f["hhea"].descent, f["hhea"].lineGap = m(i["hhea"].ascent), m(i["hhea"].descent), m(i["hhea"].lineGap)
            a, b = f["OS/2"], i["OS/2"]
            a.sTypoAscender, a.sTypoDescender, a.sTypoLineGap, a.usWinAscent, a.usWinDescent = m(b.sTypoAscender), m(b.sTypoDescender), m(b.sTypoLineGap), m(b.usWinAscent), m(b.usWinDescent)
            for n in f["name"].names: # a changed font goes by another name; who made it stays in it
                if n.nameID in (1, 3, 4, 6, 16): n.string = {1: f"WoW Mobile {label}", 16: f"WoW Mobile {label}", 6: f"WoWMobile-{id}-{w}"}.get(n.nameID, f"WoW Mobile {label} {w}")
            f.save(f"{OUT}/{id}-{w}.ttf")
        open(f"{OUT}/{id}-OFL.txt", "w").write(open(at + "/LICENSE_FONT").read())
        c = made["Regular"].getBestCmap(); print(f"{id:8} {label:14} scale {k:.2f}, small letters {small(made['Regular'])/small(TTFont(INTER % 'Regular')):.2f} of Inter's, width {sum(widths(made['Regular']))/sum(widths(TTFont(INTER % 'Regular'))):.2f}, Cyrillic {'yes' if 0x436 in c else 'no'}, {sum(os.path.getsize(f'{OUT}/{id}-{w}.ttf') for w in WEIGHTS)//1024} KB")
main(sys.argv[1])
