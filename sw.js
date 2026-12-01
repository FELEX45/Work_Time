// Service worker: кэширует приложение, чтобы оно открывалось без интернета
// ВАЖНО: при каждом обновлении index.html меняйте CACHE_NAME (v2, v3, ...),
// иначе телефоны будут показывать старую версию из кэша.
const CACHE_NAME = "timesheet-v2";
const FILES_TO_CACHE = ["./", "./index.html"];

self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(FILES_TO_CACHE)));
  self.skipWaiting();
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys().then(names => Promise.all(names.filter(n => n !== CACHE_NAME).map(n => caches.delete(n))))
  );
  self.clients.claim();
});

// Сначала сеть (чтобы обновления прилетали сразу), при отсутствии — кэш
self.addEventListener("fetch", event => {
  event.respondWith(
    fetch(event.request)
      .then(response => {
        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy)).catch(() => {});
        return response;
      })
      .catch(() => caches.match(event.request).then(cached => cached || caches.match("./index.html")))
  );
});
