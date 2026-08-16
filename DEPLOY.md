# How to publish this site

The site is plain HTML, CSS and JavaScript. There is **no build step and no
framework**. Whatever you do, the answer to "what is the build command?" is
*leave it empty*, and the answer to "what is the output directory?" is *leave
it empty* (the site is at the root of the folder).

Pick one of the three routes below. Route A is the fastest if you have never
deployed anything before.

---

## Route A — drag and drop (about 3 minutes, no GitHub, no terminal)

1. Unzip the folder so you have a folder called `zs-site` containing
   `index.html`.
2. Go to **vercel.com** and sign up (the free Hobby plan is enough).
3. Click **Add New… → Project**.
4. Choose the **Deploy** / drag-and-drop option and drop the `zs-site`
   **folder** in. Do not drop the zip; do not drop `index.html` on its own.
5. When it asks for a framework preset, choose **Other**. Leave build command
   and output directory blank.
6. Click **Deploy**. About thirty seconds later you get a live URL like
   `zs-site-abc123.vercel.app`.

Downside: to update the site you repeat the drag and drop. Route B fixes that.

---

## Route B — GitHub, then Vercel (recommended)

This is worth the extra ten minutes. After it is set up, publishing a change
is one `git push` and Vercel redeploys automatically.

### 1. Put the code on GitHub

Install [GitHub Desktop](https://desktop.github.com) if you do not want to use
the terminal:

1. Open GitHub Desktop → **File → New Repository**.
2. Name it `zs-exports-site`. For "Local path", choose the folder that
   *contains* `zs-site`.
3. Actually simpler: **File → Add Local Repository**, pick the `zs-site`
   folder, and click **create a repository** when it says it is not one.
4. Click **Publish repository**. Untick "Keep this code private" if you want,
   it makes no difference to Vercel.

Or with the terminal, from inside the `zs-site` folder:

```bash
git init
git add .
git commit -m "ZS Exports and Imports website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/zs-exports-site.git
git push -u origin main
```

### 2. Connect Vercel

1. **vercel.com → Add New… → Project**.
2. **Import Git Repository**, pick `zs-exports-site`, click **Import**.
3. Framework preset: **Other**. Build command: **empty**. Output directory:
   **empty**. Install command: **empty**.
4. **Deploy**.

From now on, every push to `main` redeploys the live site automatically.

### 3. Point the domain at it

1. In the Vercel project: **Settings → Domains → Add**.
2. Enter `zsexim.com`, then add `www.zsexim.com` as well.
3. Vercel shows you the DNS records to create. Go to wherever the domain is
   registered (GoDaddy, Namecheap, BigRock, etc.) and add them:
   - An **A record** for `@` pointing to the IP Vercel gives you, **or** the
     nameserver change it suggests
   - A **CNAME** for `www` pointing to `cname.vercel-dns.com`
4. DNS takes anywhere from a few minutes to a few hours. Vercel issues the
   HTTPS certificate automatically once it resolves.

---

## Route C — Claude Code (what you said you'd use)

```bash
cd zs-site
claude
```

Then work normally. Three things worth telling Claude in your first message:

1. `index.html` is the single source of truth for the header and footer.
2. After changing anything, run `python3 build_all.py`.
3. `python3 -m http.server 8000` to preview at `http://localhost:8000`.

To get it onto GitHub from inside Claude Code, ask it to run:

```bash
git init && git add . && git commit -m "ZS Exports and Imports website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/zs-exports-site.git
git push -u origin main
```

Then follow Route B step 2 to connect Vercel.

---

## Route C (detail) — Claude Code

If you want to keep editing the site with Claude Code:

```bash
cd zs-site
claude
```

Then ask it to do what you need. Useful things to know:

- The site is static; open `index.html` in a browser, or run
  `python3 -m http.server 8000` and visit `http://localhost:8000` to preview
  with the correct relative paths.
- After editing the header or footer in `index.html`, run:
  ```bash
  python3 build_shared.py   # copies header/footer into about, global-reach, contact
  python3 build_blog.py     # regenerates blog.html + blog/*.html + sitemap
  python3 build_faq.py      # regenerates faq.html + the chatbot knowledge base
  ```
  Or all three at once: `python3 build_all.py`
- Commit and push, and Vercel deploys it.

---

## After it is live — checklist

- [ ] Open the site on a phone as well as a laptop
- [ ] Tap the WhatsApp button and confirm it opens a chat to **+91 88858 96991**
- [ ] Tap the email button and confirm it opens a mail draft to
      **contact@zsexim.com**
- [ ] Open the chat assistant, ask "minimum order quantity", check it answers
- [ ] Submit the contact form and confirm the WhatsApp message is pre-filled
- [ ] Check the currency converter shows *live* rates, not the
      "indicative rates" fallback (if it shows the fallback, the rate API is
      blocked or down — it is not a bug in the site)
- [ ] Click every item in the top navigation
- [ ] Submit `https://www.zsexim.com/sitemap.xml` in
      [Google Search Console](https://search.google.com/search-console)

## Things still to fill in

- Testimonial names on the homepage are placeholders (Rafael Moreira,
  Jonas Richter, Fahad Al-Otaibi) — swap for real buyers once you have
  permission to quote them
- One product photo missing: oilseeds
- The certification list should only include what ZS actually holds
- Product photography — the cards currently show emoji tiles
- IEC and GSTIN numbers, if you want them shown in the top bar
