#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds process.html.  python3 build_process.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700'
         '&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')

STAGES = [
{"n":"01","icon":"📩","title":"Enquiry &amp; samples","days":"Day 1 – 7",
 "lead":"You tell us what you need. We tell you honestly whether we can supply it at the quality and price you have in mind.",
 "we":["Confirm availability, crop year and current market level",
       "Flag anything about your destination market that changes the spec",
       "Courier samples, usually within five working days",
       "Quote sample and courier cost up front, credited against your first order"],
 "you":["Product and variety","Target specification, if you have one","Approximate volume","Destination country"]},

{"n":"02","icon":"📝","title":"Quotation &amp; contract","days":"Day 7 – 12",
 "lead":"A firm quotation, not an indication. Incoterms, payment terms and a committed loading window, all in writing.",
 "we":["Issue a firm FOB, CFR, CIF, DAP or DDP price with the Incoterm and named place stated",
       "Confirm packing format, marking and any private-label artwork",
       "Issue the proforma invoice",
       "Agree payment terms — advance TT, split TT, or irrevocable LC at sight"],
 "you":["Approve the specification in writing","Confirm Incoterm and destination port","Release the advance, or open the LC"]},

{"n":"03","icon":"🔍","title":"Inspection &amp; documentation","days":"Day 12 – 28",
 "lead":"The stage that decides whether your container clears at the other end. Everything is tested and documented before the seal goes on.",
 "we":["Procure against the contracted specification, from units we have assessed",
       "Send the lot for laboratory analysis — residues, aflatoxin, heavy metals as applicable",
       "Arrange third-party pre-shipment inspection, yours or ours",
       "Prepare the certificate of origin, phytosanitary certificate and fumigation certificate",
       "Retain a reference sample from every consignment"],
 "you":["Nominate your inspection agency, if you want your own","Confirm any destination-specific certificate you need"]},

{"n":"04","icon":"🚢","title":"Shipment &amp; tracking","days":"Day 28 onward",
 "lead":"Container stuffed and sealed, bill of lading released, and the full document set in your hands before the vessel sails.",
 "we":["Inspect the container for cleanliness and moisture before stuffing",
       "Stuff, seal and record the seal number",
       "Release the bill of lading and courier the originals",
       "Send the complete document set as scans the day it is issued",
       "Share vessel and tracking details through to port of discharge"],
 "you":["Settle the balance against the scanned bill of lading","Arrange import clearance, unless you bought DAP or DDP"]},
]

DOCS = [
 ("Commercial invoice &amp; packing list", "Every shipment"),
 ("Bill of lading", "Every shipment"),
 ("Certificate of origin", "Every shipment"),
 ("Phytosanitary certificate", "Plant-based goods"),
 ("Fumigation certificate", "Where the destination requires it"),
 ("Laboratory analysis", "Against the contracted parameters"),
 ("Pre-shipment inspection certificate", "Where the contract or LC calls for one"),
 ("Insurance certificate", "CIF and CIP shipments"),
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


def stage(s):
    we = "".join("<li>%s</li>" % x for x in s["we"])
    you = "".join("<li>%s</li>" % x for x in s["you"])
    return '''      <article class="zs__stage zs__rv">
        <div class="zs__stage-side">
          <span class="zs__stage-ico" aria-hidden="true">%s</span>
          <span class="zs__stage-n">Stage %s</span>
          <h2>%s</h2>
          <span class="zs__stage-days">%s</span>
        </div>
        <div class="zs__stage-body">
          <p class="zs__stage-lead">%s</p>
          <div class="zs__stage-cols">
            <div>
              <h3>What we do</h3>
              <ul class="zs__ticks">%s</ul>
            </div>
            <div>
              <h3>What we need from you</h3>
              <ul class="zs__ticks zs__ticks--alt">%s</ul>
            </div>
          </div>
        </div>
      </article>''' % (s["icon"], s["n"], s["title"], s["days"], s["lead"], we, you)


def build():
    top, foot = chunks()
    top, foot = relink(top), relink(foot)

    stages = "\n\n".join(stage(s) for s in STAGES)
    docs = "\n".join('        <tr><td>%s</td><td>%s</td></tr>' % (a, b) for a, b in DOCS)

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How we work — ZS Exports &amp; Imports</title>
<meta name="description" content="How an order runs at ZS Exports &amp; Imports: enquiry and samples, firm quotation and contract, inspection and documentation, then shipment and tracking. Timelines and the document set you receive.">
<link rel="canonical" href="https://www.zsexim.com/process">
<meta property="og:type" content="website">
<meta property="og:title" content="How we work — ZS Exports &amp; Imports">
<meta property="og:description" content="Four stages from enquiry to delivered container, with timelines and the full document set.">
<meta property="og:url" content="https://www.zsexim.com/process">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">
%s
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.classList.add("js-anim");</script>
</head>
<body>
%s

<!-- ================= PAGE HERO ================= -->
<section class="zs__phero">
  <div class="zs__wrap">
    <span class="zs__eyebrow zs__eyebrow--c">How we work</span>
    <h1>From enquiry to <em>delivered container</em></h1>
    <p class="zs__lede" style="text-align:center">
      Four stages. A named point of contact throughout, a committed loading date rather than an
      indicative one, and a document pack at every stage.
    </p>
    <p class="zs__crumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Process</p>
  </div>
</section>

<!-- ================= STAGES ================= -->
<section class="zs__section zs__section--tight">
  <div class="zs__wrap zs__stages">
%s
  </div>
</section>

<!-- ================= DOCUMENTS ================= -->
<section class="zs__section zs__section--alt">
  <div class="zs__wrap">
    <div class="zs__head--c zs__rv">
      <span class="zs__eyebrow zs__eyebrow--c">Paperwork</span>
      <h2 class="zs__h2">The documents <em>you receive</em></h2>
      <p class="zs__lede">Most export deals fail on paperwork, not product. This is the set that travels with your shipment.</p>
    </div>

    <div class="zs__doctable zs__rv">
      <table>
        <thead><tr><th>Document</th><th>When</th></tr></thead>
        <tbody>
%s
        </tbody>
      </table>
      <p class="zs__doc-note">
        Requirements vary by destination and some certificates cannot be obtained once the container
        has sailed. Tell us the destination country at enquiry stage, not at booking.
      </p>
    </div>
  </div>
</section>

<!-- ================= CTA ================= -->
<section class="zs__section">
  <div class="zs__wrap">
    <div class="zs__cta zs__rv">
      <h2>Ready to <em>start stage one</em>?</h2>
      <p>Send the product, destination port and target quantity. You will have a firm quotation within 24 hours.</p>
      <div class="zs__cta-row">
        <a href="contact.html" class="zs__btn zs__btn--solid">Send an enquiry %s</a>
        <a href="products.html" class="zs__btn zs__btn--ghost">Browse the catalogue</a>
        <a href="faq.html" class="zs__btn zs__btn--ghost">Read the FAQ</a>
      </div>
    </div>
  </div>
</section>
%s
<script src="assets/js/main.js"></script>
<script src="assets/js/kb.js"></script>
<script src="assets/js/chat.js"></script>
</body>
</html>
''' % (FONTS, top, stages, docs, ARROW, foot)

    open(os.path.join(HERE, "process.html"), "w", encoding="utf-8").write(html)
    print("process.html — %d stages" % len(STAGES))


if __name__ == "__main__":
    build()
