/* 墨戰三國：圖片從手機快取讀取（開機時已下載），找不到才上網抓 */
const C='sg-assets';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 if(!/\/(art|bea|city|fx)\/[^?]+\.(jpg|jpeg|png|webp)$/i.test(u.pathname))return;
 e.respondWith(caches.open(C).then(c=>c.match(r,{ignoreSearch:true})).then(m=>m||fetch(r)).catch(()=>fetch(r)))});
