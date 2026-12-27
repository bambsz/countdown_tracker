"use strict";
const CACHE = "may2027-pwa-v1";
const ASSETS = ["./", "./index.html", "./style.css", "./countdown.js", "./manifest.webmanifest", "./icon-180.png", "./icon-192.png", "./icon-512.png"];
self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(ASSETS.map(path => new Request(path, {cache: "reload"})));
    await self.skipWaiting();
  })());
});
self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) {
      if (key.startsWith("may2027-pwa-") && key !== CACHE) await caches.delete(key);
    }
    await self.clients.claim();
  })());
});
self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin ||
      !url.href.startsWith(self.registration.scope)) return;
  const isNavigation = event.request.mode === "navigate";
  if (!isNavigation && !ASSETS.some(path => new URL(path, self.registration.scope).href === url.href)) return;
  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    if (isNavigation) {
      // Prefer cached shell, refreshed when a new worker version installs.
      return (await cache.match("./index.html")) || fetch(event.request);
    }
    return (await cache.match(event.request)) || fetch(event.request);
  })());
});
