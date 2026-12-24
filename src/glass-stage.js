// Places the glass marquee in whichever layout was picked. Everything here is progressive:
// if three.js or WebGL is missing, the page keeps its plain headings and icons.
(() => {
  // the pen's parameters, as published
  const PEN = { rotation: { x: 0, y: -25, z: 8 }, scale: 0.6, spin: 15, textPosition: 'behind', refraction: 0.35, blur: 0.05, aberration: 0.4, zRadius: 0.5, speed: 80, tilt: 6 };
  const layout = document.documentElement.dataset.layout;
  const root = document.getElementById('layout');
  const $ = (s, c = root) => c.querySelector(s);
  const $$ = (s, c = root) => [...c.querySelectorAll(s)];
  const div = (cls) => {
    const el = document.createElement('div');
    el.className = cls;
    el.setAttribute('aria-hidden', 'true');
    return el;
  };
  const lens = (parent) => parent.appendChild(div('lens'));

  function marquee(parent, names, opts = {}) {
    const el = div('qpc-glass-marquee');
    const ul = el.appendChild(document.createElement('ul'));
    names.forEach((n) => { ul.appendChild(document.createElement('li')).textContent = n; });
    parent.prepend(el);
    try {
      const glass = createGlassMarquee({ ...PEN, ...opts, el });
      parent.classList.add('has-glass');
      return glass;
    } catch (e) {
      el.remove();
      return null;
    }
  }

  if (layout === 'b') {
    const hero = $('.hero');
    marquee(hero, ['slowatcoding'], { anchor: lens(hero), model: 'chess' });
    const open = (d) => {
      if (!d.open || d.dataset.lit) return;
      d.dataset.lit = '1';
      const box = $('.glyph', d);
      marquee(box, [$('.name', d).textContent], { anchor: lens(box), model: d.className.match(/c-(\w+)/)[1] });
    };
    $$('details.entry').forEach((d) => { d.addEventListener('toggle', () => open(d)); open(d); });
  } else if (layout === 'c') {
    const bg = root.appendChild(div('backdrop'));
    marquee(bg, $$('.win h2').map((h) => h.textContent));
    const stage = $('.readme .rb').insertBefore(div('readme-stage'), $('.readme h1'));
    marquee(stage, ['slowatcoding'], { anchor: lens(stage), model: 'chess' });
  } else {
    const hero = $('.hero');
    const pick = () => {
      const r = $('.tiles input:checked');
      return { names: [$(`label[for="${r.id}"] b`).textContent], model: r.id.slice(2) };
    };
    const first = pick();
    const glass = marquee(hero, first.names, { anchor: lens($('.hero-copy')), model: first.model });
    if (glass) $$('.tiles input').forEach((i) => i.addEventListener('change', () => glass.set(pick())));
  }
})();
