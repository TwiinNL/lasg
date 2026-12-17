(function () {
  const base = document.documentElement.dataset.basepath || '/';
  const COLORS = { LA: '#6936c9', Afspraak: '#1857c4', Eisenbundel: '#0d7a8c', Eis: '#0f7a43', Zorgtoepassing: '#b35c00', Extern: '#6a6675' };
  let cy, graph;
  function elements(scope) {
    let keep = new Set(Object.keys(graph.nodes));
    if (scope === 'noeis') keep = new Set(Object.values(graph.nodes).filter((n) => n.knooppunt !== 'Eis').map((n) => n.uid));
    else if (graph.nodes[scope]) {
      keep = new Set([scope]); const q = [scope];
      while (q.length) { const u = q.shift(); (graph.outgoing[u] || []).forEach((e) => { if (!keep.has(e.doel) && e.type !== 'verwijst_naar') { keep.add(e.doel); q.push(e.doel); } }); }
      (graph.incoming[scope] || []).forEach((e) => keep.add(e.bron));
    }
    if (scope === 'noeis') {
      const linked = new Set();
      graph.edges.forEach((e) => { if (keep.has(e.bron) && keep.has(e.doel)) { linked.add(e.bron); linked.add(e.doel); } });
      keep = linked;
    }
    const els = [];
    keep.forEach((u) => { const n = graph.nodes[u]; els.push({ data: { id: u, label: (n.knooppunt === 'Eis' || n.knooppunt === 'Extern') ? u.replace('TW-F-', '') : `${u}\n${n.title}`, k: n.knooppunt, url: n.url, vervallen: n.status === 'Vervallen' } }); });
    graph.edges.forEach((e, i) => { if (keep.has(e.bron) && keep.has(e.doel)) els.push({ data: { id: 'e' + i, source: e.bron, target: e.doel, label: graph.relatietypen[e.type].label, t: e.type } }); });
    return els;
  }
  function draw(scope) {
    if (cy) cy.destroy();
    cy = cytoscape({
      container: document.getElementById('graph'), elements: elements(scope),
      style: [
        { selector: 'node', style: { 'background-color': (n) => COLORS[n.data('k')] || '#999', label: 'data(label)', 'font-size': 9, 'text-wrap': 'wrap', 'text-max-width': 120, color: getComputedStyle(document.body).color, width: (n) => n.data('k') === 'Eis' ? 14 : 26, height: (n) => n.data('k') === 'Eis' ? 14 : 26 } },
        { selector: 'node[?vervallen]', style: { opacity: 0.4 } },
        { selector: 'edge', style: { width: 1, 'curve-style': 'bezier', 'target-arrow-shape': 'triangle', 'arrow-scale': 0.7, 'line-color': '#b9b4c2', 'target-arrow-color': '#b9b4c2', label: '', 'font-size': 7 } },
        { selector: 'edge[t = "bestaat_uit"]', style: { 'line-color': '#6936c9', 'target-arrow-color': '#6936c9', width: 1.6 } },
        { selector: 'edge[t = "vereist"]', style: { 'line-color': '#e6396a', 'target-arrow-color': '#e6396a', width: 1.6 } },
        { selector: 'edge[t = "geldt_voor"]', style: { 'line-color': '#f7901e', 'target-arrow-color': '#f7901e', opacity: 0.35 } },
        { selector: 'edge[t = "samenhang_met"]', style: { 'line-style': 'dashed' } },
        { selector: 'edge:selected, edge.hover', style: { label: 'data(label)' } },
      ],
      layout: { name: 'cose', animate: false, nodeRepulsion: 400000, idealEdgeLength: 140, nodeOverlap: 20, padding: 30 },
    });
    cy.on('tap', 'node', (e) => { location.href = base.replace(/\/$/, '') + e.target.data('url'); });
    cy.on('mouseover', 'edge', (e) => e.target.addClass('hover'));
    cy.on('mouseout', 'edge', (e) => e.target.removeClass('hover'));
  }
  fetch(`${base}graph.json`).then((r) => r.json()).then((g) => {
    graph = g; draw('noeis');
    const sel = document.getElementById('g-scope'); sel.value = 'noeis';
    sel.addEventListener('change', () => draw(sel.value));
  });
})();
