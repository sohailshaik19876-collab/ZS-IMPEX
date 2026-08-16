#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds contact.html.

    python3 build_contact.py

Edit the lists below rather than the generated HTML.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700'
         '&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

COUNTRIES = ["United States","United Kingdom","United Arab Emirates","Saudi Arabia","Germany",
 "Netherlands","France","Italy","Spain","Canada","Australia","New Zealand","Singapore","Malaysia",
 "Japan","South Korea","Qatar","Kuwait","Oman","Bahrain","South Africa","Kenya","Nigeria","Egypt",
 "Brazil","Mexico","Turkey","Vietnam","Indonesia","India","Other"]

INCOTERMS = ["FOB — Free on Board","CFR — Cost and Freight","CIF — Cost, Insurance and Freight",
 "FCA — Free Carrier","CPT — Carriage Paid To","CIP — Carriage and Insurance Paid To",
 "DAP — Delivered at Place","DDP — Delivered Duty Paid","Not sure — please advise"]

PAYMENT = ["Advance TT (telegraphic transfer)","30% advance / 70% against BL",
 "50% advance / 50% against BL","Irrevocable LC at sight","Confirmed LC","Not sure — please advise"]

WHY = [
 "Quotation back within 24 hours, with Incoterms stated plainly",
 "Third-party inspection before the container is sealed",
 "Complete document set in your hands before the vessel sails",
 "A named point of contact, not a shared inbox",
 "Honest answer if we cannot supply your spec at your price",
]

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7">'
         '<circle cx="12" cy="12" r="9"/><path d="M8.4 12.3l2.5 2.5 4.7-5"/></svg>')
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')
WA_ICON = ('<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15L2 22l5.2-1.4A10 10 0 1012 2zm0 18a8 8 0 01-4.1-1.1l-.3-.2-3 .8.8-3-.2-.3A8 8 0 1112 20zm4.4-5.8c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.7.9-.3.2-.5 0a6.5 6.5 0 01-1.9-1.2 7.3 7.3 0 01-1.4-1.7c-.1-.2 0-.4.1-.5l.4-.4.2-.4v-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4 8.4 8.4 0 001.5.5 3.6 3.6 0 001.7.1 2.7 2.7 0 001.8-1.3 2.2 2.2 0 00.2-1.3c-.1-.1-.2-.2-.4-.3z"/></svg>')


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


def opts(items, indent=12):
    pad = " " * indent
    return "\n".join('%s<option>%s</option>' % (pad, i) for i in items)


def build():
    top, foot = chunks()
    top, foot = relink(top), relink(foot)
    why = "\n".join('          <li>%s<span>%s</span></li>' % (CHECK, w) for w in WHY)

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Contact — ZS Exports &amp; Imports</title>
<meta name="description" content="Send an export enquiry to ZS Exports &amp; Imports, Hyderabad. Tell us the product, destination port and quantity and you will have a firm quotation within 24 hours.">
<link rel="canonical" href="https://www.zsexim.com/contact">
<meta property="og:type" content="website">
<meta property="og:title" content="Contact — ZS Exports &amp; Imports">
<meta property="og:description" content="Send your specification, destination port and quantity. Firm quotation within 24 hours.">
<meta property="og:url" content="https://www.zsexim.com/contact">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">
%s
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.classList.add("js-anim");</script>
<script type="application/ld+json">
{
  "@context":"https://schema.org",
  "@type":"Organization",
  "name":"ZS Exports - Imports",
  "url":"https://www.zsexim.com/",
  "email":"contact@zsexim.com",
  "telephone":"+91-8885896991",
  "address":{"@type":"PostalAddress","streetAddress":"Opposite Duaa School, Attapur","addressLocality":"Hyderabad","addressRegion":"Telangana","postalCode":"500052","addressCountry":"IN"},
  "contactPoint":[{"@type":"ContactPoint","telephone":"+91-8885896991","contactType":"sales","areaServed":"Worldwide","availableLanguage":["en","hi","te","ur"]}]
}
</script>
</head>
<body>
%s

<!-- ================= PAGE HERO ================= -->
<section class="zs__phero" style="padding-bottom:0">
  <div class="zs__wrap">
    <span class="zs__eyebrow zs__eyebrow--c">Contact us</span>
    <h1>Get in <em>touch</em></h1>
    <p class="zs__lede" style="text-align:center">
      Tell us the product, the destination port and the quantity. You will have a firm
      quotation within 24 hours &mdash; not a brochure.
    </p>
    <p class="zs__crumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Contact</p>
  </div>
</section>

<!-- ================= CONTACT ================= -->
<section class="zs__section">
  <div class="zs__wrap zs__contact">

    <div class="zs__cinfo zs__rv">
      <h2>Contact information</h2>

      <div class="zs__cline">
        <span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a1 1 0 01-1.1 1A16 16 0 014 5.1 1 1 0 015 4z"/></svg></span>
        <div>
          <b>Phone &amp; WhatsApp</b>
          <a href="https://wa.me/918885896991" target="_blank" rel="noopener">WhatsApp &middot; +91 88858 96991</a>
          <a href="tel:+918885896991">Call &middot; +91 88858 96991</a>
          <a href="tel:+919912850600">Call &middot; +91 99128 50600</a>
        </div>
      </div>

      <div class="zs__cline">
        <span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 7l9 6 9-6"/></svg></span>
        <div>
          <b>Email</b>
          <a href="mailto:contact@zsexim.com">contact@zsexim.com</a>
        </div>
      </div>

      <div class="zs__cline">
        <span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s7-5.6 7-11a7 7 0 10-14 0c0 5.4 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg></span>
        <div>
          <b>Office</b>
          <p>Opposite Duaa School, Attapur,<br>Hyderabad, Telangana &ndash; 500052, India</p>
        </div>
      </div>

      <div class="zs__cline">
        <span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span>
        <div>
          <b>Hours</b>
          <p>Monday to Saturday, 10:00&ndash;19:00 IST<br>(GMT+5:30)</p>
        </div>
      </div>

      <div class="zs__why">
        <h3>Why partner with us</h3>
        <ul>
