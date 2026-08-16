#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds products.html from the PRODUCTS list below.

    python3 build_products.py

Photography: each card looks for assets/img/products/<slug>.jpg. If the file
is not there the card falls back to a designed gold-on-black panel, so the
page never shows a broken image or an obvious gap. Drop the eight photos in
with those exact filenames and they appear automatically — no code change.
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700'
         '&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')

# slug, title, emoji, HS codes, badges, blurb, item list
#
# "img" is optional. If present it is used as the image source; otherwise the
# card looks for assets/img/products/<slug>.jpg. Either way, if the image
# fails to load the <img> removes itself and the designed panel shows through.
#
# NOTE on remote URLs: the filenames below are content hashes from a Vite
# build. They change whenever that site is redeployed, at which point the
# images here stop loading. Download them and save them into
# assets/img/products/ as <slug>.jpg to make them permanent.
PRODUCTS = [
{"slug":"agricultural","img":"https://www.vanijyaveda.com/assets/rice-hero-DyJWVQC-.jpg","title":"Agricultural produce","icon":"🌾","hs":"HS 1006 · 1005 · 1001",
 "badges":["Export quality","Farm fresh"],
 "blurb":"Grains and cereals sourced direct from mandis and mills, cleaned, graded and colour-sorted to your specification.",
 "items":["Basmati rice (1121, Pusa, traditional)","Non-basmati rice (sona masoori, IR64)",
          "Wheat","Maize (corn)","Millets (bajra, jowar, ragi)","Barley","Sorghum"]},

{"slug":"spices","img":"https://www.vanijyaveda.com/assets/spices-hero-ywmFdUp9.jpg","title":"Spices & herbs","icon":"🌶️","hs":"HS 0904 · 0908 · 0910",
 "badges":["Steam sterilised","Lab tested"],
 "blurb":"Whole and ground spices with curcumin, ASTA colour, moisture and volatile oil stated on every lot.",
 "items":["Turmeric (finger, bulb, powder)","Red chilli (Byadgi, Guntur, powder)","Cumin seeds",
          "Coriander seeds & powder","Black pepper","Cardamom (green, black)","Fenugreek","Mustard seeds"]},

{"slug":"pulses","img":"https://www.vanijyaveda.com/assets/pulses-hero-BMe6tMXy.jpg","title":"Pulses & lentils","icon":"🫘","hs":"HS 0713",
 "badges":["High protein","Colour sorted"],
 "blurb":"Machine-cleaned, colour-sorted legumes in 25 kg or 50 kg bags, or packed to your private label.",
 "items":["Chickpea kabuli (by calibre)","Chickpea desi / chana","Pigeon pea (toor, arhar)",
          "Green gram (moong)","Black gram (urad)","Red lentil (masoor)","Kidney beans (rajma)"]},

{"slug":"oilseeds","title":"Oilseeds & edible oils","icon":"🥜","hs":"HS 1202 · 1512",
 "badges":["High oil content","Non-GMO"],
 "blurb":"Oilseeds and refined oils with a certificate of analysis issued before the container is sealed.",
 "items":["Groundnut (bold, java)","Sesame seeds (white, black, hulled)","Castor seeds",
          "Mustard seeds","Refined groundnut oil","Refined sesame oil","Cottonseed"]},

{"slug":"fmcg","img":"https://www.vanijyaveda.com/assets/fmcg-hero-V34hqQh4.jpg","title":"Processed & FMCG foods","icon":"🥫","hs":"HS 1904 · 2106",
 "badges":["Retail ready","Private label"],
 "blurb":"Shelf-stable and ready-to-eat lines, with label artwork adapted to your destination market's rules.",
 "items":["Ready-to-cook and ready-to-eat meals","Spice blends and masalas",
          "Pickles and chutneys","Papad and snacks","Instant mixes","Beverage premixes"]},

{"slug":"textiles","img":"https://www.vanijyaveda.com/assets/textiles-hero-CoB8akRo.jpg","title":"Textiles & apparel","icon":"🧵","hs":"HS 5208 · 6109",
 "badges":["Pure cotton","Handloom"],
 "blurb":"Cotton fabric and finished garments from audited units, AQL-inspected before dispatch.",
 "items":["Cotton and handloom fabrics","Home linen and made-ups","Scarves, stoles and shawls",
          "Readymade garments","Knitwear","Kitchen and bath textiles"]},

{"slug":"handicrafts","img":"https://www.vanijyaveda.com/assets/handicrafts-hero-OR9e5yvZ.jpg","title":"Handicrafts & lifestyle","icon":"🏺","hs":"HS 4420 · 6913",
 "badges":["Handcrafted","Artisan made"],
 "blurb":"Artisan-made décor and giftware, export-packed to survive long-haul sea freight intact.",
 "items":["Wooden handicrafts","Brass and metal ware","Ceramic and terracotta",
          "Jute and cane products","Marble inlay","Handmade home décor"]},

{"slug":"herbal","img":"https://www.vanijyaveda.com/assets/herbal-hero-BNVR0emP.jpg","title":"Herbal & ayurveda","icon":"🌿","hs":"HS 1211 · 3003",
 "badges":["100% natural","Heavy-metal tested"],
 "blurb":"Botanicals, extracts and formulations with AYUSH documentation and heavy-metal testing.",
 "items":["Ashwagandha","Moringa (leaf, powder)","Neem","Triphala","Herbal powders and extracts",
          "Ayurvedic formulations","Essential oils"]},
]

