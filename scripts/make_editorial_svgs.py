#!/usr/bin/env python3
"""Editorial high-quality SVG charts for gpu-rank-10-6-1215.

Generates the 6 figures x 4 languages x 2 themes (light/dark) directly in the
ai-2027-clone editorial design language: paper card, Georgia/Batang serif
headline, system sans labels, ui-monospace data, teal accent, hairline rules.
Outputs: assets/svg_light/<lang>/<id>.svg and assets/svg_dark/<lang>/<id>.svg
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import make_gpu_svgs as G  # noqa: E402  (data tables: RANKING, L, VENDOR, NOTE, fmt_bw)

LANGS = ("ko", "en", "zh", "ja")
SERIF = "Georgia,'Batang','Songti SC','SimSun',serif"
SANS = {
    "ko": "system-ui,'Malgun Gothic','Apple SD Gothic Neo',sans-serif",
    "en": "system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif",
    "zh": "system-ui,'PingFang SC','Microsoft YaHei',sans-serif",
    "ja": "system-ui,'Hiragino Sans','Yu Gothic',sans-serif",
}
MONO = "ui-monospace,'Cascadia Mono',Consolas,monospace"

LIGHT = {
    "bg": "#f7faf8", "ink": "#13212a", "muted": "#4a5a61", "rule": "#c5d2d0",
    "track": "#e3ebe8", "accent": "#0c746f", "accent2": "#4fa8a1",
    "head": "#8b2045", "bar_muted": "#9db4b0",
    "amber": "#a86a1f", "blue": "#2f6f9a", "violet": "#8b2045",
    "frame": "#c5d2d0",
}
DARK = {
    "bg": "#1b2931", "ink": "#e8eeea", "muted": "#aabcbf", "rule": "#34464c",
    "track": "#24363e", "accent": "#79d1c5", "accent2": "#9fe0d6",
    "head": "#efa3be", "bar_muted": "#5f7a80",
    "amber": "#e0b05a", "blue": "#8fc4e8", "violet": "#efa3be",
    "frame": "#34464c",
}


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("'", "&#39;"))


def svg_open(W, H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" role="img">')


def head(W, tag, title, sub, lang, P, h=900):
    """Card background + kicker + serif title + sub + rule."""
    body = [
        f'<rect width="{W}" height="{h}" rx="10" fill="{P["bg"]}"/>',
        f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="10" fill="none" stroke="{P["frame"]}"/>',
        f'<text x="72" y="64" font-family="{MONO}" font-size="17" letter-spacing="2.6" fill="{P["accent"]}">{esc(tag)}</text>',
        f'<text x="72" y="146" font-family="{SERIF}" font-size="52" font-weight="500" letter-spacing="-1.4" fill="{P["ink"]}">{esc(title)}</text>',
        f'<text x="72" y="190" font-family="{SANS[lang]}" font-size="21" fill="{P["muted"]}">{esc(sub)}</text>',
        f'<line x1="72" y1="214" x2="{W - 72}" y2="214" stroke="{P["rule"]}"/>',
    ]
    return "\n".join(body)


def foot(W, H, text, lang, P):
    return "\n".join([
        f'<line x1="72" y1="{H - 92}" x2="{W - 72}" y2="{H - 92}" stroke="{P["rule"]}"/>',
        f'<text x="72" y="{H - 50}" font-family="{SANS[lang]}" font-size="17" fill="{P["muted"]}">{esc(text)}</text>',
    ])


# ------------------------------------------------------------------ ranking
def ranking_svg(lang, P):
    d = G.L[lang]
    W, H = 1600, 1240
    f = SANS[lang]
    p = [svg_open(W, H), head(W, d["tag"], d["rank_title"], d["rank_sub"], lang, P, H)]
    y0, step = 250, 82
    p.append(f'<text x="72" y="{y0 - 22}" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{P["accent"]}">{esc(d["top5"])}</text>')
    y = y0
    for i, (rk, name, vendor, vram, bw, key) in enumerate(G.RANKING):
        if rk == 6:
            y += 30
            p.append(f'<text x="72" y="{y - 4}" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{P["muted"]}">{esc(d["bot5"])}</text>')
            y += 22
        top = rk <= 5
        accent = P["accent"] if top else P["muted"]
        p.append(f'<line x1="72" y1="{y + step - 8}" x2="{W - 72}" y2="{y + step - 8}" stroke="{P["rule"]}" opacity=".7"/>')
        p.append(f'<text x="72" y="{y + 42}" font-family="{SERIF}" font-size="40" font-weight="500" fill="{accent}">{rk}</text>')
        p.append(f'<text x="140" y="{y + 34}" font-family="{f}" font-size="27" font-weight="600" fill="{P["ink"]}">{esc(name)}</text>')
        p.append(f'<text x="140" y="{y + 62}" font-family="{f}" font-size="18" fill="{P["muted"]}">{esc(G.VENDOR[lang][vendor])} · {esc(G.NOTE[lang][key])}</text>')
        # VRAM
        vx = 960
        p.append(f'<text x="{vx}" y="{y + 26}" font-family="{MONO}" font-size="12" letter-spacing="1.4" fill="{P["muted"]}">{esc(d["vram"])}</text>')
        vram_s = f"{vram} GB" if vram else d["none"]
        p.append(f'<text x="{vx}" y="{y + 56}" font-family="{MONO}" font-size="23" fill="{P["ink"] if vram else P["muted"]}">{esc(vram_s)}</text>')
        # bandwidth value + thin bar
        bx = 1170
        p.append(f'<text x="{bx}" y="{y + 26}" font-family="{MONO}" font-size="12" letter-spacing="1.4" fill="{P["muted"]}">{esc(d["bw"])}</text>')
        if bw:
            p.append(f'<text x="{bx}" y="{y + 56}" font-family="{MONO}" font-size="23" fill="{accent}">{esc(G.fmt_bw(bw))}</text>')
            frac = math.log10(bw / 100 + 1) / math.log10(22000 / 100 + 1)
            bw_w = max(int(300 * frac), 5)
            p.append(f'<rect x="{bx}" y="{y + 66}" width="300" height="4" fill="{P["track"]}"/>')
            p.append(f'<rect x="{bx}" y="{y + 66}" width="{bw_w}" height="4" fill="{accent}"/>')
        else:
            p.append(f'<text x="{bx}" y="{y + 56}" font-family="{MONO}" font-size="23" fill="{P["muted"]}">—</text>')
        y += step
    p.append(foot(W, H, f'{d["tag"]} · 2026-12-15 / 12-16', lang, P))
    p.append("</svg>")
    return "\n".join(p)


# ------------------------------------------------------------------ speed
def speed_svg(lang, P):
    d = G.L[lang]
    W, H = 1600, 940
    f = SANS[lang]
    rows = [
        ("Rubin (Vera Rubin)", 22000, "×12 vs 5090"),
        ("B300", 8000, "×4.4"),
        ("__ASCEND__", 4000, "×2.2"),
        ("H100", 3350, "×1.9"),
        ("RTX 5090", 1800, "×1"),
        ("DGX Spark (GB10)", 273, "×0.15"),
    ]
    p = [svg_open(W, H), head(W, d["tag"], d["speed_title"], d["speed_sub"], lang, P, H)]
    x0, track = 520, 800
    y, step = 272, 92
    for i, (name, val, mult) in enumerate(rows):
        top = i < 4
        if name == "__ASCEND__":
            name = "昇腾 950DT" if lang == "zh" else "Ascend 950DT"
        accent = P["accent"] if top else P["bar_muted"]
        p.append(f'<text x="72" y="{y + 32}" font-family="{f}" font-size="25" font-weight="600" fill="{P["ink"]}">{esc(name)}</text>')
        p.append(f'<text x="72" y="{y + 58}" font-family="{MONO}" font-size="15" fill="{P["muted"]}">{esc(mult)}</text>')
        bw = max(int(track * val / 22000), 6)
        p.append(f'<rect x="{x0}" y="{y + 4}" width="{track}" height="34" fill="{P["track"]}"/>')
        p.append(f'<rect x="{x0}" y="{y + 4}" width="{bw}" height="34" fill="{accent}"/>')
        p.append(f'<text x="{W - 72}" y="{y + 31}" text-anchor="end" font-family="{MONO}" font-size="25" fill="{P["ink"] if top else P["muted"]}">{esc(G.fmt_bw(val))}</text>')
        y += step
    p.append(foot(W, H, "DGX Spark 273 GB/s → Rubin 22 TB/s (≈80×)" if lang != "zh" else "DGX Spark 273 GB/s → Rubin 22 TB/s（约 80 倍）", lang, P))
    p.append("</svg>")
    return "\n".join(p)


# ------------------------------------------------------------------ memory
def memory_svg(lang, P):
    d = G.L[lang]
    W, H = 1600, 940
    f = SANS[lang]
    rows = [
        ("Rubin", 288), ("B300", 288), ("AMD MI355X", 288),
        ("昇腾 950DT", 144), ("H200", 141), ("DGX Spark (GB10)", 128),
        ("H100", 80), ("RTX 5090", 32),
    ]
    sub = d["mem_sub"].replace("显存", "memory") if lang == "en" else d["mem_sub"]
    p = [svg_open(W, H), head(W, d["tag"], d["mem_title"], sub, lang, P, H)]
    x0, track = 520, 800
    y, step = 308, 66
    for i, (name, val) in enumerate(rows):
        hot = i < 5
        accent = P["accent"] if hot else P["bar_muted"]
        p.append(f'<text x="72" y="{y + 26}" font-family="{f}" font-size="23" font-weight="600" fill="{P["ink"]}">{esc(name)}</text>')
        bw = int(track * val / 300)
        p.append(f'<rect x="{x0}" y="{y + 4}" width="{track}" height="26" fill="{P["track"]}"/>')
        p.append(f'<rect x="{x0}" y="{y + 4}" width="{bw}" height="26" fill="{accent}"/>')
        p.append(f'<text x="{W - 72}" y="{y + 26}" text-anchor="end" font-family="{MONO}" font-size="22" fill="{P["ink"] if hot else P["muted"]}">{val} GB</text>')
        y += step
    mx = x0 + int(track * 70 / 300)
    p.append(f'<line x1="{mx}" y1="216" x2="{mx}" y2="{y + 8}" stroke="{P["head"]}" stroke-width="2" stroke-dasharray="6 6"/>')
    p.append(f'<rect x="{mx - 230}" y="234" width="460" height="36" fill="{P["bg"]}" stroke="{P["head"]}"/>')
    p.append(f'<text x="{mx}" y="258" text-anchor="middle" font-family="{f}" font-size="18" fill="{P["head"]}">{esc(d["mem_line"])}</text>')
    p.append(foot(W, H, "288 GB = RTX 5090 32 GB × 9" if lang != "zh" else "288 GB = RTX 5090 32 GB 的 9 倍", lang, P))
    p.append("</svg>")
    return "\n".join(p)


# ------------------------------------------------------------------ bar charts (charts.json)
def bar_chart(chart, lang, P):
    W, H = 1600, 900
    f = SANS[lang]
    p = [svg_open(W, H), head(W, chart["tag"], chart["title"][lang], chart["sub"][lang], lang, P, H)]
    rows = chart["rows"]
    scale = chart.get("scale") or max(r["value"] for r in rows)
    x0, track = 72, W - 144 - 340  # label above bar, value right
    y = 280
    step = 156 if len(rows) >= 3 else 176
    colors = {"teal": P["accent"], "amber": P["amber"], "blue": P["blue"], "violet": P["violet"]}
    for r in rows:
        lab = r["label"][lang] if isinstance(r["label"], dict) else r["label"]
        col = colors.get(r.get("color", "teal"), P["accent"])
        p.append(f'<text x="72" y="{y}" font-family="{f}" font-size="23" font-weight="600" fill="{P["ink"]}">{esc(lab)}</text>')
        bw = max(int(track * r["value"] / scale), 5)
        p.append(f'<rect x="72" y="{y + 18}" width="{track}" height="32" fill="{P["track"]}"/>')
        p.append(f'<rect x="72" y="{y + 18}" width="{bw}" height="32" fill="{col}"/>')
        p.append(f'<text x="{W - 72}" y="{y + 43}" text-anchor="end" font-family="{MONO}" font-size="30" fill="{col}">{esc(r["display"])}<tspan font-size="17" fill="{P["muted"]}"> {esc(r["unit"])}</tspan></text>')
        y += step
    p.append(foot(W, H, chart["foot"][lang], lang, P))
    p.append("</svg>")
    return "\n".join(p)


def main():
    charts = json.loads((ROOT / "charts.json").read_text(encoding="utf-8"))
    bar_ids = {}
    for c in charts["charts"]:
        bar_ids[c["id"]] = dict(c, tag=charts["tag"])
    n = 0
    for theme, P, base in (("light", LIGHT, ROOT / "assets" / "svg_light"),
                            ("dark", DARK, ROOT / "assets" / "svg_dark")):
        for lang in LANGS:
            out = base / lang
            out.mkdir(parents=True, exist_ok=True)
            files = {
                "ranking": ranking_svg(lang, P),
                "speed": speed_svg(lang, P),
                "memory": memory_svg(lang, P),
            }
            for cid, c in bar_ids.items():
                files[cid] = bar_chart(c, lang, P)
            for name, svg in files.items():
                (out / f"{name}.svg").write_text(svg, encoding="utf-8")
                n += 1
    print("wrote", n, "editorial svgs")


if __name__ == "__main__":
    main()
