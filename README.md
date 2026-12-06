# Evgeniy — UI/UX Designer · Portfolio

Personal portfolio site: a home page with project cards and a separate case-study page for each project.
Plain HTML + CSS + a little JavaScript, no build step and no dependencies.

**Live:** enable GitHub Pages (Settings → Pages → Deploy from branch `main` / root) and the site opens at `https://<owner>.github.io/<repo>/`.

The header links back to the hub at `https://evgeniydesignwork.github.io/` (logo and home icon) and has a switcher
to the other portfolios: Graphic (`/graphic-portfolio/`), Motion (`/motion/`) and UI/UX (this site).

## Structure

```
index.html      the whole site: styles, markup and scripts
img/            screenshots and previews (JPEG)
  bd_*          BigDeal Partners case
  lb_*          Lubit Casino case
  cp_*          Capico case
  wg_*          Wagibet case
  rv_*          Rave case
fonts/          Inter + Inter Display, subset to Latin + Cyrillic (WOFF2, OFL licence)
```

## Pages

Pages are sections of `index.html`, switched by the URL hash:

| URL        | Section                         |
|------------|---------------------------------|
| `#` / `#work` | Home — hero, project cards, contact |
| `#bigdeal` | Case 01 — BigDeal Partners landing |
| `#lubit`   | Case 02 — Lubit Casino MVP       |
| `#capico`  | Case 03 — Capico marketing site  |
| `#wagibet` | Case 04 — Wagibet casino & sportsbook |
| `#rave`    | Case 05 — Rave online casino      |

Routing works with JavaScript (`data-view` + `.on`) and without it (CSS `:target`), so the page also renders in preview apps that do not run scripts (e.g. iOS Quick Look).

## Adding a case

1. Put screenshots in `img/` with a short prefix (e.g. `xx_hero.jpg`).
2. Copy one `<article class="case" id="…" data-view="…">` block and change the content.
3. Add a card (`<a class="pcard" href="#…">`) in the **Selected work** list.
4. Add the id to `var views={…}` in the routing script and update the `Case NN / NN` counters and **Next case** links.

## Type system

All sizes come from CSS variables at the top of `index.html` — don't use literal `px` font sizes.

| Token | Size | Use |
|---|---|---|
| Display | fitted to grid width, max 104px | hero and footer statements (`.fit`) |
| `--h1` | 40 → 72px | case title |
| `--h2` | 30 → 44px | section title |
| `--h3` | 24px | card and block titles |
| `--h4` | 18px | step captions, small card titles |
| `--h5` | 12px | labels, eyebrows, captions, tags |
| `--lead` / `--body` / `--meta` | 18 / 16 / 14px | text |

Accent colour: `--accent: #ff3b0d`.

## Single-file version

To send the portfolio as one file (images and fonts embedded), run from the repo root:

```bash
python3 build_single.py   # writes Evgeniy_portfolio.html
```

## Contact

Telegram — [@evgencreative](https://t.me/evgencreative)
