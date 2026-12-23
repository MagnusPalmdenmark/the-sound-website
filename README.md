# thesound.dk

Website for THE SOUND, book one: North Zealand.

- `site/` is what Netlify publishes (see `netlify.toml`). Do not edit it by hand.
- `build/` holds the source: `content.py` (all English and Danish text), `build.py` (pages, sitemap, robots.txt, llms.txt), `src/` (CSS and JS), `static/` and `img/`.

To rebuild after a change: `python3 build/build.py site`, then commit both folders.

Never name the book's places on the website.
