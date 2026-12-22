'use strict';
// Exercise the real HTML's default selection and the script's update/reset handlers.
// Minimal DOM fixture, not a browser or a substitute for the publication gate.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const dir = path.join(__dirname, '../_static/interactives');
const html = fs.readFileSync(path.join(dir, 'significant-figures.html'), 'utf8');
function element(tag = '') {
  const events = {};
  return {tag, value:'', children:[], textContent:'', className:'',
    replaceChildren() { this.children = []; },
    append(child) { this.children.push(child); },
    addEventListener(type, fn) { events[type] = fn; },
    fire(type) { assert.ok(events[type], 'missing event handler ' + type); events[type](); }
  };
}
const els = Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m => [m[1], element()]));
const options = [...html.matchAll(/<option value="([^"]+)"( selected)?>/g)];
assert.equal(options.length, 8);
els.example.value = options.find(m => m[2])[1];
const document = {getElementById(id) { assert.ok(els[id], 'missing HTML element ' + id); return els[id]; }, createElement: element};
vm.runInNewContext(fs.readFileSync(path.join(dir, 'significant-figures.js'), 'utf8'), {document});
assert.equal(els.example.value, '4');
assert.match(els.result.textContent, /2–4 significant figures/);
assert.deepEqual(els.digits.children.map(c => c.className), ['significant','significant','ambiguous','ambiguous']);
assert.match(els.reading.textContent, /0: ambiguous/);
const expected = ['4','2','5','4','2–4','2','3','4'];
for (const [i, count] of expected.entries()) {
  els.example.value = String(i); els.example.fire('change');
  assert.ok(els.result.textContent.startsWith(count + ' significant figures'), els.result.textContent);
  assert.ok(els.digits.children.length > 0 && els.reading.textContent && els.detail.textContent);
  if (i >= 5) assert.ok(els.suffix.children.some(c => c.tag === 'sup' && c.textContent === 3));
}
els.reset.fire('click');
assert.equal(els.example.value, '4');
assert.match(els.result.textContent, /2–4 significant figures/);
console.log('PASS: significant-figures initialization, all eight selections, digit markup, accessible description and reset');
