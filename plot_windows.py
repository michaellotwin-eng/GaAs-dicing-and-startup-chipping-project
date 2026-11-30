"""Plot the six-position early and late means on a common axis."""
import csv
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent

def main():
    with (ROOT / "results/window-comparison.csv").open() as stream:
        rows = {r["blade"]: r for r in csv.DictReader(stream) if r["positions_per_window"] == "6"}
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox="0 0 640 245",role="img")
    ET.SubElement(svg,"title").text = "Mean backside chipping across the first and last six plotted positions"
    def label(x,y,text,size=15):
        ET.SubElement(svg,"text",x=str(x),y=str(y),fill="#202932",style=f"font: {size}px sans-serif").text = text
    ET.SubElement(svg,"rect",width="640",height="245",fill="white")
    label(20,28,"Mean backside chipping (µm)",19)
    for tick in range(0,16,3):
        x = 184 + tick*26
        ET.SubElement(svg,"line",x1=str(x),x2=str(x),y1="58",y2="203",stroke="#dce1e5")
        label(x-4,226,str(tick),13)
    for name,y,title in [("conventional",88,"Conventional blade"),("treated",166,"Treated blade")]:
        label(18,y+8,title)
        for key,shift,color in [("early_mean_um",-20,"#215c85"),("late_mean_um",6,"#9f542b")]:
            value = float(rows[name][key])
            ET.SubElement(svg,"rect",x="184",y=str(y+shift),width=str(value*26),height="18",fill=color)
            label(191+value*26,y+shift+14,f"{value:.1f}",14)
    label(184,50,"First six positions",13)
    label(395,50,"Last six positions",13)
    for x,color in [(168,"#215c85"),(379,"#9f542b")]:
        ET.SubElement(svg,"rect",x=str(x),y="40",width="11",height="11",fill=color)
    ET.ElementTree(svg).write(ROOT/"results/startup-comparison.svg",encoding="utf-8",xml_declaration=True)

if __name__ == "__main__":
    main()
