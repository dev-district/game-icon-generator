# Revision and delivery bench

## Edit from the accepted version

Keep a brief record of the source, requested delta and protected features. Save the result under a new name. A generated edit may redraw nearby details. If exact preservation is essential, use a localized mask or editable layers when available and compare the unchanged areas. Avoid promising pixel identity after a generative pass.

| Source | Change | Rebuild | Preserve |
| --- | --- | --- | --- |
| Meteor with rope | Remove rope and burst | Bare facets across the knot, lava seams, clear alpha in the sky, outer rim beside P | Both rows, flame direction, cool/warm split |
| Headtap with reticle | Remove sight | Clear center above word and arc below it, uninterrupted rim at baseline | Width, silver/red seam, small outer wedges |
| Wide logo | Fit a square | Add transparent space above and below, center the visual weight | Aspect ratio and spelling |
| Title with typo | Repair text | Whole affected glyph and its side face | Adjacent spacing, material, line breaks |

If the user asks why a symbol was chosen, explain the design idea. Edit when they request a change or clearly reject the element.

## Inspect at three scales

1. **Full size**. Trace the outline from the topmost tip back around. Inspect cutouts, tips and the gaps near the ends of the word. Look for stray opaque pixels, gray halos, clipped outlines, duplicate letters, accidental signatures and fractures in thin strokes.
2. **Typical display**. Look at a 256 px preview on white and near-black, then over a busy game screenshot if supplied. The edge should hold on both light and dark. A white sticker rim can be intentional. A loose cloudy fringe beyond it is a defect.
3. **Small**. Try 128 and 64 px wide at actual size. Read without zooming. If the first read is a flame or a glare instead of the title, shrink the hero or simplify the face reflection. A long title may require a separate compact treatment. These widths are design tests, not platform specifications.

## Transparency and dimensions

A black preview can mean the viewer is displaying transparency on black. A checkerboard can also be baked into an opaque file. Test actual alpha. A single empty corner tells little about the rest of the background. Inspect the area inside handles, between fins and around disconnected shapes.

The optional checker needs Python 3.9+ and Pillow. If desired install Pillow in a chosen Python environment with `python -m pip install Pillow`. From the folder containing SKILL.md run

```sh
python scripts/check_png.py assets/headtap.png --transparent
python scripts/check_png.py assets/meteor.png --transparent --square
python scripts/check_png.py "my logo.png" --square --size 1024x1024
```

Use the last size only when that is your actual target. Exit 0 means requested mechanical checks passed. Exit 1 means a file or requested check failed. Exit 2 means invalid command arguments. Warnings flag inspection points. Alpha below 128 is ignored when measuring the solid bounding box. Transparency is checked by default. The checker requires visible content and fully clear pixels. A hole in an otherwise opaque background can pass, so inspect visually too.

## Troubleshooting

| Symptom | First repair | Recheck |
| --- | --- | --- |
| Pale dust at edges | Ask for a clean cut to the outside of the white contour, with clear alpha beyond it | Test over black and saturated color |
| White letters vanish during background removal | Recover from source and isolate only the exterior connected background | Highlights, enclosed spaces and rim |
| Baseline looks muddy | Reduce depth and separate sidewall value from black outline | Read the bottom row at small size |
| Generic pile of objects | Retain the object most directly named in the brief | Title remains the first read |
| Name changes on every edit | Return to the last correct version and edit outside the glyphs | Compare character by character |
| Square export looks tall and narrow | Fit proportionally, then pad the canvas | Round objects remain round |
| Backdrop appears | Restore true alpha outside the silhouette and inside intended gaps | Inspect the entire perimeter |

## Delivery choices

Prefer PNG with alpha for reusable marks. Retain the highest useful resolution. Export a second size only when needed. For exact dimensions use proportional fitting with padding and verify the saved file. When a platform has explicit current requirements, check the destination's own documentation before claiming compliance. Name files for the game and variant, such as `frost-rush-wide-clear-v2.png`. State what changed and mention unresolved issues plainly.
