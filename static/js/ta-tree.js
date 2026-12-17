/* Paginaboom: huidige pagina markeren, voorouders openklappen, filteren, en 'Op deze pagina' volgen. */
(function () {
  const root = document.querySelector('.ta'); if (!root) return;
  const cur = root.dataset.current;
  const nav = root.querySelector('.ta-tree');
  const item = nav.querySelector(`li[data-slug="${CSS.escape(cur)}"]`);
  if (item) {
    item.classList.add('is-current');
    let el = item;
    while (el && el !== nav) { if (el.tagName === 'DETAILS') el.open = true; el = el.parentElement; }
    const own = item.querySelector(':scope > details'); if (own) own.open = true;
    const a = item.querySelector('a'); if (a) a.setAttribute('aria-current', 'page');
    requestAnimationFrame(() => { const r = item.getBoundingClientRect(); const box = root.querySelector('.ta__nav'); if (r.top > box.clientHeight * 0.6) box.scrollTop += r.top - box.clientHeight / 3; });
  }
  const hdr = document.querySelector('.site-header');
  const setH = () => document.documentElement.style.setProperty('--hdr', (hdr ? hdr.offsetHeight : 64) + 'px');
  setH(); window.addEventListener('resize', setH);
  // mobiel: uitschuifmenu; desktop: navigatie inklappen (onthouden)
  const tog = document.querySelector('.ta__navtoggle');
  tog && tog.addEventListener('click', () => { const open = root.classList.toggle('nav-open'); tog.setAttribute('aria-expanded', open); });
  const col = root.querySelector('.ta__collapse');
  try { if (localStorage.getItem('ta-nav-collapsed') === '1') root.classList.add('nav-collapsed'); } catch (e) {}
  col && col.addEventListener('click', () => { const c = root.classList.toggle('nav-collapsed'); try { localStorage.setItem('ta-nav-collapsed', c ? '1' : '0'); } catch (e) {} });
  // filter
  const f = root.querySelector('.ta__filter');
  f && f.addEventListener('input', () => {
    const q = f.value.trim().toLowerCase();
    nav.querySelectorAll('li').forEach((li) => {
      const hit = !q || li.textContent.toLowerCase().includes(q);
      li.style.display = hit ? '' : 'none';
      const d = li.querySelector(':scope > details'); if (d && q && hit) d.open = true;
    });
  });
  // toc scrollspy
  const links = [...root.querySelectorAll('.ta__toc a')];
  if (links.length && 'IntersectionObserver' in window) {
    const map = new Map(links.map((l) => [decodeURIComponent(l.hash.slice(1)), l]));
    const obs = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { links.forEach((l) => l.classList.remove('is-active')); const l = map.get(e.target.id); l && l.classList.add('is-active'); } }), { rootMargin: '0px 0px -70% 0px' });
    map.forEach((_, id) => { const h = document.getElementById(id); h && obs.observe(h); });
  }
})();
