# Website maintenance

This repository hosts Yuxin Li's personal homepage.

- Public site: https://cx300-fh.github.io/
- Publishing source: `main` branch, `/docs` folder (GitHub Pages). Pushing to `main` publishes.
- The pages are plain HTML written by `build.py`. Text content lives in the dictionaries at the top of that file; the look lives in `docs/assets/site.css`; the desk interactions live in `SITE_JS` inside `build.py`.

To change the site, edit `build.py` (or the stylesheet), then run:

```sh
python3 build.py
```

It rewrites the HTML pages in `docs/`. Images, fonts, the film and the PDFs stay where they are, under `docs/assets/`. Commit and push.

Notes

- The two blog articles under `docs/blog/<slug>/` are still the pages built from the earlier `website/` source, together with `docs/_next/`, `docs/interactives/`, `docs/images/` and `docs/interactions.js`. Do not delete those folders.
- `website/` is the earlier source and is no longer what the homepage is built from. The workflow `.github/workflows/build-pages.yml` rebuilds `docs/` from `website/` and deletes everything else in `docs/` whenever a file under `website/` changes. Do not edit `website/` or run that workflow unless you mean to go back to the earlier site.
- Object photographs, prints and postcards on the desk are public-domain or CC0 images; sources are listed at `/credits/`.
