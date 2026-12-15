# NeurIPS 2026 Reading Guide: RL Post-Training, Agents & Systems

[![CI/CD](https://github.com/ginoitaliano/neurips/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/ginoitaliano/neurips/actions/workflows/ci-cd.yml)

A searchable guide to 57 NeurIPS 2026 papers on LLM RL post-training (GRPO/RLVR), LLM agents, RL for games and multi-agent systems, and the systems that train them. Every paper has a short note on what it claims and what to check.

**Live:** https://ginoitaliano.github.io/neurips/

![Screenshot of the reading guide](screenshot.png)

## Features
- Four topics: LLM RL post-training, LLM agents, games & multi-agent RL, RL training systems.
- Filter by topic and priority (Top pick › Recommended › Worth a look). Orals and spotlights are badged.
- Search titles, authors, notes, topics and poster locations.
- Star papers; stars are saved in your browser. "Copy starred" copies titles and OpenReview links.
- Filters are kept in the URL, so you can share a view, e.g. `#cat=D&tier=1` for the top RL systems picks.
- Works on phones and in dark mode. No build step and no dependencies.

## Run it locally
The page loads `papers.json`, so it needs to be served, not opened from disk.

```bash
git clone https://github.com/ginoitaliano/neurips.git
cd neurips
python3 -m http.server 8000   # then open http://localhost:8000
```

In VS Code you can also right-click `index.html` and choose **Open with Live Server** (Live Server extension).

## CI/CD
`.github/workflows/ci-cd.yml` runs on every pull request and every push to `main`:

1. **Validate** (`scripts/validate_papers.py`): `papers.json` parses, every entry has the required fields, topic and priority codes match the ones in `index.html`, ids, titles and poster boards (within a session) are unique. Missing authors or notes show up as warnings.
2. **Smoke test** (`tests/smoke_test.py`): serves the site, opens it in headless Chromium, and checks that all papers render, filters and search work, filters round-trip through the URL, stars survive a reload, and the console has no errors.
3. **Deploy**: on `main` only, and only if both checks pass, publishes `index.html` and `papers.json` to GitHub Pages.

Run the checks locally:

```bash
python3 scripts/validate_papers.py
pip install playwright && python3 -m playwright install chromium
python3 tests/smoke_test.py
```

One-time setup: Settings › Pages › Source › **GitHub Actions**. The site is published at `https://ginoitaliano.github.io/neurips/`.

## Add or edit a paper
All data lives in `papers.json`. Each entry:

| Field | Meaning |
|---|---|
| `id` | OpenReview forum id (the part after `?id=` in the URL) |
| `t` | Title |
| `a` | Authors: first three, then "et al." |
| `cat` | Topic code: `A` LLM RL post-training, `B` LLM agents, `C` games & multi-agent RL, `D` RL training systems (labels are in `T` in `index.html`) |
| `src` | Priority: `B0` top pick, `B1` recommended, `B2` worth a look |
| `loc` | Poster location as `Site · Poster Session N · #Board` |
| `aw` | `Oral`, `Spotlight`, or empty |
| `n` | Note shown under "Why read it / what to check" |

## Sources
- Papers were selected by scanning all 9,274 accepted-paper abstracts in [milarobotlearningcourse/neurips2026-papers](https://github.com/milarobotlearningcourse/neurips2026-papers), which also supplies authors, poster sessions and oral/spotlight status. A few picks come from [Fractured Plane's NeurIPS 2026 reading list](https://www.fracturedplane.com/blog/2026/12/12/NeurIPS2026-Reading-List.html).
- The selection reflects one reader's interests, not paper quality. Notes are based on abstracts only; results were not reproduced.
