import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

SCRATCH = Path(r"C:\Users\Fabio\.gemini\antigravity\scratch")
HUB = SCRATCH / "fabio-games-portfolio"
PUBLIC = HUB / "public"
COVERS_DIR = PUBLIC / "covers"
DATA_DIR = PUBLIC / "data"

CATALOG = [
    {
        "slug": "pachinko-defense",
        "dir": "pachinko-defense",
        "title": "Pachinko Defense",
        "genre": {"pt": "Pachinko · Tower Defense · Roguelite", "en": "Pachinko · Tower Defense · Roguelite"},
        "tagline": {
            "pt": "Misture física de pachinko, sinergias de relíquias e defesa contra ondas de chefes.",
            "en": "Blend pachinko physics, relic synergies, and wave-based boss defense.",
        },
        "tier": "steam-candidate",
        "itchStatus": "published",
        "liveUrl": "https://pachinko-defense.pachinko-defense.workers.dev",
        "itchUrl": "https://fabioferreira84.itch.io/pachinko-defense",
        "githubUrl": "https://github.com/FabioFerreira84/pachinko-defense",
        "coverCandidates": ["itch-assets/pachinko-defense-cover.png"],
        "accent": "#22d3ee",
    },
    {
        "slug": "professor-fc",
        "dir": "liga-raiz",
        "title": "Professor FC",
        "genre": {"pt": "Futebol Manager Retrô", "en": "Retro Football Manager"},
        "tagline": {
            "pt": "Gestão rápida de futebol raiz com ligas customizáveis (JSON), copa e áudio de estádio.",
            "en": "Fast-paced retro football management with custom JSON databases, cups, and stadium SFX.",
        },
        "tier": "steam-candidate",
        "itchStatus": "published",
        "liveUrl": "https://professor-fc.pages.dev",
        "itchUrl": "https://fabioferreira84.itch.io/professor-fc",
        "githubUrl": "https://github.com/FabioFerreira84/professor-fc",
        "coverCandidates": ["itch-assets/professor-fc-cover.png"],
        "gifCandidates": ["itch-assets/professor-fc-preview.webp", "itch-assets/professor-fc-preview.gif"],
        "accent": "#f5c542",
    },
    {
        "slug": "hardwood-coach",
        "dir": "hardwood-coach",
        "title": "Hardwood Coach",
        "genre": {"pt": "Basquete GM & Coach Sim", "en": "Basketball GM & Coach Sim"},
        "tagline": {
            "pt": "Simulador estilo americano com regras reais de troca, encaixe tático e quadra ao vivo.",
            "en": "American-style basketball sim with trade rules, roster fit chemistry, and live court view.",
        },
        "tier": "portfolio",
        "itchStatus": "published",
        "liveUrl": "https://hardwood-coach.pachinko-defense.workers.dev",
        "itchUrl": "https://fabioferreira84.itch.io/hardwood-coach",
        "githubUrl": "https://github.com/FabioFerreira84/hardwood-coach",
        "coverCandidates": ["itch-assets/hardwood-coach-cover.png"],
        "accent": "#f97316",
    },
    {
        "slug": "protocolo-zero",
        "dir": "protocolo-zero",
        "title": "Protocolo Zero",
        "genre": {"pt": "Card Battler Tático Sci-Fi", "en": "Sci-Fi Tactical Card Battler"},
        "tagline": {
            "pt": "Duelo tático em grid com 36 cartas de arte autoral coesa em estilo blueprint sci-fi.",
            "en": "Tactical grid duel featuring 36 cohesive dark sci-fi blueprint card illustrations.",
        },
        "tier": "portfolio",
        "itchStatus": "published",
        "liveUrl": "https://protocolo-zero.pachinko-defense.workers.dev",
        "itchUrl": "https://fabioferreira84.itch.io/protocolo-zero",
        "githubUrl": "https://github.com/FabioFerreira84/protocolo-zero",
        "coverCandidates": ["itch-assets/protocolo-zero-cover.png"],
        "accent": "#38bdf8",
    },
    {
        "slug": "operacao-rasante",
        "dir": "operacao-rasante",
        "title": "Operação Rasante",
        "genre": {"pt": "Arcade Shooter Top-Down", "en": "Top-Down Arcade Shooter"},
        "tagline": {
            "pt": "Ação frenética de caça a jato em desfiladeiro com rio procedural e combate direto.",
            "en": "Fast-paced canyon river jet fighter arcade action with procedural generation.",
        },
        "tier": "portfolio",
        "itchStatus": "published",
        "liveUrl": "https://operacao-rasante.pachinko-defense.workers.dev",
        "itchUrl": "https://fabioferreira84.itch.io/operacao-rasante",
        "githubUrl": "https://github.com/FabioFerreira84/operacao-rasante",
        "coverCandidates": ["itch-assets/operacao-rasante-cover.png"],
        "accent": "#fb923c",
    },
    {
        "slug": "breakout-arcade",
        "dir": "breakout-arcade",
        "title": "Breakout Arcade",
        "genre": {"pt": "Arcade Brick-Breaker (Phaser)", "en": "Arcade Brick-Breaker (Phaser)"},
        "tagline": {
            "pt": "Quebra-tijolos neon em Phaser com motor de simulação puro e bateria de testes.",
            "en": "Neon brick-breaker built with Phaser and a pure tested simulation core.",
        },
        "tier": "portfolio",
        "itchStatus": "published",
        "liveUrl": "https://breakout-arcade.pachinko-defense.workers.dev",
        "itchUrl": "https://fabioferreira84.itch.io/breakout-arcade",
        "githubUrl": "https://github.com/FabioFerreira84/breakout-arcade",
        "coverCandidates": ["itch-assets/breakout-arcade-cover.png"],
        "accent": "#c084fc",
    },
]


