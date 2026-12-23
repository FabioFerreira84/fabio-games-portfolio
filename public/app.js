const COPY = {
  pt: {
    heroTitle: "Catálogo de Jogos",
    heroSub: "Projetos jogáveis direto no navegador, sincronizados automaticamente dos repositórios locais.",
    search: "Buscar jogo ou gênero...",
    filters: {
      all: "Todos",
      steam: "Candidatos Steam",
      published: "No ar (itch.io)",
      draft: "Em Draft",
    },
    stats: {
      games: "jogos",
      pub: "no ar",
      steam: "candidatos Steam",
      audio: "SFX .ogg",
      tests: "arq. teste",
      lines: "linhas src/",
    },
    badges: {
      steam: "Steam Cand.",
      published: "Publicado",
      draft: "Draft",
    },
    actions: {
      play: "Jogar",
      itch: "itch.io",
      github: "GitHub",
    },
    empty: "Nenhum jogo encontrado para este filtro.",
    sync: "Último sync:",
  },
  en: {
    heroTitle: "Game Catalog",
    heroSub: "Browser-playable indie games, automatically synced from local repositories.",
    search: "Search game or genre...",
    filters: {
      all: "All",
      steam: "Steam Candidates",
      published: "Live (itch.io)",
      draft: "Draft",
    },
    stats: {
      games: "games",
      pub: "live",
      steam: "Steam candidates",
      audio: "SFX .ogg",
      tests: "test files",
      lines: "src/ lines",
    },
    badges: {
      steam: "Steam Cand.",
      published: "Published",
      draft: "Draft",
    },
    actions: {
      play: "Play",
      itch: "itch.io",
      github: "GitHub",
    },
    empty: "No games match this filter.",
    sync: "Last sync:",
  },
};

let lang = "pt";
let filter = "all";
let data = null;

const el = (id) => document.getElementById(id);

function renderStats() {
  const c = COPY[lang].stats;
  const t = data.totals;
  el("statsBar").innerHTML = [
    `<div class="stat-chip"><strong>${t.games}</strong>${c.games}</div>`,
    `<div class="stat-chip"><strong>${t.published}</strong>${c.pub}</div>`,
    `<div class="stat-chip"><strong>${t.steamCandidates}</strong>${c.steam}</div>`,
    `<div class="stat-chip"><strong>${t.audioFiles}</strong>${c.audio}</div>`,
    `<div class="stat-chip"><strong>${t.testFiles}</strong>${c.tests}</div>`,
    `<div class="stat-chip"><strong>${t.srcLines.toLocaleString()}</strong>${c.lines}</div>`,
  ].join("");
}

function renderFilters() {
  const f = COPY[lang].filters;
  el("filters").innerHTML = Object.keys(f)
    .map(
      (key) =>
        `<button type="button" class="filter-btn ${filter === key ? "active" : ""}" data-filter="${key}">${f[key]}</button>`
    )
    .join("");
  el("filters")
    .querySelectorAll("button")
    .forEach((btn) => {
      btn.addEventListener("click", () => {
        filter = btn.dataset.filter;
        renderFilters();
        renderGrid();
      });
    });
}

function renderGrid() {
  const c = COPY[lang];
  const q = el("searchInput").value.trim().toLowerCase();
  const filtered = data.games.filter((g) => {
    if (filter === "steam" && g.tier !== "steam-candidate") return false;
    if (filter === "published" && g.itchStatus !== "published") return false;
    if (filter === "draft" && g.itchStatus !== "draft") return false;
    if (!q) return true;
    const hay = `${g.title} ${g.genre[lang]} ${g.tagline[lang]}`.toLowerCase();
    return hay.includes(q);
  });

  if (filtered.length === 0) {
    el("grid").innerHTML = `<div class="empty">${c.empty}</div>`;
    return;
  }

  el("grid").innerHTML = filtered
    .map((g) => {
      const m = g.metrics;
      const cover = g.coverUrl
        ? `<img class="cover-static" src="${g.coverUrl}" alt="${g.title}" loading="lazy" />${
            g.gifUrl
              ? `<img class="cover-gif" src="${g.gifUrl}" alt="${g.title} gameplay" loading="lazy" />`
              : ""
          }`
        : `<div class="cover-fallback">${g.title}</div>`;
      const steamBadge = g.tier === "steam-candidate" ? `<span class="badge steam">${c.badges.steam}</span>` : "";
      const statusBadge =
        g.itchStatus === "published"
          ? `<span class="badge pub">${c.badges.published}</span>`
          : `<span class="badge draft">${c.badges.draft}</span>`;
      const playHref = g.liveUrl || g.itchUrl;
      const metaParts = [
        `${m.srcLines.toLocaleString()}L`,
        `${m.testFiles} tests`,
        m.audioFiles ? `${m.audioFiles} .ogg` : null,
        m.images ? `${m.images} imgs` : null,
        g.commit !== "local" ? `#${g.commit}` : null,
      ].filter(Boolean);

      return `
        <article class="card" style="--accent:${g.accent}">
          <div class="cover-wrap">
            ${cover}
            <div class="badges">${steamBadge}${statusBadge}</div>
          </div>
          <div class="body">
            <div class="genre">${g.genre[lang]}</div>
            <h2>${g.title}</h2>
            <p class="tagline">${g.tagline[lang]}</p>
            <div class="meta">${metaParts.map((p) => `<span>${p}</span>`).join("")}</div>
            <div class="actions">
              <a class="btn primary" href="${playHref}" target="_blank" rel="noreferrer">${c.actions.play}</a>
              <a class="btn" href="${g.itchUrl}" target="_blank" rel="noreferrer">${c.actions.itch}</a>
              <a class="btn" href="${g.githubUrl}" target="_blank" rel="noreferrer">${c.actions.github}</a>
            </div>
          </div>
        </article>
      `;
    })
    .join("");
}

function renderAll() {
  const c = COPY[lang];
  el("heroTitle").textContent = c.heroTitle;
  el("heroSub").textContent = c.heroSub;
  el("searchInput").placeholder = c.search;
  el("langToggle").textContent = lang === "pt" ? "EN" : "PT";
  el("syncStamp").textContent = `${c.sync} ${data.generatedAt}`;
  renderStats();
  renderFilters();
  renderGrid();
}

el("langToggle").addEventListener("click", () => {
  lang = lang === "pt" ? "en" : "pt";
  renderAll();
});
el("searchInput").addEventListener("input", renderGrid);

fetch("./data/portfolio.json")
  .then((r) => r.json())
  .then((json) => {
    data = json;
    renderAll();
  })
  .catch(() => {
    el("grid").innerHTML = `<div class="empty">Erro ao carregar portfolio.json.</div>`;
  });
