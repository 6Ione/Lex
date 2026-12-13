# Lex Vision — After Hours 0.1.0
Original interactive rainy-city scenes for the stock PS5 browser. No audio, WebGL, WebAssembly, gamepad API, fullscreen, remote API, or dependencies required. Open `https://6ione.github.io/lex/vision/` through Game Base with JavaScript enabled. The existing root is the preserved v0.0.2 diagnostics checkpoint; it is unchanged. Upload the contents of `lex/` to the existing GitHub Pages repository; you can also upload only `vision/` to the existing root.

## Controls
Choose any of the six locations in the rail; use native clickable scene hotspots to explore. Atmosphere adjusts rain, lighting, fog, palette and render resolution. Ambient hides Lex controls (not Sony browser controls); exit using the button. Director advances every 45 seconds while visible, unpaused and outside a panel. Pause freezes visual time; Next/Previous navigate freely. Six fictional Ice Spice-themed editorial covers can be collected (two in Window Seat, one each in Corner Store, Last Train, rooftop, and café). These are original abstract/typographic fan-made designs, not commercial covers or official portraits; no artist endorsement. No copyrighted photographs or music included.

## Architecture
`js/scenes.js` declares scene geometry, `engine.js` handles Canvas 2D and animated layers, `app.js` handles interface, persistence and lifecycle. Original artwork is authored in `tools/make_art.py`, with SVG sources and optimized JPEGs in `assets/`. To regenerate assets on a development machine only: Python 3 with Pillow and CairoSVG. Website itself requires none of these. The 30 FPS target is not a measured PS5 performance claim. Adaptive mode may downshift to 768 × 432. Local storage is best effort, with session fallback. No external calls or telemetry.

## Hardware test
Open the page on PS5 firmware 14.40 (or later), enable JS, confirm all six scenes load and pointer hotspots work; change rain to zero, pause, switch locations, inspect magazines, enter/exit ambient, test director, close/reopen and check storage. Verify browser app switching and long-running performance. Desktop tests do not establish PS5 runtime performance or persistence.
