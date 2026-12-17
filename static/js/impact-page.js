(function () {
  const base = document.documentElement.dataset.basepath || '/';
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const OPV = { la_herzien: 'LA herzien (vaststelling)', review_afgeleid: 'Afgeleide reviewen', zorgtoepassing_informeren: 'Zorgtoepassing informeren', extern_melden: 'Extern melden', pin_bijwerken: 'Versie-pin bijwerken' };
  let graph = null;
  const link = (u) => { const n = graph.nodes[u]; return n ? `<a href="${base.replace(/\/$/, '')}${n.url}">${esc(u)}</a>` : esc(u); };
  function render(uid, soort) {
    const n = graph.nodes[uid];
    if (!n) { $('imp-result').innerHTML = `<p class="signal__item">Onbekend knooppunt ${esc(uid)}</p>`; return; }
    const items = LASG.impactOf(graph, uid, soort);
    const warn = graph.warnings.filter((w) => w.uid === uid || w.doel === uid);
    const rows = items.map((i) => `<tr><td>${link(i.uid)}<br><span class="muted">${esc(graph.nodes[i.uid].title)}</span></td>
      <td>${esc(i.knooppunt)}</td><td>${esc(graph.relatietypen[i.relatie].inverse)} ${link(i.via)}${i.pin ? ` <span class="pin">pint v${esc(i.pin)}</span>` : ''}</td>
      <td>${i.alleen_melden ? 'melden' : (i.review ? 'review' : (soort === 'brekend' ? 'aanpassen' : 'beoordelen'))}</td>
      <td>${i.opvolging.map((o) => esc(OPV[o] || o)).join('<br>')}</td></tr>`).join('');
    $('imp-result').innerHTML = `
      <h2>${link(uid)} ${esc(n.title)} <span class="muted">(${esc(soort)})</span></h2>
      ${warn.map((w) => `<p class="signal__item">⚠ ${esc(w.tekst)}</p>`).join('')}
      <p>${items.length} knooppunt(en) geraakt · betrokken rollen: <strong>${esc(LASG.rollen(graph, uid, items).join(', ') || '-')}</strong> · informeren: <strong>${esc(LASG.informeer(graph, items).join(', ') || '-')}</strong></p>
      ${items.length ? `<table class="log-table"><thead><tr><th>Geraakt</th><th>Type</th><th>Via</th><th>Actie</th><th>Voorgestelde opvolging</th></tr></thead><tbody>${rows}</tbody></table>` : ''}
      <p class="muted">Pad per regel: hover over de links op de kaart. Opvolging leg je vast in het CMS (veld <code>opvolging</code>); CI maakt er issues van.</p>`;
    history.replaceState(null, '', `?uid=${encodeURIComponent(uid)}&soort=${soort}`);
  }
  fetch(`${base}graph.json`).then((r) => r.json()).then((g) => {
    graph = g;
    const p = new URLSearchParams(location.search);
    if (p.get('soort')) $('imp-soort').value = p.get('soort');
    if (p.get('uid')) { $('imp-uid').value = p.get('uid'); render(p.get('uid'), $('imp-soort').value); }
    $('imp-form').addEventListener('submit', (e) => { e.preventDefault(); render($('imp-uid').value.trim(), $('imp-soort').value); });
  });
})();
