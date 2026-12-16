#!/usr/bin/env python3
"""Create light editorial variants of the chart SVGs (ai-2027-clone palette).

Reads assets/svg/<lang>/*.svg (dark gold theme) and writes recoloured copies to
assets/svg_light/<lang>/*.svg using the paper/teal palette from the reference.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "svg"
DST = ROOT / "assets" / "svg_light"
DST_DARK = ROOT / "assets" / "svg_dark"
LANGS = ["ko", "en", "zh", "ja"]

MAP = {
    "#0a090d": "#f7faf8",
    "#1a1410": "#eef3f1",
    "#0e0c12": "#f1f6f4",
    "#f4efe4": "#13212a",
    "#9a9384": "#4a5a61",
    "#e8b25c": "#0c746f",
    "#f7d89b": "#4fa8a1",
    "#2a251b": "#c5d2d0",
    "#c98a35": "#0c746f",
    "#93631f": "#075e59",
    "#8a7a5c": "#7a9994",
    "#453a28": "#c5d2d0",
    "#1a1712": "#eef3f1",
    "#0e0d0b": "#f7faf8",
    "#7fe3d6": "#0c746f",
    "#3f8f8a": "#5fa9a2",
    "#1f3f47": "#cfe1de",
    "#9c8fe8": "#8b2045",
    "#4b437e": "#b0637e",
    "#221f3c": "#eadbe1",
    "#d9b46a": "#b37636",
    "#8b6426": "#b98a55",
    "#3a2a10": "#ecdfcd",
    "#17130d": "#ffffff",
    "#121116": "#eff5f3",
    "#4b3a1d": "#7fa6a0",
    "#26243a": "#c5d2d0",
    "#7d7a86": "#5f767c",
    "#26221a": "#dbe5e2",
    "#6e6a78": "#9bb1ad",
    "#15130f": "#e6efec",
    "#4a4658": "#a9bdb9",
    "#d7a95a": "#6bb3ac",
    "#f5c66b": "#2fa39b",
    "#2fd3a8": "#1b8a72",
    "#93a0b1": "#5a727a",
    "#eef2f7": "#13212a",
    "#161e29": "#e8f0ee",
    "#243040": "#d7e5e2",
    "#0b0f15": "#f7faf8",
    "#b9a6ff": "#8b2045",
    "#63b3ff": "#2f6f9a",
    "#9de6da": "#0c746f",
    "#0f1a1a": "#e3efed",
    "#000000": "#13212a",
    "#000": "#13212a",
}

DARK_MAP = {
    "#0a090d": "#111b22", "#1a1410": "#1b2931", "#0e0c12": "#16232a",
    "#f4efe4": "#e8eeea", "#9a9384": "#aabcbf", "#e8b25c": "#79d1c5",
    "#f7d89b": "#9fe0d6", "#2a251b": "#34464c", "#c98a35": "#79d1c5",
    "#93631f": "#3f8e86", "#8a7a5c": "#7b9698", "#453a28": "#34464c",
    "#1a1712": "#20313a", "#0e0d0b": "#111b22", "#7fe3d6": "#79d1c5",
    "#3f8f8a": "#4d9a92", "#1f3f47": "#2c4a52", "#9c8fe8": "#efa3be",
    "#4b437e": "#b0748e", "#221f3c": "#3a2a33", "#d9b46a": "#d4a5b8",
    "#8b6426": "#a17a8c", "#3a2a10": "#33262b", "#17130d": "#1b2931",
    "#121116": "#1a262e", "#4b3a1d": "#6f8a8c", "#26243a": "#34464c",
    "#7d7a86": "#93a8ab", "#26221a": "#2c3d44", "#6e6a78": "#7c9296",
    "#15130f": "#1a272f", "#4a4658": "#617a80", "#d7a95a": "#8fd0c6",
    "#f5c66b": "#a6e3da", "#2fd3a8": "#79d1c5", "#93a0b1": "#9fb6bb",
    "#eef2f7": "#eef4f2", "#161e29": "#1f3038", "#243040": "#34464c",
    "#0b0f15": "#111b22", "#b9a6ff": "#efa3be", "#63b3ff": "#8fc4e8",
    "#9de6da": "#79d1c5", "#0f1a1a": "#16272e", "#000": "#000000",
}

HEX_RE = re.compile(r"#[0-9a-fA-F]{6}\b|#000\b")


def recolor(svg: str, table=None) -> str:
    table = table or MAP

    def sub(m):
        c = m.group(0).lower()
        return table.get(c, m.group(0))
    svg = HEX_RE.sub(sub, svg)
    svg = svg.replace("'Inter','Helvetica Neue',Arial,sans-serif",
                      "Georgia,'Batang','Songti SC',serif")
    svg = svg.replace("'JetBrains Mono','SF Mono','Menlo',monospace",
                      "ui-monospace,'Cascadia Mono',Consolas,monospace")
    svg = svg.replace("'SF Mono','JetBrains Mono','Menlo',monospace",
                      "ui-monospace,'Cascadia Mono',Consolas,monospace")
    return svg


def main():
    n = 0
    for lang in LANGS:
        out = DST / lang
        out.mkdir(parents=True, exist_ok=True)
        od = DST_DARK / lang
        od.mkdir(parents=True, exist_ok=True)
        for f in sorted((SRC / lang).glob("*.svg")):
            src = f.read_text(encoding="utf-8")
            (out / f.name).write_text(recolor(src, MAP), encoding="utf-8")
            (od / f.name).write_text(recolor(src, DARK_MAP), encoding="utf-8")
            n += 1
    print("wrote", n, "light+dark svgs to", DST, "and", DST_DARK)


if __name__ == "__main__":
    main()
