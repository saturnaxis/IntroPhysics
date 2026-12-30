'use strict';
const boundary = Math.sqrt(10);
function nearestExponent(coefficient, exponent) {
  return exponent + (coefficient >= boundary ? 1 : 0);
}
if (typeof module !== 'undefined') module.exports = {nearestExponent, boundary};
if (typeof document !== 'undefined') {
  const get = id => document.getElementById(id);
  const slider = get('coefficient'), exponent = get('exponent');
  const power = n => `10<sup>${String(n).replace('-', '−')}</sup>`;
  let exactHalf = false;
  for (let n=-12;n<=12;n++) exponent.add(new Option(String(n),String(n)));
  function render() {
    const a = exactHalf ? boundary : Number(slider.value), n = Number(exponent.value);
    const k = nearestExponent(a,n), label = exactHalf ? '√10' : String(a);
    get('factor').textContent = label;
    slider.setAttribute('aria-valuetext', exactHalf ? 'square root of ten, exact halfway point' : label);
    get('low').innerHTML = power(n); get('middle').innerHTML = power(n); get('high').innerHTML = power(n+1);
    get('marker').style.left = `${100*Math.log10(a)}%`;
    get('marker').innerHTML = '●';
    get('number').innerHTML = `${label} × ${power(n)}`;
    get('result').innerHTML = power(k);
    get('reason').textContent = exactHalf ? 'At the halfway point, round up.' : a < boundary ? 'The first factor is less than √10, so keep the exponent.' : 'The first factor is greater than √10, so increase the exponent by one.';
  }
  slider.addEventListener('input',()=>{exactHalf=false;render();});
  exponent.addEventListener('change',render);
  get('half').addEventListener('click',()=>{exactHalf=true;slider.value=boundary;render();});
  get('reset').addEventListener('click',()=>{exactHalf=false;slider.value='2.5';exponent.value='2';render();});
  exponent.value='2';render();
}
