# Fabio Labs — Indie Games Portfolio

**Live Site:** https://fabio-games-portfolio.pachinko-defense.workers.dev

[🇧🇷 Português](#-portfólio-de-jogos--fabio-labs)

Static web portfolio showcasing browser-based indie games and prototypes built by Fábio Ferreira, deployed on **Cloudflare Workers Static Assets**.

## What's inside

- `public/` — Static SPA (`index.html`, `styles.css`, `app.js`), cover art, and generated `data/portfolio.json`
- `scripts/sync_portfolio.py` — Sync script that builds the portfolio data manifest
- `wrangler.jsonc` — Cloudflare Workers Static Assets configuration

## Deploy

```bash
npx wrangler deploy
```

---

# Portfólio de Jogos — Fabio Labs

**Site ao vivo:** https://fabio-games-portfolio.pachinko-defense.workers.dev

[🇺🇸 English](#fabio-labs--indie-games-portfolio)

Portfólio estático reunindo os jogos e protótipos para navegador desenvolvidos por Fábio Ferreira, publicado via **Cloudflare Workers Static Assets**.

## Estrutura

- `public/` — SPA estática (`index.html`, `styles.css`, `app.js`), capas dos jogos e `data/portfolio.json`
- `scripts/sync_portfolio.py` — Script que gera/atualiza o manifesto de dados do portfólio
- `wrangler.jsonc` — Configuração de deploy no Cloudflare Workers Static Assets

## Deploy

```bash
npx wrangler deploy
```