def git_info(repo: Path) -> tuple[str, str]:
    if not (repo / ".git").exists():
        return ("local", "")
    try:
        out = subprocess.check_output(
            ["git", "-C", str(repo), "log", "-1", "--format=%h|%cs"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if "|" in out:
            h, d = out.split("|", 1)
            return (h, d)
    except Exception:
        pass
    return ("local", "")


def scan_metrics(repo: Path) -> dict:
    src = repo / "src"
    pub = repo / "public"
    src_files = 0
    src_lines = 0
    test_files = 0
    if src.exists():
        for f in src.rglob("*"):
            if f.is_file() and f.suffix in {".ts", ".tsx", ".js", ".jsx"}:
                src_files += 1
                try:
                    src_lines += sum(1 for _ in f.open("r", encoding="utf-8", errors="ignore"))
                except Exception:
                    pass
                if ".test." in f.name or ".spec." in f.name:
                    test_files += 1
    imgs = 0
    audio = 0
    if pub.exists():
        for f in pub.rglob("*"):
            if not f.is_file():
                continue
            ext = f.suffix.lower()
            if ext in {".png", ".jpg", ".jpeg", ".webp"}:
                imgs += 1
            elif ext in {".ogg", ".mp3", ".wav", ".m4a"}:
                audio += 1
    return {
        "srcFiles": src_files,
        "srcLines": src_lines,
        "testFiles": test_files,
        "images": imgs,
        "audioFiles": audio,
    }


def main() -> None:
    COVERS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    games = []
    for item in CATALOG:
        repo = SCRATCH / item["dir"]
        if not repo.exists():
            continue
        commit_hash, commit_date = git_info(repo)
        metrics = scan_metrics(repo)
        cover_url = ""
        for rel in item["coverCandidates"]:
            cand = repo / rel
            if cand.exists():
                dst = COVERS_DIR / f"{item['slug']}{cand.suffix.lower()}"
                shutil.copy2(cand, dst)
                cover_url = f"./covers/{dst.name}"
                break
        gif_url = ""
        for rel in item.get(
            "gifCandidates",
            [f"itch-assets/{item['slug']}-preview.webp", f"itch-assets/{item['slug']}-preview.gif"],
        ):
            cand = repo / rel
            if cand.exists():
                dst = COVERS_DIR / f"{item['slug']}-preview{cand.suffix.lower()}"
                shutil.copy2(cand, dst)
                gif_url = f"./covers/{dst.name}"
                break
        games.append(
            {
                "slug": item["slug"],
                "title": item["title"],
                "genre": item["genre"],
                "tagline": item["tagline"],
                "tier": item["tier"],
                "itchStatus": item["itchStatus"],
                "liveUrl": item["liveUrl"],
                "itchUrl": item["itchUrl"],
                "githubUrl": item["githubUrl"],
                "coverUrl": cover_url,
                "gifUrl": gif_url,
                "accent": item["accent"],
                "commit": commit_hash,
                "updatedAt": commit_date,
                "metrics": metrics,
            }
        )

    payload = {
        "owner": "Fabio Ferreira",
        "brand": "Fabio Labs — Indie Games",
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "totals": {
            "games": len(games),
            "published": sum(1 for g in games if g["itchStatus"] == "published"),
            "steamCandidates": sum(1 for g in games if g["tier"] == "steam-candidate"),
            "audioFiles": sum(g["metrics"]["audioFiles"] for g in games),
            "testFiles": sum(g["metrics"]["testFiles"] for g in games),
            "srcLines": sum(g["metrics"]["srcLines"] for g in games),
        },
        "games": games,
    }

    out = DATA_DIR / "portfolio.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Synced {len(games)} games -> {out}")


if __name__ == "__main__":
    main()
