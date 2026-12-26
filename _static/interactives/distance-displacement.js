/* World coordinates in km, east +x and north +y. */
(function () {
  'use strict';
  const u = Math.SQRT1_2;
  function routeGeometry(h) {
    if (!Number.isFinite(h) || Math.abs(h) > 3) throw new RangeError('Offset must be between -3 and 3 km');
    const a = [0, 0], b = [6*u, 6*u], waypoint = [(3-h)*u, (3+h)*u];
    const distance = Math.hypot(...waypoint) + Math.hypot(b[0]-waypoint[0], b[1]-waypoint[1]);
    return {a, b, waypoint, distance, magnitude: 6, excess: Math.max(0, distance-6)};
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = {routeGeometry};
  if (typeof document === 'undefined') return;
  const byId = id => document.getElementById(id);
  const offset = byId('offset');
  const screen = ([x,y]) => [78+36*x, 242-36*y];
  const km = x => `${x.toFixed(2)} km`;
  let previousOffset=null;
  function render() {
    const h = Number(offset.value);if(h===previousOffset)return;previousOffset=h;const g = routeGeometry(h);
    const a = screen(g.a), b = screen(g.b), w = screen(g.waypoint);
    byId('route').setAttribute('d', `M${a.join(' ')} L${w.join(' ')} L${b.join(' ')}`);
    byId('displacement').setAttribute('d', `M${a.join(' ')} L${b.join(' ')}`);
    for (const [id,p] of [['waypoint',w],['pond',b]]) {
      byId(id).setAttribute('cx',p[0]); byId(id).setAttribute('cy',p[1]);
    }
    byId('offset-value').textContent = km(h);
    offset.setAttribute('aria-valuetext', km(h));
    byId('distance').textContent = km(g.distance);
    byId('magnitude').textContent = `${km(g.magnitude)} northeast`;
    byId('excess').textContent = km(g.excess);
    byId('map-desc').textContent = `One kilometer grid, north up. Route length ${km(g.distance)}; displacement 6 km northeast. ${h===0?'Route and displacement coincide.':'Dashed route through waypoint; solid displacement arrow.'}`;
  }
  const plot=byId('waypoint').ownerSVGElement;
  let active=null,frame=0,pending=null;
  function local(e){return new DOMPoint(e.clientX,e.clientY).matrixTransform(plot.getScreenCTM().inverse());}
  function move(e){const q=local(e),x=(q.x-78)/36,y=(242-q.y)/36;offset.value=Math.max(-3,Math.min(3,(y-x)*u));render();}
  plot.addEventListener('pointerdown',e=>{if(active!==null||e.button!==0)return;const q=local(e),w=screen(routeGeometry(Number(offset.value)).waypoint),scale=Math.hypot(plot.getScreenCTM().a,plot.getScreenCTM().b);if(Math.hypot(q.x-w[0],q.y-w[1])*scale>22)return;active=e.pointerId;e.preventDefault();plot.setPointerCapture(active);});
  window.addEventListener('pointermove',e=>{if(e.pointerId!==active)return;if(e.cancelable)e.preventDefault();pending=e;if(!frame)frame=requestAnimationFrame(()=>{frame=0;if(pending)move(pending);pending=null;});},{capture:true,passive:false});
  for(const event of ['pointerup','pointercancel','lostpointercapture'])(event==='lostpointercapture'?plot:window).addEventListener(event,e=>{if(e.pointerId!==active)return;if(frame)cancelAnimationFrame(frame);frame=0;if(event==='pointerup')move(e);pending=null;active=null;});
  offset.addEventListener('input',render);
  byId('straight').addEventListener('click',()=>{offset.value=0;render();});
  byId('reset').addEventListener('click',()=>{offset.value=2;render();});
  render();
})();
