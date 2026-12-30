'use strict';
// Integer hundredths of a centimetre avoid floating-point rounding ties.
function reading(length,division){const rounded=Math.floor((2*length+division)/(2*division))*division;return {rounded,half:division/2,low:rounded-division/2,high:rounded+division/2};}
if(typeof module!=='undefined') module.exports={reading};
if(typeof document!=='undefined'){
 const $=id=>document.getElementById(id), x=n=>30+(n-3500)*1.2;
 const cm=(n,d=2)=>(n/100).toFixed(d);
 function update(){
  const length=Number($('length').value), division=Number($('division').value), r=reading(length,division), digits=division===100?1:2;
  $('length-value').textContent=cm(length)+' cm';
  $('ticks').replaceChildren();
  for(let n=3500;n<=3800;n+=division){const line=document.createElementNS('http://www.w3.org/2000/svg','path');line.setAttribute('d',`M${x(n)} 85v${n%100===0?24:13}`);$('ticks').append(line);}
  $('paper').setAttribute('width',x(length)-30);$('edge').setAttribute('d',`M${x(length)} 24V85`);
  $('interval').setAttribute('x',x(r.low));$('interval').setAttribute('width',x(r.high)-x(r.low));
  $('mark').setAttribute('d',`M${x(r.rounded)} 80v40`);
  $('result').textContent=`(${cm(r.rounded,digits)} ± ${cm(r.half,digits)}) cm`;
  $('detail').textContent=`Smallest division: ${cm(division,division===100?0:1)} cm. Nearest mark: ${cm(r.rounded,division===100?0:1)} cm. Rounding interval: ${cm(r.low,digits)} to ${cm(r.high,digits)} cm.`;
 }
 for(const id of ['length','division']) $(id).addEventListener('input',update);
 $('reset').addEventListener('click',()=>{$('length').value=3671;$('division').value=10;update();});update();
}
