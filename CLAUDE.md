# Misty Villas website — instructions for Claude

Eleventy static site. Source in `mistyvillas.in/` (rooms, rates, contacts in `data.json`). Push to `main` auto-deploys to GitHub Pages.

## When the owner asks to "build the site", "give me the ZIP" or "send to my IT/web guy"
Always do this, exactly, and deliver BOTH files with SendUserFile:
1. `git pull --ff-only origin main` (use the latest, the owner/CMS also commits).
2. Run `python3 scripts/package-zips.py /tmp/out` (it runs the build and creates both zips).
3. Send these two files:
   - `misty-villas-built-site.zip` — real build, clean URLs. This is the one to UPLOAD to hosting (root of mistyvillas.in).
   - `misty-villas-open-locally.zip` — relative links, opens by double-clicking `index.html` for preview. It also works on shared hosting, but gives `/index.html` style links.
4. Tell the owner in 3-4 bullets: send both to the IT person (preview with the local one, upload the built-site one); extract before opening; fonts/analytics need internet; repo link https://github.com/J2Alvin/Misty-Villas if he needs the source.

Do not commit the zips (`dist-zips/` is gitignored).

## Owner preferences
- Crisp bullet-point replies, about 150 words max, in chat.
- Prices use the "x99" style (one rupee less, e.g. 3399, 2799); "For N guests" wording; extra-person charge shown under each room.
- Owner usually wants changes pushed straight to `main`.
