import pathlib, re
d = pathlib.Path(__file__).parent
out = d.parent

def read(n): return (d / n).read_text(encoding='utf-8')

def scope(css, prefix):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res, i = [], 0
    while True:
        j = css.find('{', i)
        if j < 0: break
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while depth:
            c = css[k]
            depth += (c == '{') - (c == '}')
            k += 1
        body = css[j + 1:k - 1]
        i = k
        if head.startswith('@media') or head.startswith('@supports'):
            res.append(f"{head} {{\n{scope(body, prefix)}\n}}")
        elif head.startswith('@'):
            res.append(f"{head} {{{body}}}")
        elif head in ('body', 'html', '.site-head', ':root'):
            continue
        else:
            sel = ', '.join(f"{prefix} {s.strip()}" for s in head.split(','))
            res.append(f"{sel} {{{body}}}")
    return '\n'.join(res)

layouts, styles = {}, []
for key in 'abc':
    src = read(f'layouts/{key}.html')
    css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
    styles.append(f"/* ===== layout {key} ===== */\n" + scope(css, f'.lay-{key}'))
    layouts[key] = re.search(r'<main id="main">(.*?)</main>', src, re.S).group(1).strip()

extra = """
/* ===== chrome ===== */
html[data-layout]:not([data-ready]) #layout { visibility: hidden; }
"""

# three.js is vendored in assets/vendor; our own modules are inlined as one, so there are no extra cached files
MODULE = """import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
""" + "\n".join(
    re.sub(r'^(import [^\n]*\n|export \{[^}]*\};\n?)', '', read(n), flags=re.M).replace('\nexport ', '\n')
    for n in ('glass.js', 'models.js', 'glass-stage.js'))
THREE_DIR = "./assets/vendor/three-0.187.0"
IMPORTMAP = '{"imports":{"three":"%s/build/three.module.min.js","three/addons/":"%s/addons/"}}' % (THREE_DIR, THREE_DIR)
import hashlib
CSS_V = hashlib.sha1((out / 'assets' / 'shared.css').read_bytes()).hexdigest()[:8]

import json
APPS = [
 ("Finio","https://finio.slowatcoding.com/","https://github.com/abhi-sawant/finio","FinanceApplication","Personal finance that stays on your device. Accounts, budgets, goals and loans in rupees, no sign-up, no tracking."),
 ("Chess Stats","https://chess.slowatcoding.com/","https://github.com/abhi-sawant/chess","GameApplication","A private home for all your chess games: import from Chess.com, Lichess or any PGN, see where you win and lose, review games with Stockfish 19 on your device and train on Lichess puzzles. No account needed, no analytics."),
 ("Combust","https://combust.slowatcoding.com/","https://github.com/abhi-sawant/combust","LifestyleApplication","A fuel tracker for your motorcycle. Log fill-ups, watch mileage and cost, fully offline."),
 ("Bookmark","https://bookmark.slowatcoding.com/","https://github.com/abhi-sawant/bookmark","UtilitiesApplication","Local-first link saving for Android and the web, with metadata fetched for you and no telemetry."),
 ("Tree","https://tree.slowatcoding.com/","https://github.com/abhi-sawant/tree","LifestyleApplication","A family tree generator with export to JSON, CSV, PNG, PDF, GEDCOM and a printable family book. Data stays in the browser."),
 ("Squoosh","https://squoosh.slowatcoding.com/","https://github.com/abhi-sawant/squoosh","MultimediaApplication","Fork of GoogleChromeLabs/squoosh: make images smaller with high-quality codecs, right in the browser."),
 ("Games","https://games.slowatcoding.com/","https://github.com/abhi-sawant/games","GameApplication","Offline puzzle, board and card games in one place: Sudoku, Minesweeper, 2048, Tic-tac-toe and dozens more. Installable PWA and Android app."),
 ("Scrappy","https://scrappy.slowatcoding.com/","https://github.com/abhi-sawant/scrappy","MultimediaApplication","Photo-dump carousel maker: pick a scrapbook template, drop in your photos and export slides that line up into one continuous collage when you swipe. Photos never leave your device.")
]
person = {"@type":"Person","@id":"https://slowatcoding.com/#author","name":"Abhishek Sawant","alternateName":"slowatcoding","url":"https://abhisawant.me/",
  "sameAs":["https://abhisawant.me/","https://github.com/abhi-sawant","https://instagram.com/slowpankha","https://x.com/slowpankha"]}
