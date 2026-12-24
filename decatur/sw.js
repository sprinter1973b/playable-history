// Decatur-only cache. Scope is this folder (/decatur/ when the Woodstock site is the parent).
// Do not delete other caches: Woodstock uses ph-v10, and Roswell uses ph-roswell-v1.
const C = 'ph-decatur-v1';
const F = ['./', 'index.html', 'engine.js', 'stories/decatur.json', 'manifest.json',
  'images/1.jpg', 'images/2.jpg', 'images/3.jpg', 'images/4.jpg', 'images/5.jpg',
  'images/7.jpg', 'images/9.jpg', 'images/10.jpg', 'images/12.jpg', 'images/13.jpg', 'images/14.jpg'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ph-decatur-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())
));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  if (u.origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const k = r.clone(); caches.open(C).then(c => c.put(e.request, k)); }
    return r;
  }).catch(() => caches.match(e.request)));
});
