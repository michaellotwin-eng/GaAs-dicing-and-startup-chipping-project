"""Read DISCO TR25-02 p. 2 embedded chart images from a local source PDF."""
import argparse
import csv
import hashlib
from pathlib import Path
from statistics import median

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
DIGEST = "38c8d1b814ece2df267e0821a14046d7e4aab45ddc7aa6f1d4654107ca02e2b5"


def write_csv(name, rows):
    with (ROOT / "data" / name).open("w", newline="", encoding="utf-8") as stream:
        out = csv.DictWriter(stream, fieldnames=rows[0].keys())
        out.writeheader()
        out.writerows(rows)


def color_rows(image, x, color, top, bottom):
    candidates = []
    for y in range(top, bottom):
        for xx in range(x-1, x+2):
            r, g, b = image.getpixel((xx, y))
            if color == "blue":
                match = b > r+47 and g > r+25 and b > g+10
            elif color == "orange":
                match = r > g+50 and g > b+30
            else:
                match = r > g+100 and r > b+80
            if match:
                candidates.append(y)
    return candidates


def digitize(source):
    if hashlib.sha256(source.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("PDF differs from the audited edition. Verify image coordinates first.")
    images = {im.name: im for im in PdfReader(source).pages[1].images}
    surface = images["R25.jpg"].image.convert("RGB")
    backside = images["R26.jpg"].image.convert("RGB")
    surface_rows = []
    for name, x in [("conventional",255), ("treated",555)]:
        y = median(color_rows(surface, x, "red", 50, 332))
        value = (332.5-y)*30/(332.5-49)
        surface_rows.append(dict(blade=name,x_px=x,y_px=y,marker_chipping_um=round(value,1)))
    trend = []
    for i in range(30):
        x = round(74.5+i*(921-74.5)/29)
        for name, color in [("conventional","blue"),("treated","orange")]:
            yy = color_rows(backside,x,color,43,417)
            coincident = name == "conventional" and i == 20
            if coincident:
                # The blue segments meet behind the orange marker at position 21.
                yy = color_rows(backside,x,"orange",43,417)
            if not yy:
                raise ValueError(f"No readable marker at position {i+1}, {name}")
            y = median(yy)
            height = (480.5-y)*20/(480.5-37.5)
            trend.append(dict(position=i+1,progress_fraction=round(i/29,5),blade=name,
                              x_px=x,y_px=y,chipping_um=round(height),
                              reading="coincident_inferred" if coincident else "visible"))
    write_csv("surface-markers.csv", surface_rows)
    write_csv("backside-trend.csv", trend)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf",type=Path)
    digitize(parser.parse_args().pdf)