TRUST = [
 ("Quality certified", "ISO 9001:2015 &amp; FSSAI",
  '<path d="M12 3l8 4v5c0 5-3.4 8.3-8 9-4.6-.7-8-4-8-9V7l8-4z"/><path d="M9 12l2 2 4-4"/>'),
 ("Global shipping", "40+ buyer markets",
  '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.8 2.6 15.2 0 18M12 3c-2.6 2.8-2.6 15.2 0 18"/>'),
 ("Inspected pre-shipment", "Before the seal goes on",
  '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/>'),
 ("Quick response", "Quotation within 24 hours",
  '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
]


def chunks():
    src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    top = src[src.index("<!-- ================= TOP BAR"):src.index("<!-- ================= HERO")]
    foot = src[src.index("<!-- ================= FOOTER"):src.index('<script src="assets/vendor/three.min.js">')]
    return top, foot


def relink(t):
    for a in ("tools", "clients"):
        t = t.replace('href="#%s"' % a, 'href="index.html#%s"' % a)
    t = t.replace('href="#products"', 'href="products.html"')
    t = t.replace('href="#process"', 'href="process.html"')
    t = t.replace('href="#contact"', 'href="contact.html"')
    t = t.replace('href="#network"', 'href="global-reach.html"')
    t = t.replace('href="#top"', 'href="index.html"')
    return t


def card(p):
    badges = "".join('<span class="zs__pbadge">%s</span>' % b for b in p["badges"])
    shown = p["items"][:4]
    rest = len(p["items"]) - len(shown)
    items = "".join("<li>%s</li>" % i for i in shown)
    more = ('<li class="zs__more">+%d more in this division</li>' % rest) if rest > 0 else ""

    search = (p["title"] + " " + p["blurb"] + " " + " ".join(p["items"]) + " " + p["hs"]).lower()

    # The <img> removes itself if the photo has not been added yet, leaving the
    # designed panel underneath. No broken-image icon, no empty box.
    local = "assets/img/products/%s.jpg" % p["slug"]
    # A downloaded file always wins over the remote URL. Drop a JPG into
    # assets/img/products/ and rerun this script — no need to edit PRODUCTS.
    src = local if os.path.exists(os.path.join(HERE, local)) else (p.get("img") or local)

    return '''      <article class="zs__pcard" data-search="%s">
        <div class="zs__pcard-media">
          <span class="zs__pcard-art" aria-hidden="true">%s</span>
          <img src="%s" alt="%s" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">
          <div class="zs__pbadges">%s</div>
          <h3>%s</h3>
        </div>
        <div class="zs__pcard-body">
          <span class="zs__prod-hs">%s</span>
          <p>%s</p>
          <ul class="zs__pitems">%s%s</ul>
          <a class="zs__readmore" href="contact.html?product=%s">Request a quotation %s</a>
        </div>
      </article>''' % (search, p["icon"], src, p["title"], badges, p["title"],
                       p["hs"], p["blurb"], items, more,
                       p["title"].replace(" ", "%20").replace("&", "%26"), ARROW)


def build():
    top, foot = chunks()
    top, foot = relink(top), relink(foot)

    cards = "\n\n".join(card(p) for p in PRODUCTS)
    trust = "\n".join(
        '        <div class="zs__trust-item">'
        '<span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">%s</svg></span>'
        '<div><b>%s</b><span>%s</span></div></div>' % (svg, t, sub)
        for t, sub, svg in TRUST)

    ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "ZS Exports & Imports product catalogue",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": p["title"], "description": p["blurb"]}
            for i, p in enumerate(PRODUCTS)]
    }, indent=2, ensure_ascii=False)

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Product catalogue — ZS Exports &amp; Imports</title>
<meta name="description" content="Eight export divisions from ZS Exports &amp; Imports: agricultural produce, spices and herbs, pulses, oilseeds and edible oils, processed foods, textiles, handicrafts and herbal products. HS codes and specifications listed.">
<link rel="canonical" href="https://www.zsexim.com/products">
<meta property="og:type" content="website">
<meta property="og:title" content="Product catalogue — ZS Exports &amp; Imports">
<meta property="og:description" content="Eight export divisions, with HS codes and specifications, shipped from India worldwide.">
<meta property="og:url" content="https://www.zsexim.com/products">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">
%s
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.classList.add("js-anim");</script>
<script type="application/ld+json">
%s
</script>
</head>
<body>
%s
<section class="zs__phero">
  <div class="zs__wrap">
    <span class="zs__eyebrow zs__eyebrow--c">Our portfolio</span>
    <h1>Product <em>catalogue</em></h1>
    <p class="zs__lede" style="text-align:center">
      Eight divisions, each with its own sourcing base, quality protocol and document set.
      HS codes are listed so you can check them against your tariff schedule before you enquire.
    </p>

    <div class="zs__search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
      <input type="search" id="zsProdSearch" placeholder="Search products, e.g. turmeric, kabuli, sesame&hellip;" aria-label="Search products">
    </div>

    <p class="zs__crumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Products</p>
  </div>
