// Roswell-only cache. Scope is this folder (/roswell/ when the Woodstock site is the parent).
// Do not delete other caches: the Woodstock worker uses ph-v10, and this worker must not wipe it.
const C = 'ph-roswell-v1';
const F = ['./', 'index.html', 'engine.js', 'stories/roswell.json', 'manifest.json',
  'images/1.jpg', 'images/2.jpg', 'images/3.jpg', 'images/4.jpg', 'images/6.jpg',
  'images/7.jpg', 'images/8.jpg', 'images/11.jpg', 'images/12.jpg', 'images/13.jpg'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ph-roswell-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())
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
