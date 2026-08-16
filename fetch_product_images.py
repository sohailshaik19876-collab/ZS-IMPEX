#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Downloads every remote product image into assets/img/products/<slug>.jpg.

    python3 fetch_product_images.py
    python3 build_products.py

After this runs, the cards are served from your own domain: they load
faster, they cannot break when the source site is redeployed, and they work
offline. build_products.py automatically prefers the local file, so you do
not need to edit anything.
"""
import os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_products import PRODUCTS  # noqa: E402

OUT = os.path.join(HERE, "assets", "img", "products")
os.makedirs(OUT, exist_ok=True)

ok = skipped = failed = 0

for p in PRODUCTS:
    url = p.get("img")
    dest = os.path.join(OUT, p["slug"] + ".jpg")

    if not url:
        print("–  %-14s no remote URL configured" % p["slug"])
        skipped += 1
        continue

    if os.path.exists(dest):
        print("=  %-14s already downloaded" % p["slug"])
        skipped += 1
        continue

    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "image/avif,image/webp,image/jpeg,image/*,*/*;q=0.8",
        })
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        if len(data) < 2000:
            raise ValueError("response too small (%d bytes) — probably an error page" % len(data))
        with open(dest, "wb") as f:
            f.write(data)
        print("OK %-14s %6.0f KB" % (p["slug"], len(data) / 1024))
        ok += 1
    except Exception as e:
        print("!! %-14s %s" % (p["slug"], e))
        failed += 1

print("\n%d downloaded, %d skipped, %d failed" % (ok, skipped, failed))
if ok:
    print("Now run:  python3 build_products.py")
if failed:
    print("For any that failed, open the URL in a browser and save it as\n"
          "  assets/img/products/<slug>.jpg")
