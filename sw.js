// Mode hors ligne : ne s'active qu'en HTTPS (GitHub Pages) ou sur localhost.
// Réseau d'abord (mises à jour), cache en secours sans connexion. Changer VERSION pour purger.
const VERSION = "solitaire-breton-v5";
const FIGS = ["valet", "dame", "roi"].flatMap(f => ["hermine", "triskell", "fraise", "coquille"].map(s => `cartes/${f}-${s}.jpg`));
const CORE = ["./", "index.html", "manifest.webmanifest", "icones/icone-180.png", "icones/icone-192.png", "icones/icone-512.png", ...FIGS];

self.addEventListener("install", e => {
  // allSettled : un portrait manquant (ex. roi-coquille pas encore généré) ne bloque pas l'installation
  e.waitUntil(caches.open(VERSION).then(c => Promise.allSettled(CORE.map(u => c.add(u)))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    fetch(e.request)
      .then(res => { if (res.ok){ const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return res; })
      .catch(() => caches.match(e.request, {ignoreSearch: true}))
  );
});
