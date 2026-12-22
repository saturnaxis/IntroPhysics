'use strict';
// Test the two activities' numerical models and event handlers using a minimal DOM fixture.
// This is not a real-browser layout or accessibility test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const dir = path.join(__dirname, '../_static/interactives');

function loadActivity(name) {
  const html = fs.readFileSync(path.join(dir, name + '.html'), 'utf8');
  const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(x => x[1]);
  assert.equal(ids.length, new Set(ids).size, 'duplicate HTML IDs');
  function element(tag = '') {
    let value = '';
    const events = {}, classes = new Set();
    return {
      tag, children: [], options: [], textContent: '', hidden: false, checked: false,
      get value() { return value; }, set value(v) { value = String(v); },
      add(o) { this.options.push(o); if (this.options.length === 1 && !value) this.value = o.value; },
      addEventListener(type, fn) { events[type] = fn; },
      fire(type) { assert.ok(events[type], 'missing ' + type + ' event listener'); events[type](); },
      click() { this.fire('click'); },
      replaceChildren(...c) { this.children = c; }, append(c) { this.children.push(c); },
      classList: { toggle(k, on) { if (on) classes.add(k); else classes.delete(k); }, contains(k) { return classes.has(k); } }
    };
  }
  const els = Object.fromEntries(ids.map(id => [id, element()]));
  // Populate HTML-declared selects before execution, as they are in a browser.
  for (const [,id,body] of html.matchAll(/<select\b[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/select>/g)) {
    for (const [,value,label] of body.matchAll(/<option value="([^"]+)">([^<]*)<\/option>/g)) els[id].add({text: label, value});
  }
  const document = {
    getElementById(id) { assert.ok(els[id], 'missing HTML ID: ' + id); return els[id]; },
    createElement: element, createTextNode: t => ({textContent: t})
  };
  const module = {exports: {}};
  vm.runInNewContext(fs.readFileSync(path.join(dir, name + '.js'), 'utf8'), {
    document, module, Option: function(text,value) { this.text = text; this.value = String(value); }
  });
  return {els, html, model: module.exports};
}

const p = loadActivity('si-prefixes'), e = p.els;
assert.ok(!p.html.includes('id="apply"'));
assert.equal(e.example.value, '2');
assert.equal(e.example.options.length, 9);
assert.equal(e.a.options.length, 25);
assert.equal(e.b.options.length, 25);
for (const [i, [first, unit, context, label, second]] of p.model.examples.entries()) {
  e.example.value = i; e.example.fire('change');
  assert.equal(e.a.value, String(first)); assert.equal(e.b.value, String(second)); assert.equal(e.unit.value, unit);
  assert.ok(e.context.textContent.includes(context));
  assert.ok(label.length < 25);
  assert.equal(e.p1.children[1].tag, 'sup'); assert.equal(e.p2.children[1].tag, 'sup');
  assert.equal(e.ratio.children[1].textContent, String(Math.abs(first - second)));
}
const exponents = p.model.prefixes.map(x => x[0]);
for (const first of exponents) for (const second of exponents) assert.equal(p.model.difference(first, second), first - second);
e.unit.value = 'g'; e.unit.fire('change'); assert.equal(e.example.value, 'custom');
e.a.value = '-6'; e.b.value = '-6'; e.b.fire('change'); assert.equal(e.relation.textContent, 'Both units have the same size.'); assert.equal(e.ratio.hidden, true);
e.reset.click(); assert.equal(e.example.value, '2'); assert.equal(e.a.value, '-3'); assert.equal(e.b.value, '-6'); assert.equal(e.unit.value, 'm'); assert.equal(e.ratio.hidden, false);
e.example.value = 'custom'; e.example.fire('change'); assert.equal(e.a.value, '-3'); assert.equal(e.b.value, '-6');
console.log('PASS: 8 immediate presets, custom comparison, equal prefixes, reset, superscripts, and 625 exponent differences');

const u = loadActivity('unit-conversion'), c = u.els;
for (const [i, example] of u.model.examples.entries()) {
  c.example.value = i; c.invert.checked = false; c.example.fire('change');
  const answer = [.08,900,121.92,8046.72,2000][i];
  assert.ok(Math.abs(u.model.convert(example).value - answer) < 1e-8);
  assert.ok(u.model.convert(example).valid);
  assert.ok(c['given-unit'].classList.contains('cancel')); assert.ok(c['den-unit'].classList.contains('cancel'));
  assert.equal(c['den-unit'].textContent, example.from); assert.equal(c['num-unit'].textContent, example.to);
  assert.ok(c.feedback.textContent.includes(example.b > example.a ? 'numerical value increases' : 'numerical value decreases'));
  c.invert.checked = true; c.invert.fire('change');
  assert.ok(!u.model.convert(example, true).valid);
  assert.ok(Math.abs(u.model.convert(example, true).value-example.value*example.a/example.b)<1e-8);
  assert.ok(!c['given-unit'].classList.contains('cancel')); assert.ok(!c['den-unit'].classList.contains('cancel'));
  assert.ok(c.feedback.textContent.includes('does not cancel'));
}
c.reset.click(); assert.equal(c.example.value, '0'); assert.equal(c.invert.checked, false); assert.ok(c.feedback.textContent.includes('numerical value decreases'));
console.log('PASS: 5 exact conversion examples in correct and inverted orientations, cancellation, expected magnitude and reset');
