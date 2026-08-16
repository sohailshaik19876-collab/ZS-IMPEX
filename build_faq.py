#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds faq.html. Edit GROUPS below, then run:

    python3 build_faq.py

Header and footer are copied from index.html at build time.
The FAQPage JSON-LD block is generated from the same source, so the
structured data can never disagree with what is on the page.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))

I_BOX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></svg>'
I_SHIP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 18c1.6 0 1.6 1.4 3.2 1.4S7.8 18 9.4 18s1.6 1.4 3.2 1.4S14.2 18 15.8 18s1.6 1.4 3.2 1.4S20.6 18 21 18"/><path d="M4.5 15L6 9h12l1.5 6"/><path d="M12 9V4H9"/></svg>'
I_CARD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 10h18M7 15h4"/></svg>'
I_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I_SEAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="9" r="5.5"/><path d="M8.5 13.5L7 21l5-2.4L17 21l-1.5-7.5"/></svg>'
I_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M8.4 12.3l2.5 2.5 4.7-5"/></svg>'

GROUPS = [
("Minimum order quantities", I_BOX, [
 ("What is the minimum order quantity?",
  "<p>For most divisions the practical minimum is <strong>one 20-foot container</strong>. That works out at roughly 25 tonnes for bagged rice, pulses or oilseeds, and rather less by weight for lighter cargo such as textiles or handicrafts, where the container fills up before it reaches its weight limit.</p>"
  "<p>Below a full container we can ship LCL, but the per-kilo freight rises sharply and destination handling charges often surprise first-time buyers. For high-value, low-volume products such as herbal extracts, smaller quantities make sense and we quote them happily.</p>"
  "<p>Tell us the product and the quantity you have in mind and we will tell you honestly whether it is economic.</p>"),
 ("Can I order a sample before placing a bulk order?",
  "<p>Yes, and we recommend it. Samples are couriered within about five working days of confirming the specification.</p>"
  "<p>Small samples for evaluation are usually provided free, with the buyer covering courier cost. Larger pre-production samples, or samples requiring specific lab testing, are charged at cost and that cost is credited against your first order.</p>"),
 ("Do you offer mixed container loading?",
  "<p>Yes. Mixing several products in one container is common and often the sensible way to start &mdash; it lets you test multiple lines without committing to a full container of each.</p>"
  "<p>Two practical constraints. Products with strong aromas, spices above all, should not travel alongside odour-absorbing goods such as rice or pulses unless they are properly sealed and separated. And each product still needs its own documentation set, so a mixed container carries more paperwork than a single-product one.</p>"),
 ("Can you supply under our own brand?",
  "<p>Yes. Private label is standard for retail-facing products &mdash; you supply artwork, we handle printing and packing.</p>"
  "<p>Budget for the lead time on printed packaging, which is usually the longest single item in the schedule. Minimum quantities for printed bags are set by the printer rather than by us, and they are typically higher than the minimum for the goods themselves.</p>"),
]),

("Shipping terms", I_SHIP, [
 ("What does FOB include?",
  "<p>Under <strong>FOB</strong> (Free on Board) we cover everything up to and including loading the goods on board the vessel at the named Indian port: inland haulage, terminal handling at origin, export customs clearance and loading.</p>"
  "<p>From that point the freight, insurance, destination charges, import duty and onward delivery are yours. You book the vessel, which means you control the routing and see the real freight cost.</p>"
  "<p>Our full explanation of the Incoterms rules is in the <a href=\"blog/incoterms-2020-explained.html\">trade insights section</a>.</p>"),
 ("What is the difference between CIF and CFR?",
  "<p>One thing: insurance.</p>"
  "<p>Under <strong>CFR</strong> we pay ocean freight to your port but you arrange marine insurance. Under <strong>CIF</strong> we pay freight and buy the insurance as well.</p>"
  "<p>Under both, risk transfers to you when the goods are loaded on board at the origin port &mdash; not on arrival. That is why CIF exists: we buy the cover, but you are the one who claims on it if something happens mid-voyage. Note also that CIF requires only Institute Cargo Clauses (C), a restricted named-perils cover, not all-risk. If you want broader cover, say so in the contract.</p>"),
 ("Which term do you recommend for a first order?",
  "<p><strong>CIF</strong>, usually. You get one landed number to work with, no forwarder to appoint, and no surprises on freight.</p>"
  "<p>Once you have shipped with us a few times and have your own forwarder and rates, most buyers move to FOB and save money.</p>"),
 ("Do you handle door-to-door delivery?",
  "<p>Yes, on <strong>DAP</strong> or <strong>DDP</strong> terms.</p>"
  "<p>Under DAP we deliver to your address and you clear import and pay duty. Under DDP we handle import clearance and duty as well.</p>"
  "<p>One caution on DDP: in some countries the importer of record must be locally registered for tax, and a foreign seller cannot legally hold that registration. Where that applies we will tell you and quote DAP instead rather than promise something that falls over at your customs.</p>"),
]),

("Payment methods and terms", I_CARD, [
 ("What is a letter of credit and how does it work?",
  "<p>An LC is an undertaking by your bank to pay us against documents that comply exactly with the terms of the credit. Most are issued subject to UCP 600.</p>"
  "<p>The sequence: you instruct your bank to issue the credit, we ship and present documents, the bank checks them against the credit and pays. Banks deal in documents, not goods &mdash; the bank never inspects the cargo, only the paperwork.</p>"
  "<p>Please send us a draft before the credit is issued. Amendments after issuance cost money and delay shipment, and most first presentations that get rejected are rejected over something trivial that a five-minute read would have caught.</p>"),
 ("Do you accept telegraphic transfer?",
  "<p>Yes, and for most orders it is the cheaper option.</p>"
  "<p>Our standard structure is <strong>30% advance, 70% against a scanned bill of lading</strong>, with originals couriered once the balance clears. For a first order with a new buyer we usually suggest 50/50.</p>"),
 ("What other payment methods do you accept?",
  "<ul>"
  "<li>Irrevocable LC at sight, confirmed where your bank or jurisdiction makes that sensible</li>"
  "<li>Advance TT, in full or split</li>"
  "<li>Documents against payment for established buyers on repeat lanes</li>"
  "</ul>"
  "<p>We do not accept payment through informal channels or third-party accounts. Every payment goes bank to bank against an invoice, which protects both sides.</p>"),
 ("Do you offer credit terms?",
  "<p>Not on a first order. Open credit against an unknown counterparty across a border is not something any small exporter should be doing, and we would rather say so plainly than string you along.</p>"
  "<p>After a track record of completed shipments we will discuss usance LC terms, where your bank guarantees payment at a set number of days after sight. That gives you the working capital benefit without asking us to carry uncovered credit risk.</p>"),
]),

("Delivery timelines", I_CLOCK, [
 ("How long does an order take?",
  "<p>Two separate periods, and it helps to think of them separately.</p>"
  "<ul>"
  "<li><strong>Procurement, processing and inspection:</strong> typically two to four weeks depending on the product, the season and whether printed packaging is involved.</li>"
  "<li><strong>Ocean transit:</strong> roughly one to two weeks to the Gulf, three to five to Europe and the UK, four to six to the US East Coast, and three to five to South East Asia. Transhipment adds time.</li>"
  "</ul>"
  "<p>We give you a committed loading date at the time of the proforma invoice, not an indicative one.</p>"),
 ("Can you expedite an urgent order?",
  "<p>Sometimes, and it depends on what is causing the delay. If the product is available and the constraint is freight, we can look at a faster routing or air freight for high-value cargo.</p>"
  "<p>What we will not do is compress inspection or documentation to hit a date. That is where shipments go wrong, and an expedited container held at destination for a missing certificate is slower than a properly prepared one.</p>"),
 ("How do I track my shipment?",
  "<p>Once the container is loaded you receive the bill of lading number and the vessel details. That lets you track sailing and arrival on the carrier's own system.</p>"
  "<p>We also send you the full document set as scans as soon as it is issued, so you are never waiting on a courier to know what is happening.</p>"),
 ("What happens if there is a delay?",
  "<p>You hear it from us first, with the reason and a revised date. Port congestion, vessel roll-overs and weather are real and affect everyone on the lane; what is not acceptable is a buyer finding out because the container failed to arrive.</p>"
  "<p>Where a delay is within our control &mdash; a sourcing problem, a documentation error on our side &mdash; we carry the cost of fixing it.</p>"),
]),

("Certifications and compliance", I_SEAL, [
 ("What certifications do you hold?",
  "<p>ZS Exports &amp; Imports operates under IEC registration with the DGFT and is GST registered. Food-grade consignments are handled under FSSAI licensing, and agricultural and processed food exports fall under APEDA.</p>"
  "<p>The full list is on the <a href=\"about.html\">about page</a>. If a specific certification matters for your import, ask us to confirm current validity in writing before you contract &mdash; certificates have expiry dates and you should see the actual document, not a logo on a website.</p>"),
 ("Can you provide the certificates needed for import clearance?",
  "<p>Yes. A standard document set includes:</p>"
  "<ul>"
  "<li>Commercial invoice and packing list</li>"
  "<li>Bill of lading</li>"
  "<li>Certificate of origin</li>"
  "<li>Phytosanitary certificate for plant-based goods</li>"
  "<li>Fumigation certificate where the destination requires it</li>"
  "<li>Laboratory analysis against the agreed parameters</li>"
  "<li>Pre-shipment inspection certificate where the contract or LC calls for one</li>"
  "</ul>"
  "<p>Tell us the destination country at enquiry stage. Requirements vary and some certificates cannot be obtained retrospectively once the container has sailed.</p>"),
 ("Do your products meet EU and US requirements?",
  "<p>They can, but it depends on the product and it has to be planned before sourcing rather than checked afterwards.</p>"
  "<p>The EU applies strict maximum residue levels &mdash; the limit on tricyclazole in rice and the restrictions on ethylene oxide in spices have both caused widespread rejections across the industry. Meeting them means sourcing from growers on an appropriate spray schedule and testing the lot at an accredited laboratory before it is allocated to a container.</p>"
  "<p>We will tell you plainly if a product cannot be supplied compliantly for your market at the price being discussed.</p>"),
 ("Can you arrange third-party inspection?",
  "<p>Yes, and we encourage it. You may appoint your own inspection agency, or we will arrange one from the recognised international firms.</p>"
  "<p>Inspection happens before the container is sealed, not after. A certificate issued on a sealed container tells you nothing.</p>"),
]),

("Product quality", I_CHECK, [
 ("How do you ensure quality?",
  "<p>Four controls, in order:</p>"
  "<ul>"
  "<li>Sourcing only from growers, mills and units we have visited and assessed</li>"
  "<li>Lot-level laboratory testing against the parameters in your contract</li>"
  "<li>Third-party pre-shipment inspection before the container is sealed</li>"
  "<li>A retained reference sample from every consignment, so any dispute can be checked against what actually shipped</li>"
  "</ul>"),
 ("Can products be made to our specification?",
  "<p>Yes &mdash; that is the normal way we work. Grain length, moisture, broken percentage, calibre, curcumin content, ASTA colour, fabric construction, packing format: all of it is contracted rather than assumed.</p>"
  "<p>The more precisely you specify, the more accurate the quotation and the less room there is for disagreement on arrival. A vague enquiry gets a vague price.</p>"),
 ("What if goods arrive damaged or off-specification?",
  "<p>Tell us immediately, with photographs and, where the issue is measurable, an independent laboratory result.</p>"
  "<p>If the consignment does not meet the contracted specification, we resolve it &mdash; replacement, credit, or a negotiated allowance depending on the extent of the shortfall. That is why we retain reference samples and inspection records for every shipment.</p>"
  "<p>Transit damage where risk had already passed to you is an insurance claim rather than a supply dispute. We will provide whatever documentation your insurer needs to process it.</p>"),
 ("How are goods packed for export?",
  "<p>Packing is specified per product and per destination. Common formats are 25 kg and 50 kg woven polypropylene or jute bags for agricultural goods, vacuum or foil packing for spices and extracts, and cartons on pallets for textiles and handicrafts.</p>"
  "<p>Containers are inspected for cleanliness and moisture before stuffing, and desiccants are used on long routes where condensation is a risk. Fumigation is carried out before stuffing where the product or the destination requires it, and the certificate travels with the documents.</p>"),
]),
]


