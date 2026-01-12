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