jsonld = {"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","@id":"https://slowatcoding.com/#website","url":"https://slowatcoding.com/","name":"slowatcoding","description":"Open-source personal projects by Abhishek Sawant.","inLanguage":"en","publisher":{"@id":"https://slowatcoding.com/#author"}},
 {"@type":"WebPage","@id":"https://slowatcoding.com/#webpage","url":"https://slowatcoding.com/","name":"slowatcoding: personal projects by Abhishek Sawant","isPartOf":{"@id":"https://slowatcoding.com/#website"},"about":{"@id":"https://slowatcoding.com/#author"},"primaryImageOfPage":{"@type":"ImageObject","url":"https://slowatcoding.com/og-image.png","width":1200,"height":630},"inLanguage":"en"},
 person,
 {"@type":"ItemList","@id":"https://slowatcoding.com/#projects","name":"Projects","itemListElement":[
   {"@type":"ListItem","position":i+1,"item":{"@type":"SoftwareApplication","name":n,"url":u,"applicationCategory":c,"operatingSystem":"Web","description":d,"codeRepository":r,"isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"author":{"@id":"https://slowatcoding.com/#author"}}}
   for i,(n,u,r,c,d) in enumerate(APPS)]}
]}
JSONLD = json.dumps(jsonld, ensure_ascii=False, separators=(",",":")).replace("</","<\\/")

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>slowatcoding: personal projects by Abhishek Sawant</title>
<meta name="description" content="Open-source personal projects by Abhishek Sawant: Finio, Chess Stats, Combust, Bookmark, Tree, Squoosh, Games and Scrappy. Mostly local-first, mostly offline.">
<meta name="keywords" content="slowatcoding, Abhishek Sawant, open source, side projects, PWA, local-first, offline-first, Combust, Bookmark, Finio, Tree, Squoosh, Games, Scrappy, Chess Stats">
<meta name="author" content="Abhishek Sawant">
<meta name="creator" content="Abhishek Sawant">
<meta name="publisher" content="Abhishek Sawant">
<meta name="application-name" content="slowatcoding">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="googlebot" content="index, follow">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="format-detection" content="telephone=no, address=no, email=no">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#edecf2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e0d12" media="(prefers-color-scheme: dark)">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="slowatcoding">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="canonical" href="https://slowatcoding.com/">
<link rel="author" href="https://abhisawant.me/">
<link rel="me" href="https://abhisawant.me/">
<link rel="me" href="https://github.com/abhi-sawant">
<link rel="me" href="https://instagram.com/slowpankha">
<link rel="me" href="https://x.com/slowpankha">
<link rel="sitemap" type="application/xml" href="sitemap.xml">

<meta property="og:type" content="website">
<meta property="og:site_name" content="slowatcoding">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="https://slowatcoding.com/">
<meta property="og:title" content="slowatcoding: personal projects by Abhishek Sawant">
<meta property="og:description" content="Open-source personal projects by Abhishek Sawant: Finio, Chess Stats, Combust, Bookmark, Tree, Squoosh, Games and Scrappy. Mostly local-first, mostly offline.">
<meta property="og:image" content="https://slowatcoding.com/og-image.png">
<meta property="og:image:secure_url" content="https://slowatcoding.com/og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A glass Sc monogram bending the word slowatcoding on a near-black ground.">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@slowpankha">
<meta name="twitter:creator" content="@slowpankha">
<meta name="twitter:url" content="https://slowatcoding.com/">
<meta name="twitter:title" content="slowatcoding: personal projects by Abhishek Sawant">
<meta name="twitter:description" content="Open-source personal projects by Abhishek Sawant: Finio, Chess Stats, Combust, Bookmark, Tree, Squoosh, Games and Scrappy. Mostly local-first, mostly offline.">
<meta name="twitter:image" content="https://slowatcoding.com/og-image.png">
<meta name="twitter:image:alt" content="A glass Sc monogram bending the word slowatcoding on a near-black ground.">

<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="icon1.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="apple-icon.png" sizes="180x180">
<link rel="manifest" href="site.webmanifest">
<script type="application/ld+json">{JSONLD}</script>
<link rel="preload" href="assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/grenze-gotisch.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/shared.css?v={CSS_V}">
<script type="importmap">{IMPORTMAP}</script>
<style>
{chr(10).join(styles)}
{extra}
</style>
<script>
/* Theme: the saved choice, else the system's. */
(function(){{var t=null;try{{t=localStorage.getItem('slowatcoding-theme')}}catch(e){{}}
if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.dataset.theme=t;}})();
/* Pick a layout at random on every load. Nothing is stored. ?layout=a|b|c forces one. */
(function(){{var q=/[?&]layout=([abc])(&|$)/.exec(location.search);
document.documentElement.dataset.layout=q?q[1]:'abc'.charAt(Math.floor(Math.random()*3));}})();
</script>
</head>
<body id="top">
{read('_sprite.html')}
{read('_head.html')}
<main id="main">
<div id="layout" class="lay lay-a">
{layouts['a']}
</div>
</main>
<template id="t-b">
{layouts['b']}
</template>
<template id="t-c">
{layouts['c']}
</template>
{read('_foot.html')}
{read('_banner.html')}
<script>
{read('app.js')}
</script>
<script type="module">
{MODULE}
</script>
</body>
</html>
"""
# External links open in a new tab (head <link> tags and in-page #anchors are untouched)
page = re.sub(r'<a ([^>]*?)href="(https?://[^"]+)"([^>]*)>',
              lambda m: m.group(0) if 'target=' in m.group(0) else f'<a {m.group(1)}href="{m.group(2)}"{m.group(3)} target="_blank" rel="noopener">',
              page)
(out / 'index.html').write_text(page, encoding='utf-8', newline='\n')
print('built index.html', len(page), 'bytes')