%s
        </ul>
      </div>

      <div class="zs__fx-mini" data-fx-widget data-fx-from="USD" data-fx-to="INR">
        <div class="zs__fx-mini-head">
          <span>Quick convert</span>
          <em data-fx="stamp">Loading&hellip;</em>
        </div>
        <div class="zs__fx-mini-row">
          <input type="number" data-fx="amount" value="5000" min="0" step="any" inputmode="decimal" aria-label="Amount">
          <select data-fx="from" aria-label="Convert from"></select>
          <div class="zs__fx-mini-out" data-fx="out">&mdash;</div>
          <select data-fx="to" aria-label="Convert to"></select>
        </div>
      </div>
    </div>

    <div class="zs__rv">
      <form class="zs__form" id="zsEnquiry" novalidate>
        <h2>Send us an enquiry</h2>
        <p class="zs__form-intro">Fields marked <i style="color:var(--gold);font-style:normal">*</i> are required. The more specific you are, the more accurate the quotation.</p>

        <div class="zs__form-grid">

          <div class="zs__field">
            <label for="f-product">Product <i>*</i></label>
            <input id="f-product" name="product" type="text" placeholder="e.g. Basmati rice 1121 sella, red chilli powder">
            <span class="zs__err">Please tell us which product you need.</span>
          </div>

          <div class="zs__field">
            <label for="f-quantity">Quantity</label>
            <input id="f-quantity" name="quantity" type="text" placeholder="e.g. 25 MT, one 20 ft container">
          </div>

          <div class="zs__field">
            <label for="f-incoterm">Shipping terms</label>
            <select id="f-incoterm" name="incoterm">
            <option value="">Select shipping terms</option>
%s
            </select>
          </div>

          <div class="zs__field">
            <label for="f-port">Destination port</label>
            <input id="f-port" name="port" type="text" placeholder="e.g. Jebel Ali, Rotterdam, Felixstowe">
          </div>

          <div class="zs__field zs__field--full">
            <label for="f-payment">Payment terms</label>
            <select id="f-payment" name="payment">
            <option value="">Select payment terms</option>
%s
            </select>
          </div>

          <div class="zs__field">
            <label for="f-company">Company name</label>
            <input id="f-company" name="company" type="text" placeholder="Your company">
          </div>

          <div class="zs__field">
            <label for="f-name">Contact person <i>*</i></label>
            <input id="f-name" name="name" type="text" placeholder="Your full name">
            <span class="zs__err">Please tell us who we are replying to.</span>
          </div>

          <div class="zs__field">
            <label for="f-country">Country <i>*</i></label>
            <select id="f-country" name="country">
            <option value="">Select country</option>
%s
            </select>
            <span class="zs__err">Destination country decides which certificates you need.</span>
          </div>

          <div class="zs__field">
            <label for="f-email">Email <i>*</i></label>
            <input id="f-email" name="email" type="email" placeholder="you@company.com" autocomplete="email">
            <span class="zs__err">Please enter a valid email address.</span>
          </div>

          <div class="zs__field zs__field--full">
            <label for="f-phone">Phone or WhatsApp <i>*</i></label>
            <input id="f-phone" name="phone" type="tel" placeholder="+971 50 123 4567" autocomplete="tel">
            <span class="zs__err">Please enter a reachable number, including country code.</span>
          </div>

          <div class="zs__field zs__field--full">
            <label for="f-message">Anything else</label>
            <textarea id="f-message" name="message" placeholder="Specification details, certifications required, target price, timeline&hellip;"></textarea>
          </div>

        </div>

        <div class="zs__form-actions">
          <button type="submit" class="zs__btn zs__btn--wa">%s Send via WhatsApp</button>
          <button type="button" id="zsSendMail" class="zs__btn zs__btn--ghost">Send by email %s</button>
        </div>

        <div class="zs__form-status" id="zsFormStatus" role="status" aria-live="polite"></div>

        <p class="zs__form-note">
          This form does not submit to a server. It builds your enquiry and opens WhatsApp or your
          mail app with it filled in, so you send it yourself and keep a copy. Nothing is stored on
          this site.
        </p>
      </form>
    </div>

  </div>
</section>
%s
<script src="assets/js/main.js"></script>
<script src="assets/js/kb.js"></script>
<script src="assets/js/chat.js"></script>
<script src="assets/js/currency.js"></script>
<script src="assets/js/contact.js"></script>
</body>
</html>
''' % (FONTS, top, why, opts(INCOTERMS), opts(PAYMENT), opts(COUNTRIES), WA_ICON, ARROW, foot)

    open(os.path.join(HERE, "contact.html"), "w", encoding="utf-8").write(html)
    print("contact.html rebuilt (%d bytes)" % len(html))


if __name__ == "__main__":
    build()
