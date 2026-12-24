(() => {
  const root = document.documentElement;
  const want = root.dataset.layout;
  const slot = document.getElementById('layout');

  // The layout is picked fresh on every load (see the inline script in <head>) and never stored.
  if (want && want !== 'a') {
    const tpl = document.getElementById('t-' + want);
    if (tpl) {
      slot.className = 'lay lay-' + want;
      slot.replaceChildren(tpl.content.cloneNode(true));
    }
  }
  if (want === 'c') initWindows();
  initTheme();
  root.dataset.ready = '';

  function initTheme() {
    const btn = document.getElementById('theme');
    const system = window.matchMedia('(prefers-color-scheme: dark)');
    const paint = (t) => {
      root.dataset.theme = t;
      btn.setAttribute('aria-checked', String(t === 'dark'));
    };
    const saved = () => { try { return localStorage.getItem('slowatcoding-theme'); } catch (e) { return null; } };
    paint(root.dataset.theme);
    btn.addEventListener('click', () => {
      paint(root.dataset.theme === 'dark' ? 'light' : 'dark');
      try { localStorage.setItem('slowatcoding-theme', root.dataset.theme); } catch (e) {}
    });
    system.addEventListener('change', () => { if (!saved()) paint(system.matches ? 'dark' : 'light'); });
  }

  function initWindows() {
    const stage = document.getElementById('stage');
    if (!stage) return;
    const wins = [...stage.querySelectorAll('.win')];
    const wide = window.matchMedia('(min-width: 1040px)');
    let z = 10, drag = null;
    wins.forEach((w) => {
      w.addEventListener('pointerdown', () => { w.style.zIndex = ++z; });
      const bar = w.querySelector('.bar');
      bar.addEventListener('pointerdown', (e) => {
        if (!wide.matches || e.button !== 0) return;
        bar.setPointerCapture(e.pointerId);
        drag = { id: e.pointerId, sx: e.clientX, sy: e.clientY,
                 ox: parseFloat(w.style.getPropertyValue('--dx')) || 0,
                 oy: parseFloat(w.style.getPropertyValue('--dy')) || 0 };
        w.classList.add('dragging');
        w.style.setProperty('--r', '0deg');
      });
      bar.addEventListener('pointermove', (e) => {
        if (!drag || drag.id !== e.pointerId) return;
        w.style.setProperty('--dx', drag.ox + e.clientX - drag.sx + 'px');
        w.style.setProperty('--dy', drag.oy + e.clientY - drag.sy + 'px');
        const hint = document.getElementById('hint');
        if (hint) hint.hidden = true;
      });
      const end = (e) => {
        if (!drag || drag.id !== e.pointerId) return;
        w.classList.remove('dragging');
        w.style.removeProperty('--r');
        drag = null;
      };
      bar.addEventListener('pointerup', end);
      bar.addEventListener('pointercancel', end);
    });
  }

  // Satirical cookie notice. Dismissal is remembered, same as abhisawant.me.
  const KEY = 'slowatcoding-cookie-banner-dismissed';
  const dlg = document.getElementById('cookie');
  let seen = false;
  try { seen = localStorage.getItem(KEY) === '1'; } catch (e) {}
  if (dlg && typeof dlg.showModal === 'function' && !seen) {
    setTimeout(() => dlg.showModal(), 700);
    dlg.addEventListener('close', () => { try { localStorage.setItem(KEY, '1'); } catch (e) {} });
  }
})();
