# Lex Central 0.1.0 — Your digital space

Independent static web experience, PS5 first. No jailbreak, account, dependencies or build step required. The public launcher uses normal browser navigation only. Security research can be documented separately in Labs; no firmware exploit or payload code is included.

## Deploy
Extract ZIP, copy the **contents** of `lex/` into the repository root (do not copy over `.git`). GitHub Pages: deploy from branch `main`, `/ (root)`, HTTPS. If already using a workflow, retain only one deployment method. Open `https://6ione.github.io/lex/?v=100` after deploy. Existing root `assets/` can stay for old cached clients; new Foundation uses `foundation/assets/`.

- `/` Central 0.1.0
- `/foundation/` Foundation 0.0.2 (relocated; return link only)
- `/vision/` Cinema 0.2.0 (return links only)
- `/vision/roam/` Free Roam 0.3.0 (return link only)
- `/network/` Network 0.1.0 (manual same-origin HTTP timing)

Arrow keys select nearby visible controls in Central; Enter/click activates. PS5 Game Base browser may handle some keys itself. No raw Gamepad API is needed. JavaScript-disabled visitors can still use ordinary links; enable JavaScript under Settings → System → Web Browser to use applications. Existing experience storage uses the same origin, and Central uses its own `lex.central.v1` key. Favorites reorder the launcher; Continue records last launched app, not a saved player location. All app links are local and same-tab. Preferences reset affects only Central. Daily footer line uses device date, not server data. No tracking or telemetry added; hosting provider processes normal HTTP requests.

## Extend
Create independent app directory with index.html. Add an entry in central/js/registry.js, and a matching `article.tile` in index.html with `data-id`, `data-kind`, app link `data-app`, optional favorite button `data-fav`; CSS thumbnail optional. Static markup preserves no-JS navigation. Category views are generated from these tiles. Keep app state namespaced; include a relative return link to Central. Avoid third-party scripts, heavy animation, or unverified WebKit APIs. No arbitrary remote code loading. Labs documents ideas and compatibility evidence; do not claim firmware support based on UA alone.

## Checkpoints
Packaged from original release archives. Only the three HTML entrypoints have minimal navigation edits; their CSS, JavaScript, assets and tools retain original bytes. Keep the original release ZIPs as canonical snapshots. The root now serves Central instead of Foundation. Existing Foundation relative assets are moved together. No live repo modification is performed by this package.

## Hardware acceptance
Enable JavaScript, open root, test all four directions, Cross/click, both Explore links, all return links, favorites, settings, reset, Network run and stop, reload and verify preferences. Run the previously established app-specific tests. Browser chrome cannot be removed by Central. Verify actual hosted routes and console performance before promoting this to a hardware checkpoint.
