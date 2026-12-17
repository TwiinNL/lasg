/* =============================================================================
   LASG impactpaneel in Sveltia CMS (PoC, experimenteel)
   Registreert een preview-template per collectie. Het voorbeeldvenster toont
   naast de kaart: afhankelijkheden (uit graph.json van de concept-build),
   de impact van deze wijziging (live: reageert op 'wijzigingssoort' en op
   relaties in het formulier) en voorgestelde opvolgacties als YAML.
   Vereist Sveltia met CMS.React (hooks). Werkt ook zonder: dan blijft de
   standaard-preview staan en is /impact/?uid=... de fallback.
   ========================================================================== */
(function () {
  const CMS = window.CMS;
  if (!CMS || !CMS.registerPreviewTemplate) return;
  const React = CMS.React || window.React;
  if (!React) { console.warn('[lasg] Geen React beschikbaar in CMS; impactpaneel uit.'); return; }
  const h = React.createElement;
  // Graaf van de concept-build (bevat al opgeslagen wijzigingen van anderen). Valt terug op de eigen site.
  const GRAPH_URLS = ['https://twiinnl.github.io/lasg/concept/graph.json', '../graph.json'];
  let graphPromise = null;
  function loadGraph() {
    if (!graphPromise) {
      graphPromise = (async () => {
        for (const u of GRAPH_URLS) {
          try { const r = await fetch(u, { cache: 'no-store' }); if (r.ok) return Object.assign(await r.json(), { _bron: u }); } catch (e) { /* volgende */ }
        }
        return null;
      })();
    }
    return graphPromise;
  }
  const toJS = (v) => (v && typeof v.toJS === 'function' ? v.toJS() : v);
  function field(entry, k) {
    const data = entry && (entry.get ? entry.get('data') : entry.data);
    if (!data) return undefined;
    return toJS(data.get ? data.get(k) : data[k]);
  }
  const OPV = { la_herzien: 'LA herzien (vaststelling)', review_afgeleid: 'Afgeleide reviewen', zorgtoepassing_informeren: 'Zorgtoepassing informeren', extern_melden: 'Extern melden', pin_bijwerken: 'Versie-pin bijwerken' };

  function Panel(props) {
    const [graph, setGraph] = React.useState(null);
    React.useEffect(() => { loadGraph().then(setGraph); }, []);
    const uid = field(props.entry, 'uid');
    const soort = field(props.entry, 'wijzigingssoort') || 'redactioneel';
    const formRel = field(props.entry, 'relaties') || [];
    const title = field(props.entry, 'title');
    const s = { box: { fontFamily: 'Roboto, system-ui, sans-serif', fontSize: 14, color: '#283340', padding: 16 },
      h: { fontSize: 13, textTransform: 'uppercase', letterSpacing: '.04em', color: '#6a6675', margin: '16px 0 6px' },
      warn: { background: '#fdeede', color: '#b35c00', padding: '6px 10px', borderRadius: 8, margin: '6px 0' },
      li: { padding: '4px 0', borderTop: '1px solid #e6e2e9' }, code: { fontFamily: 'ui-monospace, monospace', fontSize: 12 },
      pre: { background: '#f6f4f7', padding: 10, borderRadius: 8, fontSize: 12, whiteSpace: 'pre-wrap' } };
    if (!graph) return h('div', { style: s.box }, 'Afhankelijkheden laden…');
    const known = uid && graph.nodes[uid];
    // Live: vervang de opgeslagen uitgaande relaties door die in het formulier.
    const g = Object.assign({}, graph, { edges: graph.edges.filter((e) => e.bron !== uid).concat(
      formRel.filter((r) => r && r.type && r.doel).map((r) => ({ bron: uid, type: r.type, doel: r.doel, versie: r.versie || '', toelichting: r.toelichting || '' }))) });
    if (!known && uid) g.nodes = Object.assign({}, graph.nodes, { [uid]: { uid, title: title || uid, knooppunt: '', beheerder: [], rol: [] } });
    const items = uid ? LASG.impactOf(g, uid, soort) : [];
    const incoming = g.edges.filter((e) => e.doel === uid);
    const onbekend = formRel.filter((r) => r && r.doel && !graph.nodes[r.doel]);
    const warns = graph.warnings.filter((w) => w.uid === uid || w.doel === uid);
    const sugg = [];
    items.forEach((i) => i.opvolging.forEach((o) => sugg.push({ type: o, doel: i.uid })));
    if (soort !== 'redactioneel' && items.length) sugg.push({ type: 'releasenotes', doel: uid });
    const yaml = sugg.length ? 'opvolging:\n' + sugg.map((o) => `  - type: ${o.type}\n    doel: ${o.doel}\n    eigenaar: ""\n    status: open`).join('\n') : '';
    const lbl = (t) => (graph.relatietypen[t] || {}).inverse || t;
    return h('div', { style: s.box },
      h('div', { style: { fontSize: 12, color: '#6a6675' } }, `Graaf: ${graph._bron} · ${graph.gegenereerd}`),
      h('h2', { style: { margin: '6px 0' } }, `${uid || '(nieuw)'} ${title || ''}`),
      onbekend.map((r) => h('div', { key: r.doel, style: s.warn }, `Onbekend doel in relaties: ${r.doel}`)),
      warns.map((w, i) => h('div', { key: i, style: s.warn }, '⚠ ' + w.tekst)),
      h('div', { style: s.h }, 'Gebruikt door / onderdeel van'),
      incoming.length ? h('ul', { style: { listStyle: 'none', padding: 0, margin: 0 } }, incoming.map((e, i) =>
        h('li', { key: i, style: s.li }, h('span', { style: { color: '#6a6675', fontSize: 12, marginRight: 6 } }, lbl(e.type)), h('code', { style: s.code }, e.bron), ' ', (graph.nodes[e.bron] || {}).title || '', e.versie ? ` (pint v${e.versie})` : ''))) : h('p', null, 'Niets.'),
      h('div', { style: s.h }, `Impact van deze wijziging (${soort})`),
      soort === 'redactioneel' ? h('p', null, 'Redactioneel: geen doorwerking. Kies "inhoudelijk" of "brekend" als de betekenis verandert.')
        : (items.length ? h('ul', { style: { listStyle: 'none', padding: 0, margin: 0 } }, items.map((i) =>
          h('li', { key: i.uid, style: s.li }, h('code', { style: s.code }, i.uid), ' ', (g.nodes[i.uid] || {}).title || '', h('br'),
            h('span', { style: { fontSize: 12, color: '#6a6675' } }, `${i.pad.join(' → ')}${i.opvolging.length ? ' · ' + i.opvolging.map((o) => OPV[o] || o).join(', ') : ''}`)))) : h('p', null, 'Geen afhankelijke items.')),
      items.length ? h('p', null, `Informeren: ${LASG.informeer(g, items).join(', ') || '-'} · rollen: ${LASG.rollen(g, uid, items).join(', ') || '-'}`) : null,
      yaml ? h('div', null, h('div', { style: s.h }, 'Voorgestelde opvolging'), h('p', { style: { fontSize: 12 } }, 'Neem over in het veld "Opvolging" (of plak in de bron).'), h('pre', { style: s.pre }, yaml)) : null
    );
  }
  ['eisen', 'afspraken', 'bundels', 'register', 'zorgtoepassingen', 'extern'].forEach((c) => CMS.registerPreviewTemplate(c, Panel));
})();
