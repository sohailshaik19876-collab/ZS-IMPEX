#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
index.html is the single source of truth for the top bar, header and footer.
This copies those blocks into the other hand-written pages, rewriting the
homepage anchors so they still work from a different page.

    python3 build_shared.py

Run this after editing the header or footer in index.html, then run
build_blog.py and build_faq.py so the generated pages pick it up too.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = ["about.html", "global-reach.html"]  # contact + products are generated

TOP_START = "<!-- ================= TOP BAR"
FOOT_START = "<!-- ================= FOOTER"


def slice_between(src, start, end):
    return src[src.index(start):src.index(end)]


def relink(t):
    """Homepage-local anchors -> explicit homepage links."""
    for a in ("tools", "clients"):
        t = t.replace('href="#%s"' % a, 'href="index.html#%s"' % a)
    t = t.replace('href="#products"', 'href="products.html"')
    t = t.replace('href="#process"', 'href="process.html"')
    t = t.replace('href="#contact"', 'href="contact.html"')
    t = t.replace('href="#network"', 'href="global-reach.html"')
    t = t.replace('href="#top"', 'href="index.html"')
    return t


def main():
    idx = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

    # everything from the top bar to the start of the hero
    top = idx[idx.index(TOP_START):idx.index("<!-- ================= HERO")]
    # footer through to the closing scripts
    foot = idx[idx.index(FOOT_START):idx.index('<script src="assets/vendor/three.min.js">')]

    top, foot = relink(top), relink(foot)

    for page in PAGES:
        path = os.path.join(HERE, page)
        s = open(path, encoding="utf-8").read()

        # Anchor on real markup, not on a comment. An earlier version looked
        # for the next section comment and wiped the whole body of any page
        # that did not have one.
        head_end = s.index("</header>") + len("</header>")
        old_top = s[s.index(TOP_START):head_end]

        old_foot_start = s.index(FOOT_START)
        old_foot_end = s.index("<script src=", old_foot_start)
        old_foot = s[old_foot_start:old_foot_end]

        new = s.replace(old_top, top.rstrip()).replace(old_foot, foot)

        # guard: a sync should never lose most of a page
        if len(new) < len(s) * 0.6:
            raise SystemExit("refusing to write %s — output shrank from %d to %d bytes"
                             % (page, len(s), len(new)))

        open(path, "w", encoding="utf-8").write(new)
        print("synced %s (%d bytes)" % (page, len(new)))


if __name__ == "__main__":
    main()
