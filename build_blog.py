#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rebuilds blog.html and every page under blog/ from _content/articles.py.

    python3 build_blog.py

Header and footer markup is lifted from index.html so the pages can never
drift out of sync with the rest of the site.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "_content"))
from articles import ARTICLES, CATEGORIES  # noqa: E402

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700'
         '&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

ICON_CAL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">'
            '<rect x="3" y="5" width="18" height="16" rx="1"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>')
ICON_CLK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">'
            '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>')
ICON_PEN = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">'
            '<circle cx="12" cy="8" r="3.5"/><path d="M4.5 20a7.5 7.5 0 0115 0"/></svg>')
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')


def chunks():
    """Pull the shared top bar / header and footer out of index.html."""
    src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    top = src[src.index("<!-- ================= TOP BAR"):src.index("<!-- ================= HERO")]
    foot = src[src.index("<!-- ================= FOOTER"):src.index('<script src="assets/vendor/three.min.js">')]
    return top, foot


def relink(t, depth):
    """Rewrite homepage anchors for a page that is `depth` folders down."""
    up = "../" * depth
    pairs = [
        ('href="#top"', 'href="%sindex.html"' % up),
        ('href="#products"', 'href="%sproducts.html"' % up),
        ('href="#process"', 'href="%sprocess.html"' % up),
        ('href="#tools"', 'href="%sindex.html#tools"' % up),
        ('href="#clients"', 'href="%sindex.html#clients"' % up),
        ('href="#contact"', 'href="%scontact.html"' % up),
        ('href="#network"', 'href="%sglobal-reach.html"' % up),
    ]
    for a, b in pairs:
        t = t.replace(a, b)
    if depth:
        for page in ("about.html", "global-reach.html", "blog.html", "faq.html", "contact.html", "products.html", "process.html", "index.html"):
            t = t.replace('href="%s"' % page, 'href="%s%s"' % (up, page))
            t = t.replace('href="%s%s%s"' % (up, up, page), 'href="%s%s"' % (up, page))
        t = t.replace('href="assets/', 'href="%sassets/' % up)
        t = t.replace('src="assets/', 'src="%sassets/' % up)
    return t


def meta(a, author=True):
    out = ['<span>%s %s</span>' % (ICON_CAL, a["date_label"]),
           '<span>%s %s</span>' % (ICON_CLK, a["read"])]
    if author:
        out.append('<span>%s ZS Trade Desk</span>' % ICON_PEN)
    return '<div class="zs__meta">%s</div>' % "".join(out)


# ----------------------------------------------------------------- listing
def build_listing(top, foot):
    top, foot = relink(top, 0), relink(foot, 0)
    feat = next(a for a in ARTICLES if a.get("featured"))

    filters = "\n".join(
        '        <button class="zs__filter%s" data-cat="%s">%s</button>'
        % (" is-on" if c == "All" else "", c, c) for c in CATEGORIES)

    cards = []
    for a in ARTICLES:
        tags = "".join('<span>%s</span>' % t for t in a["tags"])
        cards.append('''      <article class="zs__post" data-cat="%s" data-search="%s">
        <div class="zs__post-ico" aria-hidden="true">%s</div>
        <span class="zs__post-cat">%s</span>
        <h3><a href="blog/%s.html">%s</a></h3>
        <p>%s</p>
        <div class="zs__tags">%s</div>
        <div class="zs__post-foot"><span>%s</span><span>%s</span></div>
      </article>''' % (
            a["cat"],
            (a["title"] + " " + a["excerpt"] + " " + " ".join(a["tags"]) + " " + a["cat"]).lower().replace('"', ""),
            a["icon"], a["cat"], a["slug"], a["title"], a["excerpt"], tags,
            a["date_label"], a["read"]))

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trade insights &amp; market news — ZS Exports &amp; Imports</title>
<meta name="description" content="Practical articles on Incoterms, payment terms, organic certification, spice and rice specifications, and pulses market conditions, written for importers buying from India.">
<link rel="canonical" href="https://www.zsexim.com/blog">
<meta property="og:type" content="website">
<meta property="og:title" content="Trade insights &amp; market news — ZS Exports &amp; Imports">
<meta property="og:description" content="Practical export trade articles for importers buying from India.">
<meta property="og:url" content="https://www.zsexim.com/blog">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">
%s
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.classList.add("js-anim");</script>
</head>
<body>
%s
<!-- ================= BLOG HERO ================= -->
<section class="zs__phero">
  <div class="zs__wrap">
    <span class="zs__pill">Knowledge hub</span>
    <h1>Trade insights &amp; <em>market news</em></h1>
    <p class="zs__lede" style="text-align:center">
      Practical articles on shipping terms, payment structures, certification and
      product specifications &mdash; written for people who actually buy containers.
    </p>

    <div class="zs__search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
      <input type="search" id="zsBlogSearch" placeholder="Search articles…" aria-label="Search articles">
    </div>

    <div class="zs__filters" id="zsBlogFilters">
%s
    </div>
  </div>
</section>

<!-- ================= FEATURED ================= -->
<section class="zs__section" style="padding-top:0">
  <div class="zs__wrap">
    <div class="zs__feat zs__rv">
      <div class="zs__feat-art" aria-hidden="true">%s</div>
      <div class="zs__feat-body">
        <span class="zs__post-cat">Featured &middot; %s</span>
        <h3><a href="blog/%s.html">%s</a></h3>
        <p>%s</p>
        %s
        <a class="zs__readmore" href="blog/%s.html">Read article %s</a>
      </div>
    </div>
  </div>
</section>

