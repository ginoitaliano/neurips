# NeurIPS 2026 Reading Guide: Robot Learning & RL

A searchable, filterable guide to 67 NeurIPS 2026 papers on vision-language-action (VLA) models, world models, robot RL and LLM RL (GRPO/RLVR).

**Live:** https://ginoitaliano.github.io/neurips/

![Screenshot of the reading guide](screenshot.png)

## Features
- Filter by topic and priority (Top pick › Recommended › Worth a look), or show only papers that were checked individually.
- Search titles, notes, topics and poster locations.
- Star papers; stars are saved in your browser. "Copy starred" copies titles and OpenReview links.
- Filters are kept in the URL, so you can share a view, e.g. `#cat=C&tier=1` for top LLM RL picks.
- Works on phones and in dark mode. No build step and no dependencies.

## Run it locally
The page loads `papers.json`, so it needs to be served, not opened from disk.

```bash
git clone https://github.com/ginoitaliano/neurips.git
cd neurips
python3 -m http.server 8000   # then open http://localhost:8000
```

In VS Code you can also right-click `index.html` and choose **Open with Live Server** (Live Server extension).

## Publish with GitHub Pages
Settings › Pages › Deploy from a branch › `main`, folder `/ (root)`. The site appears at `https://ginoitaliano.github.io/neurips/`.

## Add or edit a paper
All data lives in `papers.json`. Each entry:

| Field | Meaning |
|---|---|
| `id` | OpenReview forum id (the part after `?id=` in the URL) |
| `t` | Title |
| `cat` | Topic code, `A`–`J` (labels are in `T` in `index.html`) |
| `src` | Priority code: `B0` top pick, `B1` recommended, `B2` worth a look, `IR` checked by reading (top pick), `IS` checked by skimming (recommended) |
| `loc` | Poster location from the official program |
| `n` | Note shown under "Why read it / what to check" (optional; use for checked papers) |

## Sources
- Some curated picks come from [Fractured Plane's NeurIPS 2026 reading list](https://www.fracturedplane.com/blog/2026/12/12/NeurIPS2026-Reading-List.html). It reflects its author's interests, not paper quality.
- The checked papers were found by scanning all 9,274 abstracts in [milarobotlearningcourse/neurips2026-papers](https://github.com/milarobotlearningcourse/neurips2026-papers). Notes are based on abstracts only; results were not reproduced.
- Poster locations come from the official NeurIPS 2026 program.