def chunks():
    src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    top = src[src.index("<!-- ================= TOP BAR"):src.index("<!-- ================= HERO")]
    foot = src[src.index("<!-- ================= FOOTER"):src.index('<script src="assets/vendor/three.min.js">')]
    return top, foot


def relink(t):
    """faq.html sits at the root, but the header it copies from index.html
    uses page-local anchors. Point them back at the homepage."""
    for a in ("tools", "clients"):
        t = t.replace('href="#%s"' % a, 'href="index.html#%s"' % a)
    t = t.replace('href="#products"', 'href="products.html"')
    t = t.replace('href="#process"', 'href="process.html"')
    t = t.replace('href="#contact"', 'href="contact.html"')
    t = t.replace('href="#top"', 'href="index.html"')
    t = t.replace('href="#network"', 'href="global-reach.html"')
    return t


def plain(html):
    """Strip tags for the JSON-LD answer text."""
    t = re.sub(r"<li>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t)
    t = (t.replace("&mdash;", "—").replace("&amp;", "&")
          .replace("&nbsp;", " ").replace("&quot;", '"'))
    return re.sub(r"\s+", " ", t).strip()


def build_kb():
    """Write the chat assistant's knowledge base from the same Q&A source,
    so the bot can never contradict the FAQ page."""
    entries = []
    for title, icon, qs in GROUPS:
        for q, a in qs:
            entries.append({"topic": title, "q": q, "a": plain(a)})

    js = ("/* GENERATED by build_faq.py — do not edit by hand. */\n"
          "window.ZS_KB = " + json.dumps(entries, ensure_ascii=False, indent=1) + ";\n")
    open(os.path.join(HERE, "assets", "js", "kb.js"), "w", encoding="utf-8").write(js)
    print("assets/js/kb.js — %d entries" % len(entries))


def build():
    top, foot = chunks()
    top, foot = relink(top), relink(foot)

    blocks = []
    schema = []
    for title, icon, qs in GROUPS:
        items = []
        for q, a in qs:
            items.append(
                '        <details class="zs__q">\n'
                '          <summary>%s</summary>\n'
                '          <div class="zs__q-body">%s</div>\n'
                '        </details>' % (q, a))
            schema.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": plain(a)},
            })
        blocks.append(
            '      <div class="zs__faq-group zs__rv">\n'
            '        <div class="zs__faq-head"><span aria-hidden="true">%s</span><h2>%s</h2></div>\n'
            '%s\n      </div>' % (icon, title, "\n".join(items)))

    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                     "mainEntity": schema}, indent=2, ensure_ascii=False)

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Frequently asked questions — ZS Exports &amp; Imports</title>
<meta name="description" content="Answers on minimum order quantities, Incoterms, payment terms, delivery timelines, certifications and quality control for buyers importing from ZS Exports &amp; Imports.">
<link rel="canonical" href="https://www.zsexim.com/faq">
<meta property="og:type" content="website">
<meta property="og:title" content="Frequently asked questions — ZS Exports &amp; Imports">
<meta property="og:description" content="MOQs, Incoterms, payment terms, timelines, certifications and quality control, answered.">
<meta property="og:url" content="https://www.zsexim.com/faq">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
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
    <span class="zs__pill">Help centre</span>
    <h1>Frequently asked <em>questions</em></h1>
    <p class="zs__lede" style="text-align:center">
      Order quantities, shipping terms, payment, timelines, certification and quality
      &mdash; the questions buyers actually ask us, answered without the sales gloss.
    </p>
    <p class="zs__crumb"><a href="index.html">Home</a> &nbsp;/&nbsp; FAQ</p>
  </div>
</section>

<section class="zs__section" style="padding-top:0">
  <div class="zs__wrap" style="max-width:900px">
%s
  </div>
</section>

<section class="zs__section zs__section--alt">
  <div class="zs__wrap">
    <div class="zs__cta zs__rv">
      <h2>Still have <em>questions</em>?</h2>
      <p>Ask the trade desk directly. Tell us the product, destination port and quantity, and you will have a firm quotation within 24 hours.</p>
      <div class="zs__cta-row">
        <a href="mailto:contact@zsexim.com" class="zs__btn zs__btn--solid">Email the trade desk <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        <a href="https://wa.me/918885896991" class="zs__btn zs__btn--ghost">Message on WhatsApp</a>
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
''' % (ld, top, "\n\n".join(blocks), foot)

    open(os.path.join(HERE, "faq.html"), "w", encoding="utf-8").write(html)
    print("faq.html — %d questions in %d groups" % (len(schema), len(GROUPS)))


if __name__ == "__main__":
    build()
    build_kb()
