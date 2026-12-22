// Which test comes next. Shared by the page and test_plan.js.
(function (root) {
  const REFS = ['GND', 'VMAIN', 'VSYS'];          // probed against every pin, in this order
  const RAILS = [['VMAIN', 'GND'], ['VSYS', 'GND'], ['VSYS', 'VMAIN']];
  const key = (a, b) => a + ' | ' + b;
  const pinId = (conn, pin) => conn.name + ' ' + pin.label;

  function plan(state) {
    const tests = RAILS.map(([a, b]) => ({ a, b }));
    for (const ref of REFS)
      for (const conn of state.connectors)
        for (const pin of conn.pins) {
          const b = pinId(conn, pin);
          // A pin already found on an earlier rail needs no more tests.
          const found = REFS.slice(0, REFS.indexOf(ref))
            .some(r => (state.results[key(r, b)] || {}).value === 'beep');
          if (!found) tests.push({ a: ref, b, conn: conn.name, pin: pin.label });
        }
    return tests;
  }
  const next = state => plan(state).find(t => !state.results[key(t.a, t.b)]) || null;
  const api = { REFS, key, pinId, plan, next };
  if (typeof module !== 'undefined') module.exports = api; else root.Plan = api;
})(this);
