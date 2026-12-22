'use strict';
const offsets = [[-1,-.4],[-.6,.9],[.1,-1],[.8,.6],[1,-.3],[-.3,.2]];
const center = [0,1].map(k=>offsets.reduce((s,p)=>s+p[k],0)/offsets.length);
function estimates(bias,scatter){return offsets.map(([x,y])=>[bias+scatter*(x-center[0]),scatter*(y-center[1])]);}
if(typeof module !== 'undefined') module.exports={estimates};
if(typeof document !== 'undefined'){
 const $=id=>document.getElementById(id);
 function update(){
  const bias=Number($('bias').value), scatter=Number($('scatter').value);
  $('bias-value').textContent=bias.toFixed(2); $('scatter-value').textContent=scatter.toFixed(2);
  const points=estimates(bias,scatter);
  $('points').replaceChildren(...points.map(([x,y])=>{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',120+60*x);c.setAttribute('cy',110-60*y);c.setAttribute('r',4);return c;}));
  const meanDistance=points.reduce((s,[x,y])=>s+Math.hypot(x,y),0)/points.length;
  $('feedback').textContent=`Average location offset: ${bias.toFixed(2)} blocks. Average distance from restaurant: ${meanDistance.toFixed(2)} blocks. ${bias===0?'The estimates are centered on the restaurant.':'The estimates are shifted east.'} ${scatter<.5?'The estimates cluster closely.':'The estimates are more spread out.'}`;
 }
 for(const id of ['bias','scatter']) $(id).addEventListener('input',update);
 $('reset').addEventListener('click',()=>{$('bias').value=0;$('scatter').value=.22;update();});
 update();
}
