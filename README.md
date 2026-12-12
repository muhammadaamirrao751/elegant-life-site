# Elegant Life website

This site updates itself. About every 6 hours a robot (GitHub Actions) checks the
Pinterest boards **Elegant Home Decor Ideas**, **Elegant Outfit Ideas & Fashion Tips** and **Elegant Beauty & Skincare Tips**.
When there are new pins, it:

1. downloads each new pin image,
2. finds its text cards and objects automatically and cuts them out,
3. builds the fly-in animation for it,
4. rebuilds `index.html` with the newest 6 pins,
5. saves the change, and GitHub Pages publishes it within a few minutes.

Nothing to do by hand. To update right now: **Actions → Update site from Pinterest → Run workflow**.

Settings (optional, in `.github/workflows/update.yml` as `env:`):
- `FEATURED_COUNT` – how many pins to show (default 6)
- `PINTEREST_USER` – Pinterest username (default raotraders429)

The six original pins were hand-tuned; their animations are kept as long as they are featured.
