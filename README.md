# SpriteRack

**[Try online](https://mreb-dev.github.io/SpriteRack/)** · **[Download offline ZIP](https://github.com/MrEb-Dev/SpriteRack/releases/download/v0.1.0/SpriteRack-v0.1.0.zip)** · **[Report a problem](https://github.com/MrEb-Dev/SpriteRack/issues/new?template=bug.md)**

[简体中文](README.zh-CN.md) · MIT

**Mark one hand. Preview a whole rack of equipment. Export one transparent sprite atlas.**

![SpriteRack](demo.gif)

[MP4](demo.mp4) · [Sample](sample.png) · [Atlas](example-atlas.png) · [JSON](example.json)

Open the downloaded `index.html` in a modern browser. No install, server, account, API key or network requests. All sample art is drawn locally. Use **Sample PNG** to save the original animation.

## Try it

1. Watch the fixed and tracked previews. Select Starblade, Amber or Frost. Pause on frame 4 to see the difference.
2. To use your own transparent PNG, set columns and rows **before** selecting Load sheet. Each cell must be 8–128 px wide and tall. Up to 64 cells. Use a full grid with no padding between cells.
3. Click the hand in the right preview and choose **Track unlocked**. Click a thumbnail to pause. Click the preview again or nudge with arrow keys. Corrections lock automatically (◆). Clear Lock frame to allow future recalculation.
4. Choose **Add gear PNG**, then click the equipment thumbnail beside the rack to define its grip. Remove unwanted items. Up to eight items, each 96 × 96 px or smaller, 8 MB per PNG.
5. Download both **Export atlas** and **JSON**. Changes are in memory only. Loading a new character clears tracking. Reset reloads the built-in demo.

## Output

Each equipment item occupies one full input grid, stacked vertically in rack order. The atlas adds transparent clearance for gear. JSON uses zero-based coordinates in pixels from the top left. Each hand position is relative to its original cell. Add `sourceOffset` to place it within an atlas cell. The equipment top left is that sum minus the item's grip. The image already includes equipment. JSON is metadata, not a project backup.

Maximum export is 24 million pixels and 16,384 px per side. Reduce grid or rack size if needed. Browser limits may be lower.

## Limits and tests

Local 7 × 7 pixel matching estimates translation only. Turns, repeated colors, motion blur and occlusion may need manual corrections. Gear is painted over the character at source scale with fixed rotation. No engine-specific importer is included.

For the optional integration test, install Python, Pillow, Playwright and Google Chrome. Run `python smoke.py`. It checks the built-in positions, PNG and JSON downloads, a two-row reimport, correction locks and custom equipment.

When reporting a problem, include browser, cell dimensions, frame index and expected versus observed coordinates. Share artwork only if you own it or have permission.
