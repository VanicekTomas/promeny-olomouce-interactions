# Proměny Olomouce v čase – interaction log visualisation (v2)

Static, GitHub Pages–friendly web visualisation showing URL-driven state changes as a Gantt-like timeline.

## What it shows
- X axis: time (computed as a cumulative sum of `Duration`)
- Y axis: participant (P01…)
- Two rows per participant: `Left` and `Right`
- Rectangle width: `Duration`
- Hover tooltip: metadata including `Type`, `Zoom`, and Lat/Lon (if present)
- `Type` transitions: thin vertical ticks at the change time
- Legend: per-map toggles (hide/show)

## UI changes requested
- Light theme (white background, dark text).
- Task selector (default: Task1 only, full width). Option to show all tasks stacked.
- British English UI copy.
- Collapsible legend in a side panel (no overlap with charts).
- Zoom labels removed from rectangles (to avoid overlaps); zoom is kept in the tooltip.
- Colour scheme grouped by category:
  - Names containing **"ortofoto"**: one colour
  - **"ortofoto-2024"**: highlighted colour
  - Everything else (historical maps): second colour

## Run locally
Because the page fetches `data.json`, use a local HTTP server:
```bash
python -m http.server 8000
```
Open `http://localhost:8000`.

## Publish on GitHub Pages
Upload `index.html` and `data.json` to the repository root and enable GitHub Pages from the main branch.
