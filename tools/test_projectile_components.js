const assert=require('assert');const {state,bounds,g}=require('../_static/interactives/projectile-components.js');let count=0;for(const vx of [5,14,25])for(const vy of [5,14.7,20])for(let i=0;i<=1000;i++){const f=i/1000,s=state(vx,vy,f),b=bounds(vx,vy);assert(s.y>=0);assert.strictEqual(s.vx,vx);assert.strictEqual(s.ay,-g);assert(Math.abs(s.vy-(vy-g*s.t))<1e-10);if(i===500)assert.strictEqual(s.vy,0);if(i===0||i===1000)assert(s.y<1e-10);for(const [x,y] of [[s.x,s.y],[s.x+1.0*vx,s.y+1.0*s.vy],[s.x-1.5,s.y-1.0*g]])assert(x>=b.xmin&&x<=b.xmax&&y>=b.ymin&&y<=b.ymax);count++;}assert.throws(()=>state(14,14.7,1.1));console.log(count+' projectile states passed');
const fs=require("fs");const html=fs.readFileSync(require("path").join(__dirname,"../_static/interactives/projectile-components.html"),"utf8");const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.strictEqual(new Set(ids).size,ids.length);assert.deepStrictEqual(bounds(5,5),bounds(25,20));console.log("Unique IDs and fixed bounds passed");

assert.strictEqual((html.match(/class="result-symbol"/g)||[]).length,3);const B=bounds(), k=Math.min(550/(B.xmax-B.xmin),310/(B.ymax-B.ymin));assert(20+k*(B.ymax-B.ymin)<310);console.log("Compact bounds and grouped notation passed");

// Full slider domain: y+vy is concave in time; minimum is at landing.
const bottom=Number(html.match(/viewBox="0 0 600 (\d+)" role="img"/)[1]);
const lowest=20+k*(B.ymax+20);
assert(bottom>=lowest+1.6+2);assert(bottom-lowest<7);
assert.strictEqual(bottom,288);console.log('Fixed bottom crop and marker clearance passed');
