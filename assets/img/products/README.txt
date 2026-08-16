PRODUCT PHOTOGRAPHY — drop-in folder
====================================

Put eight JPGs here with these exact filenames and they will appear on
products.html automatically. No code change needed.

CURRENT STATE
  Seven divisions (agricultural, spices, pulses, fmcg, textiles,
  handicrafts, herbal) are currently loading their image from a remote URL
  set in build_products.py.
  Those filenames are Vite content hashes and will change the next time
  that site is rebuilt, at which point the images stop loading and the
  cards fall back to the designed panel.

  To make them permanent, from the project root run:

      python3 fetch_product_images.py
      python3 build_products.py

  That downloads each one into this folder with the right filename.
  build_products.py always prefers a local file over the remote URL, so
  nothing else needs editing.

  If the download fails (some hosts block scripted requests), open each URL
  in a browser, right-click, Save image as, and save it here as <slug>.jpg.

  One division (oilseeds) has no image yet.

  agricultural.jpg    rice, grain, sacks
  spices.jpg          turmeric, chilli, whole spices
  pulses.jpg          lentils, chickpea, dal
  oilseeds.jpg        groundnut, sesame, oil
  fmcg.jpg            packaged food, retail jars
  textiles.jpg        cotton fabric, garments
  handicrafts.jpg     brass, wood, artisan goods
  herbal.jpg          herbs, mortar and pestle, extracts

Specification
  - Landscape, 4:3 aspect ratio
  - 1200 x 900 px is plenty; larger just slows the page down
  - Save as JPEG, quality ~80, aim for under 250 KB each
  - Darker images sit better against the black theme; the card puts a
    gradient over the bottom so the title stays readable

Until a file is added, the card shows a designed gold-on-black panel
instead. The page never displays a broken image.

WHERE TO GET THEM
  1. Best: photograph the actual goods. Real product shots outperform
     stock with B2B buyers, and they are yours to use forever.
  2. Licensed stock: Adobe Stock, iStock, Shutterstock, Alamy.
  3. Free but check the licence each time: Unsplash, Pexels, Pixabay.

DO NOT copy images from another exporter's website. They are almost
certainly licensed to that company, not to ZS, and hotlinking to their
server breaks the moment they redeploy.
