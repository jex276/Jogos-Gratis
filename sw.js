const SHELL = 'jg-shell-v1';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

// App shell: rede primeiro, cache se offline. games.json nunca é servido da cache aqui.
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (url.origin !== location.origin || url.pathname.endsWith('games.json')) return;
  e.respondWith(
    fetch(e.request).then(r => {
      const copy = r.clone();
      caches.open(SHELL).then(c => c.put(e.request, copy));
      return r;
    }).catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});

// Guarda os ids já conhecidos (o service worker não lê o localStorage).
async function setKnown(ids) {
  const c = await caches.open('jg-state');
  await c.put('known', new Response(JSON.stringify(ids)));
}
async function getKnown() {
  const r = await (await caches.open('jg-state')).match('known');
  return r ? r.json() : null;
}
self.addEventListener('message', e => { if (e.data?.known) e.waitUntil(setKnown(e.data.known)); });

async function check() {
  const data = await (await fetch('games.json?t=' + Date.now(), { cache: 'no-store' })).json();
  const now = data.games.filter(g => g.status === 'agora');
  const known = await getKnown();
  await setKnown(data.games.map(g => g.id));
  if (!known) return;
  const fresh = now.filter(g => !known.includes(g.id));
  if (!fresh.length) return;
  await self.registration.showNotification(
    fresh.length === 1 ? 'Jogo grátis novo' : `${fresh.length} jogos grátis novos`,
    { body: fresh.slice(0, 4).map(g => g.title).join(', '), icon: 'icons/icon-192.png', badge: 'icons/icon-192.png', tag: 'jogos' }
  );
}
self.addEventListener('periodicsync', e => { if (e.tag === 'jogos') e.waitUntil(check()); });

self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: 'window' }).then(cs => cs[0] ? cs[0].focus() : self.clients.openWindow('./')));
});
