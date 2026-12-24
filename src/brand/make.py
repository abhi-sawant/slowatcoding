"""Redraws the brand images. See README.md."""
import functools, http.server, pathlib, re, shutil, struct, subprocess, tempfile, threading

here = pathlib.Path(__file__).parent
root = here.parents[1]
EDGE = shutil.which('msedge') or r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
MARK = re.search(r'MARK = "(.*?)"', (here / 'mark.js').read_text()).group(1)

def svg(radius=24, scale=0.9):
    tx, ty = 54 - 45.8 * scale, 54 + 30.35 * scale
    glyph = lambda dx, fill: f'<path transform="translate({tx + dx:.2f} {ty:.2f}) scale({scale})" d="{MARK}" fill="{fill}"/>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="108" height="108" role="img" aria-label="slowatcoding">'
            '<title>slowatcoding - Sc monogram</title>'
            f'<rect width="108" height="108" rx="{radius}" fill="#0e0d12"/>'
            + glyph(-1.6, '#ff4668') + glyph(1.6, '#3cc8ff') + glyph(0, '#edecf2') + '</svg>\n')

def shot(url, w, h, out, *flags):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([EDGE, '--headless=new', f'--user-data-dir={profile}', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--default-background-color=00000000', f'--window-size={w},{h}', f'--screenshot={out}', *flags, url],
                       check=True, capture_output=True, timeout=120)
    got = struct.unpack('>II', pathlib.Path(out).read_bytes()[16:24])
    assert got == (w, h), f'{out}: got {got}, wanted {(w, h)}'

def icon(markup, size, out):
    # drawn on a canvas-sized page; small windows are unreliable, so zoom a large one down
    with tempfile.TemporaryDirectory() as t:
        page = pathlib.Path(t) / 'i.html'
        big = 648
        page.write_text(f'<style>html,body{{margin:0;background:transparent}}svg{{display:block;width:{big}px;height:{big}px}}</style>{markup}', encoding='utf-8')
        with tempfile.TemporaryDirectory() as profile:
            subprocess.run([EDGE, '--headless=new', f'--user-data-dir={profile}', '--hide-scrollbars',
                            f'--force-device-scale-factor={size / big:.6f}', '--default-background-color=00000000',
                            f'--window-size={big},{big}', f'--screenshot={out}', page.as_uri()], check=True, capture_output=True, timeout=120)
    got = struct.unpack('>II', pathlib.Path(out).read_bytes()[16:24])
    assert got == (size, size), f'{out}: got {got}, wanted {size}'

for path in ('logo.svg', 'src/logo.svg', 'favicon.svg'):
    (root / path).write_text(svg(), encoding='utf-8', newline='\n')

icon(svg(), 96, root / 'icon1.png')
icon(svg(radius=0, scale=0.86), 180, root / 'apple-icon.png')
for n in (192, 512):
    icon(svg(radius=0, scale=0.74), n, root / f'web-app-manifest-{n}x{n}.png')

with tempfile.TemporaryDirectory() as t:
    images = []
    for n in (16, 32, 48):
        f = pathlib.Path(t) / f'{n}.png'
        icon(svg(radius=18, scale=1.0), n, f)
        images.append((n, f.read_bytes()))
    head, body, offset = struct.pack('<HHH', 0, 1, len(images)), b'', 6 + 16 * len(images)
    for n, data in images:
        head += struct.pack('<BBBBHHII', n, n, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
        body += data
    (root / 'favicon.ico').write_bytes(head + body)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    shot(f'http://127.0.0.1:{server.server_port}/src/brand/og.html', 1200, 630, root / 'og-image.png',
         '--force-prefers-reduced-motion', '--enable-unsafe-swiftshader', '--virtual-time-budget=20000')
finally:
    server.shutdown()
print('brand images redrawn')
