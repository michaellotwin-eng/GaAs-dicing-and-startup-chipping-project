# Backside Chipping in GaAs Dicing

A surface-treated blade produced smaller backside chips than a conventional electroformed blade during dicing of a 100 µm GaAs wafer. The difference was largest at startup. Over the first six plotted positions, mean chipping was 13.0 µm for the conventional blade and 6.5 µm for the treated blade. Over the final six, the gap narrowed to 2.0 µm.

[White paper (PDF)](GaAs-Dicing-White-Paper.pdf) · [Editable manuscript (Word)](GaAs-Dicing-White-Paper.docx) · [Executed analysis notebook](reproduce.ipynb)

## Backside chipping during the cutting sequence

![Backside chipping at 30 positions for each blade](results/backside-sequence.svg)

Shading indicates the first and last six positions. At position 21 the conventional reading is inferred where the traces coincide. It falls outside both comparison windows.

| Mean backside chipping | Conventional blade | Surface-treated blade | Reduction with treatment |
|---|---:|---:|---:|
| Positions 1–6 | 13.0 µm | 6.5 µm | 50% |
| Positions 25–30 | 8.8 µm | 6.8 µm | 23% |

The conventional trace returned to 12 µm at position 26. All subsequent points stayed within ±2 µm of its late median only from position 27. A ±4 µm band moved that point to position 4. The source gives an ordered sequence without elapsed time or cumulative cut length. The data support a comparison of the blades during startup. Setting a production pre-cut duration would require physical coordinates and independent runs. [Window comparisons](results/window-comparison.csv) · [Band sensitivity](results/late-band-sensitivity.csv) · [Mean chipping by window](results/startup-comparison.svg)

## Chipping excursions after three consecutive readings within limits

An illustrative screen triggers after three consecutive plotted positions at or below a chosen chip size. At **10 µm**, the conventional blade first triggered at position 9. The 12 µm chip at position 26 still exceeded the limit. The treated blade triggered at position 3 and stayed within the limit at all 27 later positions. This rule uses only readings available at the trigger, while the late-median calculation above uses future readings.

The [threshold screen](results/threshold-screen.csv) repeats the calculation at 8, 10 and 12 µm. Counting the obscured conventional marker at position 21 as either in or out of bounds leaves the observed excursion at position 26 intact. The limits and streak length are study scenarios. A blade qualification would need a product-specific chip allowance and repeated starts indexed by cut length.

## Source and measurements

DISCO compared both blades on 150 mm diameter, 100 µm thick GaAs with a 0.3 × 0.3 mm nominal cut size at 10 mm/s. Figure 1 gives surface chipping. Its red markers read approximately 12.3 and 8.4 µm, consistent with the published average reduction of about 32%. Figure 2 gives backside chipping at 30 plotted positions per blade. The number of independent blades, wafers and dies represented by those markers is unknown. [Source PDF, page 2](https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf#page=2) · [Data dictionary and calibration](data/README.md) · [Surface readings](data/surface-markers.csv) · [Backside readings](data/backside-trend.csv)

## Reproduction

From the repository root, run the notebook in a Python 3 Jupyter kernel or rebuild the tables and figures with the Python standard library.

```shell
python analyze.py
python plot_windows.py
python plot_sequence.py
```

To repeat the digitization from the publisher's PDF, install the dependencies from `requirements-digitization.txt` and run `python digitize.py path/to/report.pdf`. The extraction script checks the PDF checksum before reading the embedded charts.

## License

The [MIT License](LICENSE) covers the original software and documentation. DISCO retains the rights to its report and figures.

<!-- Summary of blade treatments and GaAs startup chipping. -->
