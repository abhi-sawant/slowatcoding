# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Plain static HTML/CSS (user's choice). Single page, no build step required. Prototypes are static HTML; the chosen one is optimised afterwards.

## Users

Developers, curious visitors, and people who land on a subdomain (e.g. finio.slowatcoding.com) and want to find the maker. They arrive at slowatcoding.com to discover what Abhishek has built, try the live apps, or read the source on GitHub.

## Product Purpose

slowatcoding.com is Abhishek Sawant's pen name in code: a single page that lists his personal, open-source projects so they can be discovered from the root domain. It is not a portfolio. The professional portfolio lives at https://abhisawant.me/ and holds all personal and professional information. This page lists personal projects only. One page, nothing more.

## Positioning

A maker's index, not a résumé. Every entry is a real, open-source project the author built for himself, most of it local-first, offline-capable and privacy-respecting, hosted on subdomains of the same domain.

## Operating Context

The root domain currently hosts nothing. The author spins up many subdomains for PWAs and backends. Projects are open source on GitHub (github.com/abhi-sawant). Social handle on Instagram and X: slowpankha.

## Capabilities and Constraints

Projects to list (name, live URL, repo, facts taken from each README / live page):

- **Combust**: http://combust.slowatcoding.com/ , github.com/abhi-sawant/combust. Fuel tracker for motorcycles: fill-ups, mileage, cost, fully offline. React + TypeScript + Vite, with a backend (cloud account and two-way sync optional).
- **Bookmark**: https://bookmark.slowatcoding.com/ , github.com/abhi-sawant/bookmark. Local-first link saving for Android and web (PWA). Share a URL, metadata fetched automatically, no telemetry. Kotlin + Jetpack Compose, Vite + React, PHP + MySQL sync API.
- **Finio**: https://finio.slowatcoding.com/ , github.com/abhi-sawant/finio. Privacy-first personal finance tracker in the browser, INR-native, offline, no account, no tracking, optional end-to-end-encrypted backup.
- **Tree**: https://tree.slowatcoding.com/ , github.com/abhi-sawant/tree. Family Tree Generator: local-first canvas tree builder, exports JSON, CSV, PNG/PDF, GEDCOM and a printable family book. IndexedDB, installable PWA.
- **Squoosh**: https://squoosh.slowatcoding.com/ , github.com/abhi-sawant/squoosh. A fork of GoogleChromeLabs/squoosh (Apache-2.0), self-hosted. Must be labelled as a fork. The user wrote "Sqoosh" in the brief; the subdomain and repo are "squoosh".
- **Games**: https://games.slowatcoding.com/ , github.com/abhi-sawant/games. Offline puzzle, board and card games (Sudoku, Minesweeper, 2048, Tic-tac-toe and dozens more). Installable PWA, also ships as an Android app via Capacitor.
- **Scrappy**: https://scrappy.slowatcoding.com/ , github.com/abhi-sawant/scrappy. Carousel maker: scrapbook templates designed as one continuous panorama, exported as 1080-wide PNG slides (1:1 or 4:5) for Instagram carousels; photos stay on device (IndexedDB). Vanilla JS installable PWA.
- **Chess Stats**: https://chess.slowatcoding.com/ , github.com/abhi-sawant/chess. A private home for all your chess games: import from Chess.com, Lichess or any PGN, see where you win and lose, review games with Stockfish 19 on device, train on 5.6 million Lichess puzzles. Runs and stores everything in the browser, no account needed (optional account only for sync), no analytics, installable and offline. Replaces the retired Chess Review extension, which is no longer listed.

Tiers (stated by the user, binding). They are internal names for hierarchy only and must never appear as text on the site; each layout shows the hierarchy through size, colour and order alone:
- **Flagship**: Finio, Chess Stats.
- **Mid-size**: Combust, Bookmark.
- **Ease of life**: Tree, Squoosh, Games, Scrappy.

Constraints: single page; list should be easy to extend as projects are added; a new project must be given a tier.

## Brand Commitments

Neobrutalist, in the same visual language as https://abhisawant.me/ (binding, stated by the user): cobalt field, hard ink borders and offset shadows, zero radius, stickers and tape, Bricolage + Martian Mono, loud palette (cobalt, mint, pink, yellow, lavender, sky, coral on paper/night). The name "slowatcoding" and the handle "slowpankha" are the identity. The pen-name framing is the author's own.

## Evidence on Hand

Real project names, URLs, repos and README descriptions (above). Absent: screenshots, user counts, stars (all repos currently 0 stars), testimonials, licences other than Squoosh's Apache-2.0. Do not fabricate metrics.

## Product Principles

1. The projects are the page; the author appears only as a pen name and a link out.
2. Every claim is traceable to a README or live page.
3. Two actions per project, always clear: open the live app, read the source.
4. Extending the list should mean adding one entry, not redesigning.

## Accessibility & Inclusion

Not specified beyond baseline: readable contrast on the loud palette, keyboard-reachable links, reduced-motion respected.
