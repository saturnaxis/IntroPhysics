'use strict';
const g=9.81;
// Representative terminal speeds (m/s), not measured values for specific objects.
const speeds={ball:20,paper:1.5};
function distance(t,v=Infinity){
  if(v===Infinity)return .5*g*t*t;
  const x=g*t/v;
  return v*v/g*Math.log1p(2*Math.sinh(x/2)**2);
}
function impact(h,v=Infinity){return v===Infinity?Math.sqrt(2*h/g):v/g*Math.acosh(Math.exp(g*h/(v*v)));}
function remaining(h,t,v){return Math.max(0,h-distance(t,v));}
if(typeof module!=='undefined')module.exports={distance,impact,remaining,speeds,g};
if(typeof document!=='undefined'){
 const get=id=>document.getElementById(id), object=get('object'),height=get('height'),time=get('time');
 function render(){
  const h=Number(height.value),v=speeds[object.value],a=impact(h),b=impact(h,v),t=Number(time.value)/100*b;
  const y1=remaining(h,t,Infinity),y2=remaining(h,t,v);
  get('heightValue').textContent=`${h} m`;get('timeValue').textContent=`${t.toFixed(2)} s`;
  height.setAttribute('aria-valuetext',`${h} meters`);time.setAttribute('aria-valuetext',`${t.toFixed(2)} seconds`);
  get('ideal').textContent=`${y1.toFixed(2)} m`;get('drag').textContent=`${y2.toFixed(2)} m`;
  get('idealBall').setAttribute('cy',30+180*(1-y1/h));get('dragBall').setAttribute('cy',30+180*(1-y2/h));
  get('comparison').textContent=`Predicted landing times: ${a.toFixed(2)} s without air resistance; ${b.toFixed(2)} s with air resistance. ${100*(b-a)/b<5?'The simpler model predicts a similar landing time.':'Air resistance makes a noticeable difference to the landing time.'}`;
 }
 object.addEventListener('change',render);height.addEventListener('input',render);time.addEventListener('input',render);
 get('reset').addEventListener('click',()=>{object.value='ball';height.value='3';time.value='50';render();});render();
}
