# How to Turn a 2D Image into a Laser-Engraving SVG for a 3.5-inch Coaster v1

Dec 18, 2026 · CLC-3711 "Kernel"

This guide turns any logo or picture into a one-colour SVG, sized to a 3.5 in (88.9 mm) round coaster, that LightBurn, Glowforge and xTool will import as engrave fills. It takes about 15 minutes in Inkscape, a free program.

## What you need

- **Inkscape 1.x** (free, Windows/Mac/Linux, from inkscape.org). LightBurn has a similar “Trace Image” tool if you already own it; the same settings apply.
- **A source image** as large and sharp as you can get: 1000 px wide or more is ideal. A small or blurry image traces into soft, blobby shapes.
- **High contrast in the source.** Laser engraving is one colour: every spot is either burned or left bare. Images that are already two-tone (dark design on a light background, or the reverse) trace cleanest. Photos and gradients need a different process (grayscale/dithered engraving) and are not covered here.

## Steps in Inkscape

1. **Set the page to the coaster size.** File > Document Properties: set units to mm and the page to **88.9 × 88.9 mm**.
2. **Import the image.** File > Import, pick your image, choose “Embed”. Select it on the page.
3. **Trace it.** Path > Trace Bitmap (Shift+Alt+B), then:
   - Mode: **Single scan**, detection **Brightness cutoff**. Raise or lower the threshold until the preview shows the design solid and the background clear.
   - For a coloured design on a dark background (like a green emblem on black), try detection **Color quantization** with 2 colours, or **Autotrace**, and use whichever preview looks cleanest.
   - Options: tick **Suppress speckles** (size 2 to 10), **Smooth corners** and **Optimize**.
   - Click **Apply**.
4. **Delete the original picture.** The trace lands exactly on top of it: drag the trace aside, delete the bitmap, then put the trace back.
5. **Make it one solid colour.** Select the trace, set Fill to **pure black (#000000)** and Stroke to **none** (Object > Fill and Stroke, Ctrl+Shift+F). Then Path > Union (Ctrl++) to merge the pieces.
6. **Size it.** In the toolbar, click the lock icon to keep proportions, then set the width (or height, whichever is larger) to **about 80 mm**. That leaves roughly 4.5 mm clear at the edge, so a slightly off-centre coaster doesn’t clip the design.
7. **Centre it.** Object > Align and Distribute, relative to **Page**, then centre horizontally and vertically.
8. **Clean up by hand (optional).** Use the Node tool (N) to delete stray dots or smooth rough edges. Zoom to the finest details: anything thinner than about 0.2 mm may blur or burn away.
9. **Add a cut line (only if cutting coasters from sheet).** Draw a circle with the Ellipse tool, then set W and H to **88.9 mm** and X and Y to **0**. Give it no fill and a **red (#FF0000) stroke 0.01 mm** thick; most laser software reads a red hairline as a cut. Skip this step for blank coasters you already own.
10. **Save.** File > Save As, type **Plain SVG**, and give the file a version number, for example `coaster_design_v1.svg`.

## Laser-ready checklist

- [ ] Page is 88.9 × 88.9 mm and the design is centred
- [ ] Design fits inside about 80 mm, leaving a margin at the edge
- [ ] Everything to engrave is a black fill with no stroke
- [ ] No leftover bitmap image in the file
- [ ] Cut circle (if used) is red, 0.01 mm, no fill
- [ ] Saved as Plain SVG with a version number in the name
- [ ] Test-engraved once on scrap before running the batch

## Common problems

| Problem | Fix |
| --- | --- |
| Design imports at the wrong size | Set the import DPI to 96 in your laser software, or check that the page is in mm in Document Properties |
| Engraves as an outline, not filled | Fill is missing or a stroke is set: set fill to black and stroke to none |
| Design and background are swapped | In Trace Bitmap, tick **Invert image** and trace again |
| Edges are rough or blobby | Use a larger source image, raise speckle suppression, or redraw the shape by hand with the Pen tool (B) |
| Fine lines vanish or blur on the coaster | Lower power or raise the line interval; or widen the bare lines by shrinking the black shape slightly with Path > Inset (Ctrl+() |
| Tiny dots everywhere | Raise **Suppress speckles**, or select and delete them with the Node tool |
