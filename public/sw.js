// Minimal service worker — installability + a light app-shell cache.
// Deliberately network-first for everything: this app's content (lessons,
// listening audio, Supabase data) changes constantly, so a stale cache is
// worse than no cache. Only the shell itself gets a cache fallback, for
// offline-launch and flaky-connection resilience.

const CACHE_NAME = 'lingrow-shell-v2';
const SHELL_ASSETS = ['/', '/manifest.json', '/logo.png'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(SHELL_ASSETS)).catch(() => {})
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return; // never intercept Supabase/API/CDN calls

  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy)).catch(() => {});
        }
        return response;
      })
      .catch(async () => {
        const cached = await caches.match(event.request);
        if (cached) return cached;
        // Only a page may fall back to the shell: HTML in place of a script or an
        // image breaks it.
        const shell = event.request.mode === 'navigate' && (await caches.match('/'));
        return shell || Response.error();
      })
  );
});
