# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

slowatcoding.com: a single static page listing Abhishek Sawant's open-source personal projects (each hosted on a `*.slowatcoding.com` subdomain). `PRODUCT.md` is the product brief and is binding: read it before changing content or design. Key rules from it:

- One page only. It is a project index, not a portfolio (that lives at abhisawant.me).
- Every claim must be traceable to a project's README or live page. Never invent metrics, stars, store listings or live links (Squoosh must be labelled as a fork of GoogleChromeLabs/squoosh).
- Projects are ranked in three tiers (Flagship / Mid-size / Ease of life, listed in `PRODUCT.md`) and every layout shows the hierarchy visually, never as text: A sizes the launcher tiles and directory rows by tier, B inverts flagship rows and steps the row type size down, C sizes windows by tier and inverts flagship title bars. Do not put the tier names (or any "flagship" sticker, heading or tag) on the page.
- Each project shows two actions: open the live app, read the source.
- Visual language is glass, documented in `DESIGN.md`: one ground and one ink per theme, no accent colour, Grenze Gotisch display behind three.js glass objects, frosted rounded panels, Bricolage + Martian Mono. Everything is self-hosted: add no third-party requests.

## Build

`index.html` is **generated and committed**. Never edit it by hand; edit `src/` and rebuild:

```powershell
python src/build.py
```

No dependencies, no tests, no linter. To preview, open `index.html` directly or serve the repo root with any static server (`python -m http.server`). Append `?layout=a|b|c` to force a layout.

## Architecture

Three source files are inlined as one ES module (three.js is vendored in `assets/vendor/`, mapped by an import map; upgrading it means a new versioned folder): `src/glass.js` (the renderer, from a third-party CodePen; keep its credit and leave its shaders alone), `src/models.js` (one 3D object per project; chess loads the pen author's knight) and `src/glass-stage.js` (places them in each layout). It is progressive: without it, headings and icons still show. The theme toggle lives in `src/app.js`.

The page ships three alternative layouts and picks one at random on every load (nothing stored).

- `src/layouts/{a,b,c}.html` are each a **standalone, previewable HTML page** (own `<head>`, `<style>`, `<main id="main">`). `build.py` extracts only the `<style>` block and the `<main id="main">` contents from each.
- `build.py` scopes each layout's CSS under `.lay-a` / `.lay-b` / `.lay-c` with a small hand-written CSS parser (`scope()`). Rules on `body`, `html`, `.site-head` and `:root` are **dropped** during scoping, so per-layout page background lives in the `extra` block in `build.py` (`body:has(.lay-x)`). `@media`/`@supports` are recursed into; other at-rules pass through unscoped.
- Layout A is rendered into `#layout` directly; B and C go into `<template id="t-b">` / `<template id="t-c">`. A tiny inline `<head>` script sets `html[data-layout]`; `src/app.js` (inlined into the page) swaps in the chosen template, initialises the draggable windows for layout C, and sets `data-ready` (the layout is hidden until then).
- Shared chrome comes from partials `src/_head.html`, `_foot.html`, `_banner.html` (satirical cookie dialog, dismissal kept in `localStorage`) and `_sprite.html` (SVG icon sprite). Shared styles/tokens are in `assets/shared.css` (served as a separate file, not scoped).
- `build.py` also generates all `<head>` SEO meta and the JSON-LD graph. The `APPS` list in `build.py` feeds only the JSON-LD; it is not the source of the visible cards.
- A post-pass adds `target="_blank" rel="noopener"` to every external `<a href="http...">` that lacks a `target`.

### Adding or changing a project

Project data is duplicated; update every place:
0. A model in `src/models.js` under the same id as its sprite glyph.
1. The cards in each of `src/layouts/a.html`, `b.html`, `c.html`, placed in the right tier group with that tier's modifier class (A: `tile--flag`/`tile--small`, `row--flag`/`row--small`; B: `entry--flag`/`--mid`/`--small`; C: `win--flag`/`--mid`/`--small`). Layout A also lists names in the marquee and needs a `#r-<id>:checked` rule for the panel; layout C windows are absolutely positioned per project in its desktop media query.
2. `APPS` in `src/build.py` (JSON-LD).
3. The project names in the meta description / keywords / og / twitter strings in `src/build.py`.
4. `PRODUCT.md` project list and tiers.
5. The "Eight …" project count in each layout's intro copy, if the number changes.

Then run `python src/build.py` and commit the regenerated `index.html`.

## Deploy

`.github/workflows/deploy.yml` uploads the repo root as-is to a cPanel host over FTPS on every push to `master` (no build step in CI, which is why `index.html` must be committed). `src/`, `.claude/`, `.impeccable/`, `PRODUCT.md` and `CLAUDE.md` are excluded from upload; `.htaccess` additionally 404s those paths and handles https/www redirects, caching and security headers. A new top-level file that should not be public must be added to both the workflow `exclude` list and `.htaccess`.
