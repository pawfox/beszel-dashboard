# Beszel Fleet Monitor

A landscape-optimized PWA that cycles through systems across **multiple Beszel hub instances**, showing CPU, RAM, disk, temperature, uptime, load, and more in a large-text UI tuned for iPhone (landscape).

## Features

- Multi-instance: add/edit/delete any number of Beszel hubs (URL + email + password)
- Authenticates against the hub's PocketBase API (`/api/collections/users/auth-with-password`), caches the JWT, re-auths on 401
- Cycles through every system nonstop, one big card at a time (configurable dwell time, default 3 min)
- Manual navigation: swipe, tap arrows, or set dwell to 0 for manual-only
- Large radial gauges for CPU / RAM / disk, plus temp, uptime, load, network, GPU/battery/containers
- Offline app shell via service worker (API traffic is never cached)
- Credentials stored only in the browser's `localStorage` on-device (plaintext — see warning in the app)

## Run with Docker

```bash
docker compose up -d --build
```

Serves on **http://localhost:8091** (override with `PORT`).

## Run without Docker

```bash
npm install
npm start
```

## Install on iPhone

1. Host it somewhere reachable from the phone (LAN IP, Tailscale, or any HTTPS host).
2. Open the URL in Safari → Share → **Add to Home Screen**.
3. Launch from the home screen icon for the standalone landscape app.

> Note: service workers require HTTPS or localhost. Over plain HTTP on a LAN IP the app still works, but won't register the service worker (no offline shell caching). Tailscale or a reverse proxy with TLS solves this.

## Beszel authentication

Create a regular user in your Beszel hub (hub web UI → Settings → Users), then use that email/password in the app's settings screen. The app uses the standard PocketBase `users` auth endpoint — **not** the `superusers` endpoint, which doesn't work for this.

## Data mapping

Live stats come from each `systems` record's `info` JSON blob (short keys defined by the hub's `Info` struct): `cpu`, `mp` (mem %), `dp` (disk %), `dt` (temp), `u` (uptime), `la` (load avg), `bb` (bandwidth bytes/s), `g` (GPU %), `bat`, `cn` (containers). Record `status` is one of `up` / `down` / `paused` / `pending`.