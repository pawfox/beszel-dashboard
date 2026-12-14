'use strict';

const path = require('path');
const express = require('express');

const app = express();
const PORT = Number(process.env.PORT) || 8091;
const ROOT = __dirname;

// Never cache the app shell itself via HTTP (the service worker handles caching).
app.use((req, res, next) => {
  res.set('Cache-Control', 'no-cache');
  next();
});

app.get('/healthz', (req, res) => res.json({ ok: true }));

app.use(
  express.static(ROOT, {
    index: 'index.html',
    setHeaders: (res, filePath) => {
      if (filePath.endsWith('.html') || filePath.endsWith('sw.js') || filePath.endsWith('.webmanifest')) {
        res.set('Cache-Control', 'no-cache');
      } else {
        res.set('Cache-Control', 'public, max-age=86400');
      }
    },
  })
);

// SPA-style fallback: unknown non-asset paths get the app shell.
app.get('*', (req, res, next) => {
  if (path.extname(req.path)) return next();
  res.sendFile(path.join(ROOT, 'index.html'));
});

app.listen(PORT, () => {
  console.log(`Beszel Fleet Monitor listening on http://0.0.0.0:${PORT}`);
});