<!-- ================= ALL ARTICLES ================= -->
<section class="zs__section zs__section--alt" style="padding-top:0">
  <div class="zs__wrap">
    <div class="zs__head--c zs__rv" style="padding-top:calc(var(--sec) * 0.8)">
      <span class="zs__eyebrow zs__eyebrow--c">Archive</span>
      <h2 class="zs__h2">All <em>articles</em></h2>
    </div>

    <div class="zs__posts" id="zsPosts">
%s
    </div>

    <div class="zs__empty" id="zsNoPosts" hidden>No articles match that search. Try a different term or clear the filter.</div>
  </div>
</section>

<!-- ================= CTA ================= -->
<section class="zs__section">
  <div class="zs__wrap">
    <div class="zs__cta zs__rv">
      <h2>Have a question we have <em>not covered</em>?</h2>
      <p>Ask the trade desk directly. If it is a good question we will probably turn the answer into an article.</p>
      <div class="zs__cta-row">
        <a href="mailto:contact@zsexim.com" class="zs__btn zs__btn--solid">Email the trade desk %s</a>
        <a href="https://wa.me/918885896991" class="zs__btn zs__btn--ghost">Message on WhatsApp</a>
      </div>
    </div>
  </div>
</section>
%s
<script src="assets/js/main.js"></script>
<script src="assets/js/kb.js"></script>
<script src="assets/js/chat.js"></script>
<script src="assets/js/blog.js"></script>
</body>
</html>
''' % (FONTS, top, filters, feat["icon"], feat["cat"], feat["slug"], feat["title"],
       feat["excerpt"], meta(feat), feat["slug"], ARROW, "\n".join(cards), ARROW, foot)

    open(os.path.join(HERE, "blog.html"), "w", encoding="utf-8").write(html)
    print("blog.html")


# ---------------------------------------------------------------- articles
def build_articles(top, foot):
    os.makedirs(os.path.join(HERE, "blog"), exist_ok=True)
    top_a, foot_a = relink(top, 1), relink(foot, 1)

    for i, a in enumerate(ARTICLES):
        nxt = ARTICLES[(i + 1) % len(ARTICLES)]
        tags = "".join('<span>%s</span>' % t for t in a["tags"])
        desc = re.sub(r"\s+", " ", a["excerpt"]).replace('"', "&quot;")

        html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — ZS Exports &amp; Imports</title>
<meta name="description" content="%s">
<link rel="canonical" href="https://www.zsexim.com/blog/%s">
<meta property="og:type" content="article">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="https://www.zsexim.com/blog/%s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060505">
%s
<link rel="stylesheet" href="../assets/css/styles.css">
<script>document.documentElement.classList.add("js-anim");</script>
<script type="application/ld+json">
{
  "@context":"https://schema.org",
  "@type":"Article",
  "headline":"%s",
  "datePublished":"%s",
  "author":{"@type":"Organization","name":"ZS Exports - Imports"},
  "publisher":{"@type":"Organization","name":"ZS Exports - Imports"},
  "mainEntityOfPage":"https://www.zsexim.com/blog/%s"
}
</script>
</head>
<body>
%s
<section class="zs__phero" style="padding-bottom:0">
  <div class="zs__wrap">
    <span class="zs__pill">%s</span>
    <h1 style="font-size:clamp(2rem,4.6vw,3.2rem);max-width:20ch">%s</h1>
    %s
    <p class="zs__crumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="../blog.html">Blog</a> &nbsp;/&nbsp; %s</p>
  </div>
</section>

<section class="zs__section">
  <div class="zs__wrap">
    <article class="zs__article">
%s
      <div class="zs__tags" style="margin-top:36px">%s</div>

      <div class="zs__article-foot">
        <a class="zs__readmore" href="../blog.html">&larr;&nbsp; All articles</a>
        <a class="zs__readmore" href="%s.html">Next: %s %s</a>
      </div>
    </article>
  </div>
</section>

<section class="zs__section zs__section--alt">
  <div class="zs__wrap">
    <div class="zs__cta zs__rv">
      <h2>Need a quotation on <em>this product</em>?</h2>
      <p>Send your specification, destination port and target quantity. You will have a firm quotation within 24 hours.</p>
      <div class="zs__cta-row">
        <a href="mailto:contact@zsexim.com" class="zs__btn zs__btn--solid">Email the trade desk %s</a>
        <a href="https://wa.me/918885896991" class="zs__btn zs__btn--ghost">Message on WhatsApp</a>
      </div>
    </div>
  </div>
</section>
%s
<script src="../assets/js/main.js"></script>
<script src="../assets/js/kb.js"></script>
<script src="../assets/js/chat.js"></script>
</body>
</html>
''' % (a["title"], desc, a["slug"], a["title"], desc, a["slug"], FONTS,
       a["title"], a["date"], a["slug"], top_a, a["cat"], a["title"],
       meta(a), a["cat"], a["body"].strip(), tags, nxt["slug"], nxt["title"], ARROW,
       ARROW, foot_a)

        open(os.path.join(HERE, "blog", a["slug"] + ".html"), "w", encoding="utf-8").write(html)
        print("blog/%s.html" % a["slug"])


def build_sitemap():
    urls = ["", "about", "global-reach", "blog"] + ["blog/" + a["slug"] for a in ARTICLES]
    body = "\n".join(
        '  <url><loc>https://www.zsexim.com/%s</loc></url>' % u for u in urls)
    open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % body)
    print("sitemap.xml")


if __name__ == "__main__":
    top, foot = chunks()
    build_listing(top, foot)
    build_articles(top, foot)
    build_sitemap()
