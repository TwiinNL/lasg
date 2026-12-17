/* LASG impact-kern (browser). Zelfde regels als scripts/lasg_graph.py:impact_of.
   Gebruikt door /impact/ en door de Sveltia-widget. */
(function (root) {
  function impactOf(graph, uid, soort) {
    soort = soort || 'inhoudelijk';
    if (soort === 'redactioneel') return [];
    const rt = graph.relatietypen, edges = graph.edges, nodes = graph.nodes;
    const seen = new Set([uid]); const out = []; const q = [[uid, [uid]]];
    while (q.length) {
      const [cur, path] = q.shift();
      for (const e of edges) {
        const rule = rt[e.type] || {}; const imp = rule.impact || 'geen';
        let hit = null;
        if (imp === 'bron' && e.doel === cur) hit = e.bron;
        else if (imp === 'doel' && e.bron === cur) hit = e.doel;
        else if (imp === 'beide1' && cur === uid && (e.bron === uid || e.doel === uid)) hit = e.bron === uid ? e.doel : e.bron;
        if (!hit || seen.has(hit) || !nodes[hit]) continue;
        seen.add(hit);
        const n = nodes[hit];
        out.push({ uid: hit, via: cur, pad: path.concat(hit), relatie: e.type, diepte: path.length,
          knooppunt: n.knooppunt, review: !!rule.review, alleen_melden: imp === 'beide1',
          pin: e.doel === cur ? (e.versie || '') : '', opvolging: suggest(n, e, cur, imp, soort) });
        if (rule.transitief && imp !== 'beide1') q.push([hit, path.concat(hit)]);
      }
    }
    return out;
  }
  function suggest(n, e, cur, imp, soort) {
    const s = [];
    if (n.knooppunt === 'LA') s.push('la_herzien');
    if (e.type === 'afgeleid_van') s.push('review_afgeleid');
    if (n.knooppunt === 'Zorgtoepassing') s.push('zorgtoepassing_informeren');
    if (n.knooppunt === 'Extern') s.push('extern_melden');
    if (e.versie && e.doel === cur) s.push('pin_bijwerken');
    return s;
  }
  function informeer(graph, items) {
    const set = new Set();
    items.forEach((i) => { const n = graph.nodes[i.uid]; (n.beheerder || []).concat(n.autorisator || []).forEach((b) => set.add(b)); });
    return Array.from(set);
  }
  function rollen(graph, uid, items) {
    const set = new Set();
    [uid].concat(items.map((i) => i.uid)).forEach((u) => (graph.nodes[u].rol || []).forEach((r) => set.add(r)));
    return Array.from(set);
  }
  root.LASG = { impactOf, informeer, rollen };
})(typeof window !== 'undefined' ? window : globalThis);
