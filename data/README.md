# Extraction record

Source: DISCO Corporation, Engineering R&D Division, T-Pro, *GaAs Wafer Dicing Technologies*, DISCO Technical Review TR25-02, January 2026, page 2, Figures 1–2. [Publisher PDF](https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf#page=2). SHA-256: `38c8d1b814ece2df267e0821a14046d7e4aab45ddc7aa6f1d4654107ca02e2b5`.

| File or field | Meaning |
|---|---|
| surface-markers.csv | A row for each red summary symbol in Figure 1. The source text identifies the average reduction. Individual blue points overlap. |
| backside-trend.csv | One row per blade per ordered chart marker in Figure 2. Data are secondary readings of a connected-marker chart. |
| position | One-based marker index from 1 to 30 for each blade. The source gives start and end labels without physical coordinates. |
| progress_fraction | (position − 1)/29. A normalized graphic coordinate. |
| x_px, y_px | Coordinates in the original embedded chart raster, origin at its top left. |
| marker_chipping_um, chipping_um | Figure 1 summary reading to 0.1 µm, or Figure 2 reading rounded to the nearest whole µm. |
| reading | visible or coincident_inferred. At position 21 the conventional series passes behind the orange marker near 7 µm. This position lies outside all early and late comparison windows. Its value is inside the conventional late-median bands of ±2, ±3 and ±4 µm. |

Figure 1 is embedded as R25.jpg (739 × 386). The 0 and 30 µm ticks lie near y = 332.5 and 49. Figure 2 is R26.jpg (952 × 600). The 0 and 20 µm ticks lie near y = 480.5 and 37.5, with marker centers from x = 74.5 to 921. Color thresholding identifies marker pixels in a three-column strip at each sampled x. The median pixel row locates its vertical center. Figure 2 markers visually fall on whole-µm levels. A two-pixel shift gives approximately 0.21 µm on Figure 1 and 0.09 µm on Figure 2. These are reading sensitivities. Instrument accuracy, variation among wafers and replicate counts are unreported.

The primary window comprises the first six and last six markers (20% of the record at each end). Alternative windows use three and nine markers. The late-band calculation uses the median of the last six markers from the same blade and reports the first index after the last band violation. All bands are analyst-defined and inclusive. Short remaining runs can satisfy the rule, so the result table reports their length.

The [threshold screen](../results/threshold-screen.csv) records the end of the first three-position streak at or below each hypothetical limit. Follow-up begins at the next position. A blank trigger means no qualifying streak, and a blank first later exceedance means none was seen or the rule never triggered. The final run length counts all consecutive in-limit positions ending at position 30. The pass and fail scenarios bracket the unknown marker at position 21 without assigning a second chip-size reading.
