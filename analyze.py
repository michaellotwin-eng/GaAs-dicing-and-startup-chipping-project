"""Compare blade chipping in early and late windows of the published sequence."""
import csv
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def save(name, rows):
    target = ROOT / "results" / name
    target.parent.mkdir(exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summarize():
    source = read("backside-trend.csv")
    windows, persistence = [], []
    for name in ("conventional", "treated"):
        group = sorted((r for r in source if r["blade"] == name), key=lambda r: int(r["position"]))
        if [int(r["position"]) for r in group] != list(range(1,31)):
            raise ValueError("Expected one reading per blade at each of 30 plotted positions")
        series = [float(r["chipping_um"]) for r in group]
        for n in (3, 6, 9):
            early, late = series[:n], series[-n:]
            windows.append(dict(blade=name,positions_per_window=n,
                                early_mean_um=round(mean(early),2),late_mean_um=round(mean(late),2),
                                early_minus_late_um=round(mean(early)-mean(late),2),
                                early_max_um=max(early),late_max_um=max(late)))
        target = median(series[-6:])
        for allowance in (1, 2, 3, 4):
            outside = [i for i,v in enumerate(series,1) if abs(v-target)>allowance]
            first = max(outside,default=0)+1
            persistence.append(dict(blade=name,late_median_um=target,tolerance_um=allowance,
                                    first_position_staying_inside=first if first<=30 else "",
                                    positions_remaining=31-first))
    save("window-comparison.csv",windows)
    save("late-band-sensitivity.csv",persistence)
    surface = {r["blade"]:float(r["marker_chipping_um"]) for r in read("surface-markers.csv")}
    reduction = 100*(1-surface["treated"]/surface["conventional"])
    print(f"Surface summary-marker reduction: {reduction:.1f}%")
    for r in windows:
        if r["positions_per_window"] == 6:
            print(r["blade"],r["early_mean_um"],r["late_mean_um"],r["early_minus_late_um"])


if __name__ == "__main__":
    summarize()
