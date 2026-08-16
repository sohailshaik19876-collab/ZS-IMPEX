# -*- coding: utf-8 -*-
"""Article source for the ZS blog. Edit here, then run build_blog.py."""

ARTICLES = [
{
 "slug": "incoterms-2020-explained",
 "title": "Incoterms 2020 explained: FOB, CIF, CFR and when to use each",
 "cat": "Trade Knowledge",
 "icon": "🚢",
 "date": "2026-06-18",
 "date_label": "18 Jun 2026",
 "read": "8 min read",
 "tags": ["Shipping", "Incoterms", "Contracts"],
 "excerpt": "The eleven Incoterms rules decide who pays freight, who carries the risk, and at exactly which point it transfers. Getting the choice wrong is what turns a profitable order into an argument.",
 "featured": True,
 "body": """
<p>Every quotation we issue names an Incoterm. It is not decoration. That three-letter code decides who books the vessel, who pays the freight, who insures the cargo, and — the part that causes most disputes — the precise moment risk passes from seller to buyer.</p>

<p>The current edition is <strong>Incoterms 2020</strong>, published by the International Chamber of Commerce. You will still see contracts referencing Incoterms 2010, and that is legally fine as long as the contract says which edition applies. What you should not do is write "FOB" with no year and no named place, because that phrase alone does not tell anyone where risk transfers.</p>

<h2>The eleven rules, split two ways</h2>

<p>Seven rules work for any mode of transport, including road, rail, air and multimodal container movements:</p>

<ul>
<li><strong>EXW</strong> — Ex Works. Buyer collects from the seller's premises and does everything after that.</li>
<li><strong>FCA</strong> — Free Carrier. Seller delivers to a carrier the buyer names.</li>
<li><strong>CPT</strong> — Carriage Paid To. Seller pays carriage to the destination, risk passes earlier.</li>
<li><strong>CIP</strong> — Carriage and Insurance Paid To. As CPT, plus insurance.</li>
<li><strong>DAP</strong> — Delivered at Place. Seller delivers, buyer clears import.</li>
<li><strong>DPU</strong> — Delivered at Place Unloaded. The only rule where the seller unloads.</li>
<li><strong>DDP</strong> — Delivered Duty Paid. Seller does everything, including import duty.</li>
</ul>

<p>Four rules apply only to sea and inland waterway transport:</p>

<ul>
<li><strong>FAS</strong> — Free Alongside Ship.</li>
<li><strong>FOB</strong> — Free on Board.</li>
<li><strong>CFR</strong> — Cost and Freight.</li>
<li><strong>CIF</strong> — Cost, Insurance and Freight.</li>
</ul>

<div class="zs__callout">
A point that trips up a lot of first-time importers: <strong>FOB, CFR and CIF are for bulk and breakbulk cargo, not containers.</strong> Under FOB, risk passes when goods are placed on board the vessel. But a container is handed over at a terminal days before loading, and the seller has no control over it in the interim. For containerised cargo the ICC recommends FCA, CPT and CIP instead. In practice FOB is still used constantly for containers out of India — just understand what you are agreeing to.
</div>

<h2>The three you will actually be quoted</h2>

<table>
<tr><th>Rule</th><th>Seller pays</th><th>Risk passes</th><th>Insurance</th></tr>
<tr><td><strong>FOB</strong></td><td>Inland haulage, export clearance, loading on board</td><td>On board the vessel at the named load port</td><td>Buyer's problem</td></tr>
<tr><td><strong>CFR</strong></td><td>All of the above plus ocean freight to destination</td><td>Still on board at the load port</td><td>Buyer's problem</td></tr>
<tr><td><strong>CIF</strong></td><td>All of the above plus marine insurance</td><td>Still on board at the load port</td><td>Seller buys it, buyer claims on it</td></tr>
</table>

<p>Read that risk column again. Under CFR and CIF the seller pays freight all the way to your port, but risk transferred back at the origin port. If the vessel is lost mid-ocean, the goods were legally yours when it happened. That is exactly why CIF exists — the seller buys insurance in the buyer's favour.</p>

<h3>What CIF insurance actually covers</h3>

<p>Under Incoterms 2020, CIF requires only <strong>Institute Cargo Clauses (C)</strong> — a restricted, named-perils cover. It is not all-risk. If you want broader protection, either specify Clauses (A) in the contract or arrange your own cover and buy on CFR. CIP, by contrast, was raised to Clauses (A) as the default in the 2020 edition.</p>

<h2>Choosing in practice</h2>

<ul>
<li><strong>Buy FOB</strong> if you have a freight forwarder you trust and decent rates. You control the routing and see the real freight cost.</li>
<li><strong>Buy CFR or CIF</strong> if you are new to the lane, shipping smaller volumes, or would rather have one landed number to work with.</li>
<li><strong>Buy DAP or DDP</strong> if you want the goods at your door and are willing to pay for the convenience. Be careful with DDP — the seller becomes responsible for import duties and, in some countries, for tax registrations they cannot legally hold.</li>
<li><strong>Avoid EXW</strong> for international trade. The buyer becomes responsible for export clearance in a country where they usually have no standing to file it.</li>
</ul>

<h2>Write it properly</h2>

<p>An Incoterm is incomplete without a named place and an edition. Write:</p>

<p><strong>"CIF Jebel Ali, Incoterms 2020"</strong> — not "CIF Dubai" and not "CIF" alone.</p>

<p>For FCA, FOB and FAS, name the origin point. For CFR, CIF, CPT, CIP, DAP, DPU and DDP, name the destination point. Be specific: a port, a terminal, an address. "CIF Germany" is not a delivery term, it is the beginning of a dispute.</p>
"""
},
{
 "slug": "lc-vs-tt-payment-terms",
 "title": "Payment terms in international trade: LC versus TT",
 "cat": "Trade Knowledge",
 "icon": "💳",
 "date": "2026-05-27",
 "date_label": "27 May 2026",
 "read": "6 min read",
 "tags": ["Payments", "LC", "Banking"],
 "excerpt": "A letter of credit protects both sides and costs both sides. A telegraphic transfer is cheap and fast but asks someone to go first. Which one fits depends on order value and how long you have known each other.",
 "featured": False,
 "body": """
<p>Payment terms are negotiated on every order, and the negotiation is really about one question: who carries the risk of the other party not performing? The seller worries about shipping goods and not being paid. The buyer worries about paying and not receiving goods, or receiving the wrong ones.</p>

<h2>Telegraphic transfer</h2>

<p>A TT is a bank wire. It is cheap — typically a modest flat fee — and it settles in a day or two. There is no bank checking documents, which means no bank protecting either party.</p>

<p>In practice it is structured as a split:</p>

<ul>
<li><strong>30% advance, 70% against scanned bill of lading.</strong> The most common arrangement for established relationships. The seller has enough deposit to cover procurement, the buyer releases the balance once proof of shipment exists.</li>
<li><strong>50/50</strong> for a first order with an unknown counterparty.</li>
<li><strong>100% advance</strong> for small trial orders and sample shipments, where the LC cost would exceed the order value.</li>
</ul>

<div class="zs__callout">
The 70% balance should be paid against the <strong>scanned</strong> bill of lading, with originals couriered on receipt. If the buyer holds original documents before paying, they can collect the cargo. If the seller holds them after being paid, they can hold the cargo hostage. The scan-then-release sequence is what keeps that balanced.
</div>

<h2>Letter of credit</h2>

<p>An LC — properly a documentary credit — is an undertaking by the buyer's bank to pay the seller, provided the seller presents documents that comply exactly with the credit's terms. Most are issued subject to <strong>UCP 600</strong>, the ICC rules that govern how banks handle them.</p>

<p>The important thing to understand is that banks deal in documents, not goods. The bank never inspects the cargo. It checks whether your paperwork matches what the credit demanded. If the credit says "Basmati Rice 1121 Sella" and your invoice says "Basmati Rice 1121 Steam", that is a discrepancy, and the bank can refuse to pay even though the goods are perfectly good.</p>

<h3>What it costs</h3>

<p>The buyer pays issuance and amendment fees to their bank. The seller pays advising, negotiation and often confirmation fees. Between them it commonly runs to a meaningful percentage of the order value, and the buyer's credit line is tied up for the duration. On a 20-foot container of pulses, the fees can eat a visible share of the margin. On a 200-tonne order, they are noise.</p>

<h3>Where LCs go wrong</h3>

<ul>
<li><strong>Discrepancies.</strong> A large share of first presentations are rejected on first pass. Almost always trivial — a spelling difference, a missing certificate, a late shipment date.</li>
<li><strong>Impossible conditions.</strong> Credits sometimes require documents the seller cannot obtain, such as an inspection certificate signed by the buyer, which hands the buyer a veto over payment.</li>
<li><strong>Tight windows.</strong> If the credit allows 21 days for presentation and your phytosanitary certificate takes 10, you have less room than you think.</li>
</ul>

<p>Ask for a draft of the credit before it is issued. Read it against what you can actually produce. Amendments after issuance cost money and delay shipment.</p>

<h2>A rough guide</h2>

<table>
<tr><th>Situation</th><th>Sensible terms</th></tr>
<tr><td>Sample or trial order</td><td>100% advance TT</td></tr>
<tr><td>First container, new buyer</td><td>50% advance, 50% against BL copy</td></tr>
<tr><td>Repeat buyer, moderate value</td><td>30/70 TT</td></tr>
<tr><td>Large order, new buyer</td><td>Irrevocable LC at sight</td></tr>
<tr><td>Buyer in a country with transfer restrictions</td><td>Confirmed LC</td></tr>
</table>

<p>A <strong>confirmed</strong> LC adds a second bank, usually in the seller's country, guaranteeing payment independently of the issuing bank. It costs more and is worth it when the issuing bank is small, unfamiliar, or sits in a jurisdiction with currency controls.</p>

<h2>What we do</h2>

<p>ZS works on advance TT and LC at sight. We will quote either. For a first order we usually suggest a split TT on a single container — it keeps the cost of finding out whether we are a good fit as low as possible for both sides.</p>
"""
},
{
 "slug": "exporting-basmati-rice",
 "title": "Exporting basmati rice: grain specifications and destination rules",
 "cat": "Product Guide",
 "icon": "🌾",
 "date": "2026-05-09",
 "date_label": "9 May 2026",
 "read": "7 min read",
 "tags": ["Rice", "Quality", "Compliance"],
 "excerpt": "Basmati is a defined product with measurable specifications, not a marketing adjective. Here is what buyers should be asking for on the spec sheet, and the pesticide limits that decide whether a consignment clears at destination.",
 "featured": False,
 "body": """
<p>Basmati is one of the few agricultural exports where the product definition is written down and testable. That is good news for buyers: you can specify precisely what you want and verify it on arrival.</p>

<h2>What makes rice basmati</h2>

<p>India's food regulator, the FSSAI, notified standards for basmati rice that set out measurable criteria. The headline ones:</p>

<ul>
<li><strong>Average grain length</strong> of the milled grain — 6.61 mm or more for traditional basmati.</li>
<li><strong>Length-to-breadth ratio</strong> of at least 3.5.</li>
<li><strong>Cooked elongation ratio</strong> of at least 1.5 — the grain must roughly grow by half again when cooked.</li>
<li>Characteristic aroma, attributable to the compound 2-acetyl-1-pyrroline.</li>
</ul>

<p>Alongside the traditional variety sit the evolved varieties, of which <strong>1121</strong> is the best known and the most exported. It produces exceptionally long grain and is what most Gulf and European buyers mean when they say basmati.</p>

<h2>Reading a specification sheet</h2>

<p>A serious basmati spec should state, at minimum:</p>

<table>
<tr><th>Parameter</th><th>Typical export spec</th></tr>
<tr><td>Variety</td><td>1121, Pusa, or traditional</td></tr>
<tr><td>Processing</td><td>Raw, steam, sella (parboiled), or golden sella</td></tr>
<tr><td>Average grain length</td><td>Stated in mm, e.g. 8.30 mm minimum</td></tr>
<tr><td>Moisture</td><td>Typically 12–14% maximum</td></tr>
<tr><td>Broken grain</td><td>Stated as a percentage, e.g. 1% or 2% maximum</td></tr>
<tr><td>Damaged / discoloured</td><td>Percentage maximum</td></tr>
<tr><td>Foreign matter</td><td>Percentage maximum, usually near zero</td></tr>
<tr><td>Crop year</td><td>Matters for aroma and cooking behaviour</td></tr>
</table>

<h3>Raw, steam and sella</h3>

<p><strong>Raw</strong> is milled without heat treatment — best aroma, most fragile grain, highest breakage. <strong>Steam</strong> is lightly steamed before milling, which hardens the grain and reduces breakage while keeping the grain white. <strong>Sella</strong> is parboiled: soaked, steamed and dried before milling. It gives a firm, separate grain that holds up in biryani and bulk catering, and it is what most Gulf buyers order. <strong>Golden sella</strong> is the same process taken further, producing the amber colour.</p>

<h2>The part that stops containers</h2>

<div class="zs__callout">
Most basmati rejections at destination are not about grain length. They are about pesticide residues. The European Union sets a maximum residue level for <strong>tricyclazole</strong> — a fungicide widely used in Indian paddy — at 0.01 mg/kg, the default limit for substances with no established MRL. That is effectively a zero-tolerance threshold, and it has caught a great many consignments.
</div>

<p>If you are shipping to the EU or UK, residue testing is not optional and it cannot be done after loading. The workable sequence is:</p>

<ul>
<li>Source from growers who follow a documented spray schedule appropriate to the destination market.</li>
<li>Test the lot at an accredited laboratory <strong>before</strong> allocating it to a container.</li>
<li>Attach the residue report to the shipping documents so the importer's authority sees it on arrival.</li>
</ul>

<p>Other destinations have their own limits, and they change. The EU publishes its MRLs in a public database; the Gulf states, the US and Australia each maintain separate regimes. Confirm the current limits for your specific destination before the crop is bought, not after.</p>

<h2>Documentation for a rice consignment</h2>

<ul>
<li>Commercial invoice and packing list</li>
<li>Bill of lading</li>
<li>Certificate of origin</li>
<li>Phytosanitary certificate, issued by the plant quarantine authority</li>
<li>Fumigation certificate where the destination requires it</li>
<li>Laboratory analysis covering the agreed parameters and the relevant residues</li>
<li>Pre-shipment inspection certificate where the buyer or the LC calls for one</li>
</ul>

<h2>Packing</h2>

<p>Standard export packing is 5, 10, 20 or 25 kg woven polypropylene or jute bags, or non-woven bags for retail-facing markets. A 20-foot container typically loads around 25 tonnes of bagged rice depending on the bag size and stuffing pattern. Private label — your artwork, your bag — is normal at reasonable volumes, but factor in the lead time for printed bags.</p>
"""
},
{
 "slug": "indian-spices-global-market",
 "title": "Indian spices in the global market: what buyers are asking for",
 "cat": "Market Insights",
 "icon": "🌶️",
 "date": "2026-04-21",
 "date_label": "21 Apr 2026",
 "read": "6 min read",
 "tags": ["Spices", "Market", "Quality"],
 "excerpt": "Turmeric buyers ask for curcumin percentages. Chilli buyers ask for ASTA colour and Scoville. The market has moved from commodity trading to specification trading, and sourcing has to keep up.",
 "featured": False,
 "body": """
<p>India produces a very large share of the world's spices, and for a long time that trade ran on relationships and visual inspection. It does not any more. The buyers placing repeat orders now specify measurable parameters and expect a lab report against them.</p>

<h2>Turmeric: it is about curcumin</h2>

<p>Turmeric is bought on <strong>curcumin content</strong>, expressed as a percentage. Ordinary commercial turmeric sits at the low end; the varieties grown for the extract trade run considerably higher. Lakadong turmeric from Meghalaya has built a reputation on unusually high curcumin, and buyers now ask for it by name.</p>

<p>Two markets, two sets of requirements:</p>

<ul>
<li><strong>Culinary buyers</strong> care about colour, aroma, moisture and cleanliness. Finger versus bulb matters, and so does polish.</li>
<li><strong>Extraction and nutraceutical buyers</strong> care almost entirely about curcumin percentage and heavy metals. Appearance is close to irrelevant.</li>
</ul>

<h2>Chilli: colour and heat, measured separately</h2>

<p>Two independent numbers describe a chilli, and confusing them causes real problems:</p>

<ul>
<li><strong>ASTA colour value</strong> measures the intensity of the red pigment. Higher means a deeper colour in the finished dish.</li>
<li><strong>Scoville heat units</strong> measure pungency.</li>
</ul>

<p>They are not correlated. Byadgi chilli from Karnataka is prized for high colour and modest heat — it is what goes into paprika-style applications and colour extraction. Guntur chilli from Andhra Pradesh delivers heat. A buyer who orders "red chilli powder" without stating either number is going to be surprised by what arrives.</p>

<h2>The compliance issue that reshaped the trade</h2>

<div class="zs__callout">
Since 2020, European authorities have issued a substantial number of alerts on spices and spice-containing products for <strong>ethylene oxide</strong> residues. ETO is used as a fumigant to control microbial load; it is banned for food use in the EU and the applicable limit is at the detection threshold. The alerts triggered widespread recalls and forced exporters to change how they treat product for microbial reduction.
</div>

<p>The compliant alternative is <strong>steam sterilisation</strong>, which reduces microbial counts without a chemical residue. It costs more and it is gentler on volatile aroma compounds than it used to be, but it is the only route for EU-facing product. Any exporter quoting you spices for Europe should be able to state clearly how the microbial reduction was done.</p>

<p>Alongside ETO, the standing requirements are:</p>

<ul>
<li><strong>Aflatoxin</strong> limits — particularly relevant for chilli, nutmeg and paprika</li>
<li><strong>Pesticide residues</strong> against the destination's MRL list</li>
<li><strong>Heavy metals</strong> — lead in particular, historically an adulteration route in ground turmeric</li>
<li><strong>Salmonella</strong> — absence in a stated sample size</li>
</ul>

<h2>Whole versus ground</h2>

<p>Whole spice travels better. It holds aroma longer, is harder to adulterate, and lets the buyer control the grind. Ground spice is more convenient and commands a better price per kilo, but it oxidises faster and invites questions about what else is in the bag. Most serious importers buy whole and grind at destination; retail-facing buyers take ground under their own label.</p>

<h2>What to put in your enquiry</h2>

<p>An enquiry that gets a fast, accurate quotation contains: the spice and variety, whole or ground, the specification numbers you need (curcumin, ASTA, SHU, moisture, volatile oil), your destination country, sterilisation method required, packing format, and quantity. Without the destination we cannot tell you whether the lot is compliant, and without the specification we are guessing at your price point.</p>
"""
},
{
 "slug": "organic-certification-for-export",
 "title": "Organic certification for export: NPOP, NOP and the EU regime",
 "cat": "Compliance",
 "icon": "🌿",
 "date": "2026-03-30",
 "date_label": "30 Mar 2026",
 "read": "7 min read",
 "tags": ["Organic", "Certification", "Compliance"],
 "excerpt": "Organic is a legal claim, not a description. Each destination market recognises its own certification scheme, and a certificate that satisfies one may not satisfy another.",
 "featured": False,
 "body": """
<p>Calling a product organic in an export market is a regulated claim. You cannot make it because the farmer did not spray. You make it because a body accredited by the destination market's authority has inspected the operation, audited the records, and issued a certificate — and because you can trace the specific lot back through that system.</p>

<h2>Three schemes that matter</h2>

<h3>NPOP — India</h3>

<p>The National Programme for Organic Production is India's scheme, administered under APEDA. Indian exporters certify under NPOP through an accredited certification body. NPOP covers the farm, the processing unit and the trader, and issues transaction certificates against specific consignments.</p>

<h3>NOP — United States</h3>

<p>The National Organic Program is run by the USDA. Product sold as organic in the US must be certified to NOP standards. The USDA's Strengthening Organic Enforcement rule tightened import oversight considerably, adding requirements around import certificates and traceability through the supply chain.</p>

<h3>EU organic regulation</h3>

<p>The EU's organic framework was overhauled by Regulation (EU) 2018/848, which replaced the earlier regime and moved third-country imports toward a compliance model. Imports require a Certificate of Inspection issued through the EU's TRACES system, tied to the specific consignment.</p>

<div class="zs__callout">
<strong>Do not assume equivalence.</strong> Arrangements between countries recognising each other's organic certification exist, but their scope is limited, they carry conditions, and they change. An NPOP certificate does not automatically make product saleable as organic in every market. Before you commit to an organic order, confirm with your certification body and with APEDA what is currently accepted in your specific destination for your specific product category.
</div>

<h2>What certification actually involves</h2>

<ul>
<li><strong>Conversion period.</strong> Land must be managed organically for a defined period before its output can be sold as organic — commonly two to three years depending on the crop and scheme. Product from land still in conversion is sold as "in-conversion", at a lower premium.</li>
<li><strong>Inspection.</strong> An annual on-site audit, plus unannounced inspections.</li>
<li><strong>Records.</strong> Field histories, input purchase records, harvest logs, storage records, processing batch records. If it is not written down, it did not happen.</li>
<li><strong>Segregation.</strong> Organic and conventional lots must be physically separated through storage, transport and processing, with cleaning protocols documented between runs.</li>
<li><strong>Transaction certificates.</strong> Issued per consignment. This is the document that ties the shipment in front of you to the certified operation behind it.</li>
</ul>

<h2>The traceability chain</h2>

<p>A buyer's auditor will want to walk backwards from the bag in the warehouse to the field. That means every link needs a document:</p>

<ul>
<li>Farm certificate and field register</li>
<li>Harvest and procurement records tied to a lot number</li>
<li>Processing unit certificate and batch records</li>
<li>Storage records showing segregation</li>
<li>Transaction certificate for the consignment</li>
<li>Certificate of Inspection or import certificate for the destination</li>
</ul>

<p>Break any link and the claim fails, however genuinely organic the farming was.</p>

<h2>Is it worth it</h2>

<p>Organic commands a premium, but the premium varies enormously by product and market — substantial for herbal extracts and specialty spices, thinner for bulk commodities. Against that sit certification fees, the conversion period, lower yields, and the administrative burden of maintaining records.</p>

<p>Our practical view: organic makes sense when you have a buyer who has committed to volumes at an agreed premium, or when the product is one where organic is effectively the entry ticket to the segment — herbal and ayurvedic ingredients being the clearest example. Certifying speculatively, without a buyer, is an expensive way to find out what the market will pay.</p>
"""
},
{
 "slug": "pulses-market-outlook",
 "title": "Pulses: what importers should watch this season",
 "cat": "Market Insights",
 "icon": "🫘",
 "date": "2026-03-12",
 "date_label": "12 Mar 2026",
 "read": "5 min read",
 "tags": ["Pulses", "Market", "Sourcing"],
 "excerpt": "Pulses pricing moves on monsoon performance, government stock policy and a handful of competing origins. Understanding what drives the number helps you time an order instead of chasing it.",
 "featured": False,
 "body": """
<p>India is both the world's largest producer and the world's largest consumer of pulses, which makes it an unusual origin: domestic demand sets the floor under the export price, and policy can move that floor without much notice.</p>

<h2>What actually moves the price</h2>

<ul>
<li><strong>Monsoon performance.</strong> Kharif pulses — mainly tur and urad — depend on the south-west monsoon. Rabi pulses, chickpea above all, depend on residual soil moisture and winter conditions. A weak monsoon shows up in prices months before it shows up in harvest data.</li>
<li><strong>Government policy.</strong> Minimum support prices, buffer stock releases, and periodic adjustments to import duties all move the domestic market, and the export price follows.</li>
<li><strong>Competing origins.</strong> Canada, Australia, Myanmar, Russia and several East African countries supply overlapping products. When Australian chickpea has a strong year, Indian kabuli faces a ceiling.</li>
<li><strong>Currency.</strong> Rupee movement changes the landed cost for a dollar-denominated buyer without anything happening to the crop at all.</li>
</ul>

<h2>The products, and who buys them</h2>

<table>
<tr><th>Pulse</th><th>Also called</th><th>Main export destinations</th></tr>
<tr><td>Chickpea (kabuli)</td><td>Garbanzo</td><td>Europe, Middle East, North America</td></tr>
<tr><td>Chickpea (desi)</td><td>Bengal gram, chana</td><td>South Asia diaspora markets, Middle East</td></tr>
<tr><td>Pigeon pea</td><td>Tur, arhar, toor dal</td><td>East Africa, Caribbean, diaspora markets</td></tr>
<tr><td>Green gram</td><td>Moong</td><td>Middle East, South East Asia</td></tr>
<tr><td>Black gram</td><td>Urad</td><td>Diaspora markets worldwide</td></tr>
<tr><td>Red lentil</td><td>Masoor</td><td>Middle East, North Africa</td></tr>
</table>

<p>For kabuli chickpea, <strong>calibre</strong> is the pricing variable that matters most. Size is quoted in count per ounce or in millimetres, and larger calibres carry a clear premium. A buyer who specifies only "kabuli chickpea" without a calibre is leaving the most important number off the enquiry.</p>

<h2>Quality parameters to specify</h2>

<ul>
<li><strong>Purity</strong> — percentage, after machine cleaning and colour sorting</li>
<li><strong>Moisture</strong> — typically 12–14% maximum depending on the pulse</li>
<li><strong>Foreign matter and admixture</strong> — percentage maximums</li>
<li><strong>Damaged, shrivelled and weevilled grain</strong> — percentage maximums</li>
<li><strong>Calibre</strong> — for chickpea, non-negotiable</li>
<li><strong>Crop year</strong> — older stock cooks differently and discounts accordingly</li>
</ul>

<div class="zs__callout">
Pulses are prone to <strong>infestation in transit</strong>, and a container that leaves clean can arrive otherwise if it sits at a hot transhipment port. Fumigation before stuffing is standard, and the certificate should travel with the documents. For long routes, ask about the fumigant used and whether the destination accepts it — some countries have restrictions on specific treatments.
</div>

<h2>Timing an order</h2>

<p>Kharif pulses arrive in the market from roughly October, rabi pulses from around March. Prices are typically softest in the weeks following peak arrivals and firm through the lean period before the next harvest. If your requirement is predictable, contracting around arrival rather than in the lean months is usually the cheaper decision.</p>

<p>None of that is a forecast. Arrival-season pricing can be upended by a policy announcement or a strong crop in a competing origin. What it is, is a sensible default that beats buying whenever you happen to run out.</p>
"""
},
]

CATEGORIES = ["All", "Trade Knowledge", "Market Insights", "Compliance", "Product Guide"]
