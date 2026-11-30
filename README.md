# GaAs dicing and startup chipping

Backside chipping with a conventional electroformed blade averaged **13.0 µm over the first six plotted positions** and **8.8 µm over the last six**. The corresponding averages with a surface-treated blade were **6.5 and 6.8 µm**. The treated blade's advantage was therefore largest at startup. The dataset describes one published sequence per blade. The number of independent blades, wafers and dies underlying each marker is unknown.

![Mean backside chipping across the first and last six plotted positions for each blade](results/startup-comparison.svg)

## Experimental design

DISCO compared a conventional electroformed blade with a specially treated blade on 150 mm GaAs, 100 µm thick. Both figures specify a 0.3 × 0.3 mm cut size and 10 mm/s feed. Figure 1 compares surface chipping between blade types. Figure 2 records backside chipping along the cutting sequence. The publication gives neither elapsed time nor cutting distance for individual observations. This project indexes the 30 plotted positions in order. [Original report, page 2](https://www.disco.co.jp/eg/solution/technical_review/doc/TR25-02_GaAs%20Wafer%20Dicing%20Technologies_20260123.pdf#page=2)

## First analysis

| Backside chipping | Conventional blade | Surface-treated blade |
|---|---:|---:|
| First marker | 19 µm | 8 µm |
| First six positions, mean | 13.0 µm | 6.5 µm |
| Last six positions, mean | 8.8 µm | 6.8 µm |
| First mean minus last mean | +4.2 µm | −0.3 µm |

Over the first six positions, the treated blade reduced the mean by 50% relative to the conventional blade. Over the last six, the difference was about 23%. Shortening the window to three positions or lengthening it to nine preserved the conventional blade's early excess (+7.3 and +2.8 µm). The corresponding differences for the treated blade were +0.7 and 0.0 µm. These are descriptive comparisons within the published sequences.

**Surface result.** The Figure 1 red summary markers read approximately 12.3 and 8.4 µm. Their difference is about 32%, consistent with the authors’ reported average reduction. Overlapping blue points prevent reconstruction of the sample count and full surface distribution.

**Stabilization.** The conventional trace falls quickly, then reaches 12 µm again at position 26. With a band of ±2 µm around its late median of 8.5 µm, all subsequent markers stay inside only from position 27. Widening the band to ±4 µm moves this to position 4. This criterion describes how the plotted series ends. It cannot establish a pre-cut time, production acceptance limit or defect rate.

## Project workflow

1. **Verify the source and define the comparison.** Completed. Both figures, their axes, process conditions, and the distinction between surface and backside measurements were checked against the publisher’s PDF.
2. **Extract and audit the measurements.** Completed. The two surface summary markers and 30 backside positions per blade are available as CSVs with pixel coordinates. One overlapping marker is flagged. [Extraction record and data dictionary](data/README.md)
3. **Evaluate startup and sensitivity.** Completed. [Window comparisons](results/window-comparison.csv) and [late-band sensitivity](results/late-band-sensitivity.csv) report how the conclusion changes with the analysis definition.
4. **Prepare the formal paper and executed notebook.** Next milestone. Document the initial advantage, late excursion and sensitivity to the stabilization rule. State what additional measurements would be needed to translate cutting progress into a production pre-cut recipe.

## Reproduce

Run `python analyze.py` and `python plot_windows.py` from this directory with Python 3. The scripts rebuild the results from the included CSVs using the standard library. To repeat the digitization, download the linked PDF, install the optional packages in `requirements-digitization.txt`, then run `python digitize.py path/to/report.pdf`. The script verifies the source checksum before reading the chart.

## License

Original project software and documentation are available under the [MIT License](LICENSE). The source report and its figures belong to DISCO. The repository links to the report and supplies numerical readings with attribution.