</section>

<div class="zs__trust">
  <div class="zs__wrap zs__trust-row">
%s
  </div>
</div>

<section class="zs__section">
  <div class="zs__wrap">
    <div class="zs__pgrid" id="zsProdGrid">
%s
    </div>
    <div class="zs__empty" id="zsProdEmpty" hidden>Nothing matches that search. Try a broader term, or ask the trade desk &mdash; we source outside this list too.</div>
  </div>
</section>

<section class="zs__section zs__section--alt">
  <div class="zs__wrap">
    <div class="zs__cta zs__rv">
      <h2>Need a <em>custom quotation</em>?</h2>
      <p>Send your specification, destination port and target quantity. You will have a firm quotation within 24 hours, with Incoterms stated plainly.</p>
      <div class="zs__cta-row">
        <a href="contact.html" class="zs__btn zs__btn--solid">Request a quotation %s</a>
        <a href="https://wa.me/918885896991" target="_blank" rel="noopener" class="zs__btn zs__btn--ghost">WhatsApp us</a>
      </div>
    </div>
  </div>
</section>
%s
<script src="assets/js/main.js"></script>
<script src="assets/js/kb.js"></script>
<script src="assets/js/chat.js"></script>
<script src="assets/js/products.js"></script>
</body>
</html>
''' % (FONTS, ld, top, trust, cards, ARROW, foot)

    open(os.path.join(HERE, "products.html"), "w", encoding="utf-8").write(html)
    print("products.html — %d divisions" % len(PRODUCTS))


if __name__ == "__main__":
    build()
