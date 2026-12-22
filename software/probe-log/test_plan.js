// node test_plan.js
const assert = require('assert');
const { key, plan, next } = require('./plan.js');
const s = { connectors: [{ name: 'L1', pins: [{ label: '1' }, { label: '2' }] }], results: {} };
assert.strictEqual(plan(s).length, 3 + 3 * 2);
assert.deepStrictEqual([next(s).a, next(s).b], ['VMAIN', 'GND']);
for (const [a, b] of [['VMAIN', 'GND'], ['VSYS', 'GND'], ['VSYS', 'VMAIN']]) s.results[key(a, b)] = { value: 'open' };
assert.strictEqual(next(s).b, 'L1 1');
s.results[key('GND', 'L1 1')] = { value: 'beep' };
assert.strictEqual(plan(s).filter(t => t.b === 'L1 1').length, 1, 'a ground pin is not tested again');
assert.strictEqual(next(s).b, 'L1 2');
s.results[key('GND', 'L1 2')] = { value: 'open' };
assert.deepStrictEqual([next(s).a, next(s).b], ['VMAIN', 'L1 2']);
console.log('ok');
