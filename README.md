# Backside chipping during gallium arsenide wafer dicing

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

Dicing separates individual devices from a wafer. In brittle gallium arsenide (GaAs), fragments can break away where the blade exits the wafer. A blade comparison averaged over the entire sequence can obscure damage concentrated in the first few cuts. The timing of that damage matters when the objective is to decide when to start processing valuable material.

## Methodology

DISCO [1] compared a conventional electroformed blade with a surface-treated blade on 150 mm diameter, 100 µm thick GaAs at 10 mm/s and a nominal cut size of 0.3 × 0.3 mm. Thirty backside readings per blade were digitized from Fig. 2. Position records order only. The surface measurements in Fig. 1 were excluded from the backside analysis.

The first and last six positions defined equal comparison windows. The treatment contrast is conventional minus treated mean chip size. Windows of three and nine positions tested dependence on the cutoff. A separate sequential rule triggered at the third consecutive reading at or below 10 µm, then counted subsequent excursions. The overlapping conventional marker at position 21 lies outside all six windows.

## Results

The conventional trace fell by about 4.2 µm between the six-position windows. The treated trace changed by only 0.3 µm. The initial contrast was largest for the shortest window. Extending the early window to nine positions reduced it to 4.44 µm, still above the corresponding late difference of 1.67 µm.

*Backside chipping averaged over matched six-position windows*

| Positions | Conventional | Treated | Reduction |
|---|---|---|---|
| 1–6 | 13.0 µm | 6.5 µm | 50% |
| 25–30 | 8.8 µm | 6.8 µm | 23% |

## Discussion

The conventional blade met the sequential rule at position 9 but reached 12 µm at position 26. The treated blade met it at position 3 and stayed within the limit for all 27 later readings. The result survives either classification of the hidden marker at 21. The observations belong to ordered traces. Unknown blade and wafer replication prevents a population estimate of excursion risk or a conversion to a fixed conditioning length.

## Conclusion

The largest observed benefit of the treated blade occurred near startup. Three acceptable readings did not guarantee stable conventional cutting. A replicated trial should record cumulative cut length and later excursions for each blade, with separate criteria for startup and sustained performance.

## References

1. DISCO Corporation. GaAs Wafer Dicing Technologies. Technical Review 25, p. 2, Figs. 1–2. Source coordinates and the extraction procedure are recorded in the repository data directory.

## Supporting analysis

[Companion report (PDF)](GaAs-Dicing-White-Paper.pdf) · [Editable companion report (Word)](GaAs-Dicing-White-Paper.docx) · [Executed analysis notebook](reproduce.ipynb)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

### Backside chipping during the cutting sequence

![Backside chipping at 30 positions for each blade](results/backside-sequence.svg)

Shading indicates the first and last six positions. At position 21 the conventional reading is inferred where the traces coincide. It falls outside both comparison windows.

| Mean backside chipping | Conventional blade | Surface-treated blade | Reduction with treatment |
|---|---:|---:|---:|
| Positions 1–6 | 13.0 µm | 6.5 µm | 50% |
| Positions 25–30 | 8.8 µm | 6.8 µm | 23% |

The conventional trace returned to 12 µm at position 26. All subsequent points stayed within ±2 µm of its late median only from position 27. A ±4 µm band moved that point to position 4. The source gives an ordered sequence without elapsed time or cumulative cut length. The data support a comparison of the blades during startup. Setting a production pre-cut duration would require physical coordinates and independent runs. [Window comparisons](results/window-comparison.csv) · [Band sensitivity](results/late-band-sensitivity.csv) · [Mean chipping by window](results/startup-comparison.svg)

### Chipping excursions after three consecutive readings within limits

An illustrative screen triggers after three consecutive plotted positions at or below a chosen chip size. At **10 µm**, the conventional blade first triggered at position 9. The 12 µm chip at position 26 still exceeded the limit. The treated blade triggered at position 3 and stayed within the limit at all 27 later positions. This rule uses only readings available at the trigger, while the late-median calculation above uses future readings.

The [threshold screen](results/threshold-screen.csv) repeats the calculation at 8, 10 and 12 µm. Counting the obscured conventional marker at position 21 as either in or out of bounds leaves the observed excursion at position 26 intact. The limits and streak length are study scenarios. A blade qualification would need a product-specific chip allowance and repeated starts indexed by cut length.

### Source and measurements

DISCO compared both blades on 150 mm diameter, 100 µm thick GaAs with a 0.3 × 0.3 mm nominal cut size at 10 mm/s. Figure 1 gives surface chipping. Its red markers read approximately 12.3 and 8.4 µm, consistent with the published average reduction of about 32%. Figure 2 gives backside chipping at 30 plotted positions per blade. The number of independent blades, wafers and dies represented by those markers is unknown. [Source PDF, page 2](https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf#page=2) · [Data dictionary and calibration](data/README.md) · [Surface readings](data/surface-markers.csv) · [Backside readings](data/backside-trend.csv)

</details>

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
