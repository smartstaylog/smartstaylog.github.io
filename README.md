# SmartStayLog

Numbers-first hotel reviews and budget-luxury travel guides across Asia.
Live at **https://smartstaylog.github.io** — hosted free on GitHub Pages, built by Jekyll on every push to `main`.

## Publishing a new post (the whole process)

1. Add a Markdown file to `_posts/` named `YYYY-MM-DD-some-english-slug.md`.
   The slug becomes the URL: `_posts/2027-01-10-mercure-bali-legian-review.md`
   → `https://smartstaylog.github.io/mercure-bali-legian-review/`
2. Start the file with this front matter and write the body below it:

```yaml
---
layout: post
title: "Mercure Bali Legian Review: 5 Nights for ..."
description: "One or two sentences, 150 characters or fewer. This is the Google snippet."
date: 2027-01-10 09:00:00 +0900
category: Hotel Reviews      # Hotel Reviews | City Guides | Points & Loyalty | Family Travel
country: Indonesia
stayed: "Jan 17–22, 2027"
reading_time: 7
image: /assets/images/mercure-legian-room.jpg      # card + hero image (landscape, 1600px wide)
image_alt: "Description of the photo for screen readers and Google Images"
image_caption: "Optional caption under the hero image."
cta_label: "Check Live Rates on Trip.com"
cta_url: "https://www.trip.com/..."               # ← affiliate link goes here
cta_note: "Optional small line under the button."
---
```

3. Put photos in `assets/images/`, resized to about 1600 px on the long edge and saved as JPEG
   (quality ~84) under lower-case English file names with hyphens. Always write `alt` text.
4. Commit and push to `main`. GitHub Pages rebuilds in about 30–60 seconds and the post appears
   on the home page, in the sitemap and at its own URL automatically. Nothing else to edit.

## Writing rules that keep the site credible

- Every number comes from a real booking: rate with taxes, points applied, amount charged at the desk.
- Prices in the local currency of the stay, with a USD conversion in brackets.
- No invented facilities, ratings or quotes. If something was not checked, say it was not checked.
- Affiliate links carry `rel="sponsored"` (the post template adds it) and the page keeps its disclosure.

## Structure

```
_config.yml            site title, URL, permalink scheme, defaults
index.html             home page (layout: home)
about.md               /about/
disclosure.md          /disclosure/  (affiliate disclosure)
404.html               custom not-found page
robots.txt             crawler rules + sitemap reference
sitemap.xml            generated from pages and posts (Liquid, no plugin)
_posts/                one Markdown file per post — this is the publishing surface
_layouts/
  default.html         <head>, header, footer, SEO + Open Graph + JSON-LD
  home.html            hero + post grid
  post.html            article template, hero image, CTA button, disclosure
  page.html            static pages
assets/
  css/style.css        the whole design, one file
  images/              photos (JPEG, ~1600 px)
  favicon.svg
```

## Local preview (optional)

```bash
gem install jekyll   # once
jekyll serve         # http://127.0.0.1:4000
```

GitHub Pages builds with its own Jekyll, so no Gemfile or workflow file is required or wanted.
