"""Draw backside chipping by position using the published chart readings."""
import csv
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 650, 260
LEFT, RIGHT, TOP, BOTTOM = 52, 625, 52, 214


def main():
    with (ROOT / "data/backside-trend.csv").open(encoding="utf-8-sig", newline="") as source:
        readings = list(csv.DictReader(source))
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox=f"0 0 {WIDTH} {HEIGHT}", role="img")
    ET.SubElement(svg, "title").text = "Backside chipping by cutting-sequence position"
    def element(tag, **attributes):
        return ET.SubElement(svg, tag, {key.replace("_", "-"): str(value) for key, value in attributes.items()})
    def label(x, y, text, anchor="start", size=12):
        element("text", x=x, y=y, text_anchor=anchor, font_family="sans-serif", font_size=size, fill="#24333c").text = text
    def x_pos(index):
        return LEFT + (index - 1) * (RIGHT - LEFT) / 29
    def y_pos(value):
        return BOTTOM - value * (BOTTOM - TOP) / 20

    element("rect", x=0,y=0,width=WIDTH,height=HEIGHT,fill="white")
    label(LEFT,20,"Backside chipping (µm)",size=14)
    for start,end in [(1,6),(25,30)]:
        element("rect",x=x_pos(start)-3,y=TOP,width=x_pos(end)-x_pos(start)+6,height=BOTTOM-TOP,fill="#edf1f2")
    for tick in (0,5,10,15,20):
        element("line",x1=LEFT,x2=RIGHT,y1=y_pos(tick),y2=y_pos(tick),stroke="#ced7db")
        label(LEFT-9,y_pos(tick)+4,str(tick),"end")
    for index in (1,5,10,15,20,25,30):
        label(x_pos(index),BOTTOM+17,str(index),"middle")
    label((LEFT+RIGHT)/2,253,"Position in plotted cutting sequence","middle")
    for blade,color,legend_x,legend in [("conventional","#185785",287,"Conventional"),("treated","#a55029",455,"Surface-treated")]:
        element("line",x1=legend_x,x2=legend_x+24,y1=16,y2=16,stroke=color,stroke_width=2)
        label(legend_x+31,20,legend)
        series=sorted((r for r in readings if r["blade"] == blade),key=lambda r:int(r["position"]))
        coords=[(x_pos(int(r["position"])),y_pos(float(r["chipping_um"]))) for r in series]
        element("polyline",points=" ".join(f"{x:.2f},{y:.2f}" for x,y in coords),fill="none",stroke=color,stroke_width=1.9)
        for (x,y),r in zip(coords,series):
            if r["reading"]=="visible":
                element("circle",cx=x,cy=y,r=2.9,fill=color)
    ET.ElementTree(svg).write(ROOT / "results/backside-sequence.svg",encoding="utf-8",xml_declaration=True)


if __name__=="__main__":
    main()

