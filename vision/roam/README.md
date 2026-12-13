# Lex Vision — After Hours / Free Roam v0.3.0

An original first-person atmospheric walking experience for the stock PS5 browser. No enemies, combat, objectives, timers, accounts, external services, or audio. The renderer projects a 2D map into a first-person 3D perspective using software raycasting and Canvas 2D. Furniture uses original billboard sprites; this is not full polygonal 3D. All included art is original procedural/pixel artwork. Ice Spice is referenced by name in fictional fan editorial objects, not actual magazine covers or photographs; no affiliation or endorsement is implied.

## Deployment

This is an **add-on**, not a replacement. Merge the supplied `vision/roam/` directory into the root of your existing Lex GitHub repository. Keep the existing root and `vision/` files unchanged. Commit and push to the same GitHub Pages publishing branch. Open `https://6ione.github.io/lex/vision/roam/?v=030` (or your own Pages URL). The Cinema link returns to the existing `vision/` page. The Foundation remains at the root. No build step or backend is needed. Enable JavaScript in PS5 browser settings.

## Controls

- D-pad / Arrow Up: walk forward; Down: backward; Left/Right: turn. W/S/A/D are desktop equivalents; Q/E strafe. The movement key listener prevents default page scrolling while exploring. A single press advances a small step, repeating keydown events sustain movement; a timeout stops lost keyup events. Menus preserve native browser navigation.
- Pointer: click the movement buttons for a small step, or hold where the browser delivers down/up events. Click Interact when the prompt identifies a nearby object. The same interaction is possible by clicking the scene or pressing Enter/Space when not on another focused control.
- Atmosphere > Cursor steering (off by default): move the browser pointer over the outer parts of the picture to walk or turn. Center the pointer or leave the picture to stop. Steering expires 450 ms after the last movement event. This may let the DualSense stick steer via the browser cursor if it emits pointer movement events; it is not raw controller input.
- Raw Gamepad API, when exposed: standard gamepad axes and D-pad, Cross/A for interaction. This path is optional; v0.0.2 reported Gamepad API unsupported on PS5. No claim that it works on PS5.
- Rest: hide our HUD, stay still and watch. Return to walking resumes. Browser/console chrome cannot be hidden.
- Places: jump to any of the three active maps. Doors allow travel between them. Approach the door, face it, and select Interact. No progression barriers.
- Atmosphere: rain and lighting 0–100%; quality Auto (480×270, drops to 320×180 after two low-rate sampling windows), Low (320×180), High (640×360). Settings, last location and discovered magazine IDs are stored locally if permitted. This is not a save of exact player coordinates.

## World

Window Seat (apartment), Rainline District (outdoor street) and Afterlight Café are walkable and connected by door transitions. Other cinematic locations remain in the preserved v0.2.0. Original artwork includes textured walls, floors, city views and furniture, vending machines, benches and three fictional Ice Spice editorial collectibles. Rain moves outdoors and on window textures; streetlights create simple procedural pools of light. Indoor spaces have fixed-height ceilings. World scale and art are intentionally retro. The room geometry is grid based and sprites face the camera; there is no vertical look, free-form 3D mesh, or audio.

## Source layout

`index.html` — UI and entry point; `css/roam.css` — viewport/HUD; `js/world.js` — map geometry and object definitions; `js/engine.js` — renderer, collision and ray queries; `js/app.js` — input, lifecycle, menus, interaction, preferences; `assets/` — local PNG artwork; `tools/make_art.py` — reproducible art source (Pillow and DejaVu Sans Bold required only to regenerate art); `tests/smoke.py` — isolated desktop regression harness (Python + Playwright + Chromium). The deployed page needs none of the developer tools.

## Validation and limitations

JavaScript syntax and desktop smoke tests passed using an isolated Chromium document at 1540×700 with embedded copies of the actual assets and simulated local storage. The test covers movement, collision, doorway visibility, physical cafe-to-street door travel, all three locations, cursor steering, quality selection, rest/resume and simulated storage reload. The environment blocked normal browser navigation; real hosted loading, sustained PS5 performance, actual DualSense events/held-button behavior, gamepad enumeration and storage persistence are not verified. No PS5 hardware testing was performed by the developer. Target is approximately 30 rendering updates per second, not a guarantee. The browser can pause or close the scene. Inspect performance on device and choose Low if needed. No data is intentionally transmitted by the app.

## PS5 acceptance test

1. Open the URL in Game Base. Confirm AFTER HOURS / 03 and select Enter the city.
2. Tap and hold D-pad Up, then release. Confirm walking and a clean stop. Try Down, Left and Right; check bottom-right key readout. Try on-screen buttons if the browser consumes arrows.
3. Walk into a wall and confirm you cannot pass through. Find an AFTER HOURS door; face it and choose Interact. Use Places if navigation is difficult.
4. Approach a magazine or lamp; inspect it or toggle lighting. Select Rest and return to walking.
5. Enable Cursor steering and test the DualSense cursor near picture edges. Center it and verify movement stops. Turn the setting off if not useful.
6. Check the FPS readout while walking in Rainline. Choose Low if needed. Close and reopen to test preference persistence.
7. Report firmware, which button events work, approximate sustained FPS and any visible problems. Preserve v0.2.0 as a fallback.
