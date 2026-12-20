# Step 87 geometry analysis, iteration 1

Planning only. I read brief.md lines 1–29, alliance-input/spec.json lines 1–821 and feedback_full_file_read_required.md lines 1–57 with Get-Content. I inspected all six whole and frame images with view_image. Read-only python -B probes with Pillow and NumPy measured visible bounds, alpha counts, intersections and rail colors in the three whole images. No image was written or tested as a candidate.

All rectangles are half-open canvas pixels. Subtract the listed screen offset from y.

|Preset|Canvas and y offset|Outer ring|Inner ring|Shoulder span per end, including join|Bottom rail y, panel split, first pane y|Original opaque ring pixels|Defective collar pixels|
|---|---|---|---|---|---|---:|---:|
|uhd|3840×536, 1616|417,80–3423,216|445,108–3395,188|417 = 320 + 97|188–216, 204, 216|160402|12136|
|qhd|2560×392, 1042|218,57–2342,151|237,76–2323,132|218 = 214 + 4|132–151, 144, 152|78408|4288|
|fhd|1920×338, 736|47,52–1873,128|61,66–1859,114|47 = 47 + 0|114–128, 124, 130|48692|3696|

The ring band intersects zero protected pixels. Expand the inner rectangle by 2, 1, 1 pixels respectively and subtract the inner rectangle, including all four exterior corners in the repair. Top and side alpha is zero and bottom alpha is 88 including bottom corners. Continue the adjacent dark bevel at alpha 255 across this entire collar, keeping the original gold trim coherent. Retain every prior opaque ring pixel at 255 and keep outer corner antialiasing. Uniform opacity across the canvas conflicts with protected areas. The entire inner rectangle has zero alpha including both 2-pixel separators. Preserve it and all seven native opening rectangles byte for byte, including the crest in chat3.

Left art ends at x = 380, 199, 47, leaving 37, 19, 0 pixels before the ring. The fhd left fragment occupies only x 34–47, y 106–114. Use the intact uhd right shoulder as a contour and bevel reference for connecting the left, preserving the original side-specific blade details and light direction. Seat both feet at the rail top and flow their ridges into the upright with a fillet. For qhd fit the repaired 417-wide silhouette uniformly to 218 pixels, anchored at y 132. For fhd crop a short recognizable root and blade segment at roughly half scale (94 source pixels for 47 target pixels), retaper the outer tip and preserve a readable bevel. Shrinking the full motif would leave only about 11 pixels of height. Use the native footage beneath the repaired regions.

Scale uhd ring corner profiles uniformly by 19/28 and 14/28. Extend straight runs separately to native inner endpoints. Carry one rail profile across the width with a common highlight and shadow row, keeping the gold inner return distinct. Blend into existing divider heads and preserve the 1 and 2 rows below the qhd and fhd ring before panes. Inspect at native size and enlarged on light and dark backgrounds. Trace silhouette, highlight and shadow across each shoulder, join, upright, rail and divider junction. Verify reopened dimensions, all protected channels, opaque counts by original pixel mask and complete collar opacity.