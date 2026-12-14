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


def threshold_screen(blade, group, limit, inferred_pass=None):
    """Compare a three-point signal with every observation that follows it."""
    passes = [float(r["chipping_um"]) <= limit if r["reading"] == "visible"
              else inferred_pass for r in group]
    signal = next((i for i in range(3, len(passes) + 1) if all(passes[i-3:i])), None)
    violations = [i for i, passed in enumerate(passes, 1) if not passed]
    last = max(violations, default=0)
    later = [i for i in violations if signal is not None and i > signal]
    assumption = {True: "pass", False: "fail", None: "none"}[inferred_pass]
    return dict(blade=blade, limit_um=limit, inferred_position=assumption,
                first_three_point_signal=signal or "",
                followup_positions=len(passes)-signal if signal else "",
                later_exceedances=len(later) if signal else "",
                first_later_exceedance=later[0] if later else "",
                final_in_limit_run_length=len(passes)-last)


def summarize():
    source = read("backside-trend.csv")
    windows, persistence, screens = [], [], []
    for name in ("conventional", "treated"):
        group = sorted((r for r in source if r["blade"] == name), key=lambda r: int(r["position"]))
        if [int(r["position"]) for r in group] != list(range(1,31)):
            raise ValueError("Expected one reading per blade at each of 30 plotted positions")
        series = [float(r["chipping_um"]) for r in group]
        if any(r["reading"] not in ("visible", "coincident_inferred") for r in group):
            raise ValueError("Unknown reading quality")
        uncertain = any(r["reading"] == "coincident_inferred" for r in group)
        for limit in (8, 10, 12):
            for inferred_pass in ([True, False] if uncertain else [None]):
                screens.append(threshold_screen(name, group, limit, inferred_pass))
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
    save("threshold-screen.csv",screens)
    surface = {r["blade"]:float(r["marker_chipping_um"]) for r in read("surface-markers.csv")}
    reduction = 100*(1-surface["treated"]/surface["conventional"])
    print(f"Surface summary-marker reduction: {reduction:.1f}%")
    for r in windows:
        if r["positions_per_window"] == 6:
            print(r["blade"],r["early_mean_um"],r["late_mean_um"],r["early_minus_late_um"])


if __name__ == "__main__":
    summarize()
