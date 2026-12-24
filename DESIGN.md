---
name: slowatcoding glass
description: One ground, one ink, huge gothic lettering bent by real glass.
colors:
  ground-light: "#edecf2"
  ink-light: "#16151a"
  muted-light: "#4d4a58"
  ground-dark: "#0e0d12"
  ink-dark: "#edecf2"
  muted-dark: "#b4b1c0"
typography:
  display:
    fontFamily: "Grenze Gotisch, Bricolage, serif"
    fontWeight: 600
  body:
    fontFamily: "Bricolage, system-ui, sans-serif"
    fontSize: "1.0625rem"
    lineHeight: 1.5
  address:
    fontFamily: "Martian, ui-monospace, monospace"
    fontSize: "0.75rem"
rounded:
  tile: "16px"
  panel: "24px"
  pill: "99px"
---

## Overview

The project names are the scenery and glass is the lens. The page is quiet and monochrome so that the only colour is what refraction produces. Adapted from Alessandro Moschetti's QPC Glass Marquee.

## Colors

Each theme has a ground, an ink and a muted ink. Nothing else: no accent. Panels are translucent white (light) or translucent slate (dark), defined as `--glass` and `--glass-strong` in `assets/shared.css`. Importance is shown by inverting ground and ink.

## Typography

Grenze Gotisch for names, headings and the scrolling lettering. Bricolage for anything read as a sentence. Martian Mono only for addresses, tags and data.

The mark is `Sc` in Grenze Gotisch, ink on the dark ground with a red and cyan edge standing in for dispersion. The share image shows it in real glass. Redraw with `python src/brand/make.py`.

## Elevation

A frosted panel is a blur, a hairline rim, a top highlight and one soft offset shadow. No hard offset shadows, no coloured glows.

## Components

- Buttons are pills: solid ink for Open, glass for Source.
- Glass stage: `clamp(8rem, min(46vh, 62vw), 34rem)` lettering at 80px/s, text behind the object; refraction 0.35, blur 0.05, aberration 0.4, z-radius 0.5, spin 15°/s, tilt 6°.
- Theme toggle: sun and moon cross-fade; follows the system until the visitor chooses.

## Do's and Don'ts

- Do keep body text on a frosted panel or clear of the lettering.
- Do keep the page complete when WebGL or the CDN is unavailable.
- Don't add accent colours, stickers, tape or hard borders.
- Don't change the shader code; tune parameters instead.
