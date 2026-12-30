/* I03: ideal and illustrative quadratic drag, still air. */
(function(){'use strict';
const g=9.81,k=.012,defaults={speed:30,angle:45};
function solve(speed,angle,drag=0,dt=.01){
 if(![speed,angle,drag,dt].every(Number.isFinite)||speed<10||speed>40||angle<0||angle>90||drag<0||dt<=0||dt>.01)throw RangeError('Invalid parameters');
 const theta=angle*Math.PI/180, u=angle===90?0:speed*Math.cos(theta), w=speed*Math.sin(theta), T=2*w/g;
 if(angle===0)return {points:[[0,0]],range:0,height:0,time:0};
 if(!drag)return {points:Array.from({length:201},(_,i)=>{const t=T*i/200;return [u*t,Math.max(0,w*t-g*t*t/2)]}),range:u*T,height:w*w/(2*g),time:T};
 const deriv=([x,y,vx,vy])=>{const s=Math.hypot(vx,vy);return [vx,vy,-drag*s*vx,-g-drag*s*vy]};
 const add=(a,b,h)=>a.map((v,i)=>v+h*b[i]);
 function step(s,h){const a=deriv(s),b=deriv(add(s,a,h/2)),c=deriv(add(s,b,h/2)),d=deriv(add(s,c,h));return s.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function event(s,h,index){let lo=0,hi=h;for(let i=0;i<40;i++){const m=(lo+hi)/2;if(step(s,m)[index]>0)lo=m;else hi=m}return (lo+hi)/2}
 let s=[0,0,u,w],t=0,height=0,points=[[0,0]];
 for(let i=0;i<Math.ceil(30/dt);i++){const n=step(s,dt);if(s[3]>0&&n[3]<=0)height=Math.max(height,step(s,event(s,dt,3))[1]);if(n[1]<=0&&n[3]<0){const h=event(s,dt,1),end=step(s,h);points.push([end[0],0]);return {points,range:end[0],height,time:t+h}}s=n;t+=dt;height=Math.max(height,s[1]);points.push(s.slice(0,2))}throw Error('Ground event not found');
}
if(typeof module!=='undefined')module.exports={solve,g,k,defaults};if(typeof document==='undefined')return;
const $=id=>document.getElementById(id),X=x=>42+3.2*x,Y=y=>310-3.2*y;
function render(){const speed=+$('speed').value,angle=+$('angle').value,drag=$('drag').getAttribute('aria-pressed')==='true';$('speedval').textContent=speed.toFixed(1)+' m/s';$('angleval').textContent=angle+'°';const ideal=solve(speed,angle),air=drag?solve(speed,angle,k):null;
 const path=(r,cls)=>'<polyline class="'+cls+'" points="'+r.points.map(([x,y])=>X(x).toFixed(3)+','+Y(y).toFixed(3)).join(' ')+'"/><circle class="'+cls+' end" cx="'+X(r.range)+'" cy="'+Y(0)+'" r="3"/>';
 $('paths').innerHTML=path(ideal,'ideal')+(air?path(air,'air'):'');$('airlegend').hidden=!air;$('airresults').hidden=!air;
 for(const [prefix,r] of [['ideal',ideal],['air',air]])if(r)for(const [key,unit] of [['range','m'],['height','m'],['time','s']])$(prefix+key).innerHTML=r[key].toFixed(2)+' <span class="unit">'+unit+'</span>';
}
for(const id of ['speed','angle'])$(id).addEventListener('input',render);$('drag').addEventListener('click',()=>{$('drag').setAttribute('aria-pressed',String($('drag').getAttribute('aria-pressed')!=='true'));render()});$('reset').addEventListener('click',()=>{$('speed').value=defaults.speed;$('angle').value=defaults.angle;$('drag').setAttribute('aria-pressed','false');render()});render();
})();
