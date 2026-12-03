/* Curso EXANI-II · funciona sin internet · versión 2026-12-03 12:38 */
const V='exani-43b6714241a4';
const FILES=['./',"content/bio.json","content/cexp.json","content/cl.json","content/cs.json","content/csoc.json","content/guia.json","content/ing.json","content/pm.json","content/prem.json","content/qui.json","content/ri.json","fonts/figtree-latin-wght-italic.woff2","fonts/figtree-latin-wght-normal.woff2","fonts/fonts.css","fonts/source-serif-4-latin-wght-italic.woff2","fonts/source-serif-4-latin-wght-normal.woff2","icons/apple-touch-icon.png","icons/favicon-32.png","icons/icon-192.png","icons/icon-512.png","icons/maskable-512.png","index.html","manifest.webmanifest"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('exani-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(r,{ignoreSearch:true}).then(hit=>hit||fetch(r).then(res=>{if(res.ok&&res.type==='basic')c.put(r,res.clone());return res}).catch(()=>r.mode==='navigate'?c.match('./'):Response.error()))))});
