#!/usr/bin/env python3
"""High-quality inline SVG graphics for gpu-rank-10-6-1215 (4 languages).

Writes assets/svg/<lang>/:
  ranking.svg   — full TOP 10 board (1–10)
  speed.svg     — memory bandwidth ladder (GB/s → TB/s)
  memory.svg    — VRAM capacity ladder with the 70 GB model line
  card_rankN.svg — exploded-chip spec cards for ranks 1–5 (part 2)
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "svg"
LANGS = ("ko", "en", "zh", "ja")
FONT = {
    "ko": "'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif",
    "en": "'Inter','Helvetica Neue',Arial,sans-serif",
    "zh": "'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif",
    "ja": "'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif",
}
MONO = "'JetBrains Mono','SF Mono','Menlo',monospace"
BG = "#0a090d"
INK = "#f4efe4"
MUTED = "#9a9384"
GOLD = "#e8b25c"
GOLD2 = "#f7d89b"
LINE = "#2a251b"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def defs():
    return f"""
<defs>
  <linearGradient id="bgGlow" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1a1410"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="#0e0c12"/>
  </linearGradient>
  <radialGradient id="halo" cx=".5" cy=".35" r=".65">
    <stop offset="0" stop-color="#c98a35" stop-opacity=".28"/><stop offset="1" stop-color="#c98a35" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{GOLD2}"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="#93631f"/>
  </linearGradient>
  <linearGradient id="goldDim" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#8a7a5c"/><stop offset="1" stop-color="#453a28"/>
  </linearGradient>
  <linearGradient id="pcb" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1a1712"/><stop offset="1" stop-color="#0e0d0b"/>
  </linearGradient>
  <linearGradient id="die" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#7fe3d6"/><stop offset=".5" stop-color="#3f8f8a"/><stop offset="1" stop-color="#1f3f47"/>
  </linearGradient>
  <linearGradient id="die2" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#9c8fe8"/><stop offset=".55" stop-color="#4b437e"/><stop offset="1" stop-color="#221f3c"/>
  </linearGradient>
  <linearGradient id="die3" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#d9b46a"/><stop offset=".55" stop-color="#8b6426"/><stop offset="1" stop-color="#3a2a10"/>
  </linearGradient>
  <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="10"/>
  </filter>
  <pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1" fill="#d7a95a" opacity=".35"/>
  </pattern>
</defs>"""


def frame(w, h, tag, title, sub, lang):
    f = FONT[lang]
    return f"""<rect width="{w}" height="{h}" fill="url(#bgGlow)"/>
<rect width="{w}" height="{h}" fill="url(#halo)"/>
<text x="72" y="66" font-family={dot(MONO)} font-size="19" letter-spacing="3" fill="{MUTED}">{esc(tag)}</text>
<text x="72" y="142" font-family="{f}" font-size="52" font-weight="700" fill="{INK}">{esc(title)}</text>
<text x="72" y="186" font-family="{f}" font-size="23" fill="{MUTED}">{esc(sub)}</text>"""


def dot(s):
    return f'"{s}"'


# ---------------------------------------------------------------- data
# (rank, name, vendor key, vram GB or None, bw GB/s or None, price/note key)
RANKING = [
    (1, "Rubin (Vera Rubin)", "nvidia", 288, 22000, "rubin"),
    (2, "B300", "nvidia", 288, 8000, "b300"),
    (3, "MI355X", "amd", 288, None, "mi355x"),
    (4, "H200", "nvidia", 141, None, "h200"),
    (5, "Ascend 950DT", "huawei", 144, 4000, "950dt"),
    (6, "H100", "nvidia", 80, 3350, "h100"),
    (7, "Ascend 910C", "huawei", None, None, "910c"),
    (8, "RTX PRO 6000", "nvidia", None, None, "pro6000"),
    (9, "DGX Spark (GB10)", "nvidia", 128, 273, "spark"),
    (10, "RTX 5090", "nvidia", 32, 1800, "5090"),
]

VENDOR = {
    "ko": {"nvidia": "엔비디아", "amd": "AMD", "huawei": "화웨이"},
    "en": {"nvidia": "NVIDIA", "amd": "AMD", "huawei": "Huawei"},
    "zh": {"nvidia": "英伟达", "amd": "AMD", "huawei": "华为"},
    "ja": {"nvidia": "NVIDIA", "amd": "AMD", "huawei": "Huawei"},
}
NOTE = {
    "ko": {"rubin": "비소매 · 가격 비공개", "b300": "≈$53,800", "mi355x": "가격 비공개 · 云 $8.6/h", "h200": "$30k–40k", "950dt": "가격 미표기", "h100": "$25k–31k", "910c": "华为未公开", "pro6000": "$16,000", "spark": "—", "5090": "¥50,000"},
    "en": {"rubin": "not sold · no public price", "b300": "≈$53,800", "mi355x": "no list price · cloud $8.6/h", "h200": "$30k–40k", "950dt": "price not shown", "h100": "$25k–31k", "910c": "Huawei: not public", "pro6000": "$16,000", "spark": "—", "5090": "¥50,000"},
    "zh": {"rubin": "不零售 · 无公开价", "b300": "≈$53,800", "mi355x": "官方不公开 · 云 $8.6/时", "h200": "$30k–40k", "950dt": "价格未标", "h100": "$25k–31k", "910c": "华为未公开", "pro6000": "$16,000", "spark": "—", "5090": "¥50,000"},
    "ja": {"rubin": "非販売 · 価格非公開", "b300": "≈$53,800", "mi355x": "価格非公開 · クラウド $8.6/h", "h200": "$30k–40k", "950dt": "価格非表示", "h100": "$25k–31k", "910c": "华为未公開", "pro6000": "$16,000", "spark": "—", "5090": "¥50,000"},
}
L = {
    "ko": {
        "tag": "GPU TOP 10 · WEIXIN CHANNELS",
        "rank_title": "GPU TOP 10 — 전체 순위", "rank_sub": "1편(2026-12-15) 10~6위 + 2편(2026-12-16) 5~1위 · 자체 순위",
        "vram": "显存", "bw": "每秒 데이터", "none": "—", "top5": "2편 · 5~1위", "bot5": "1편 · 10~6위",
        "speed_title": "메모리 속도 — 초당 데이터 이동량", "speed_sub": "영상 화면에 나온 수치 · 아래는 5090 대비 배수",
        "mem_title": "메모리 용량 — 대형 모델이 들어가나", "mem_sub": "70B 파라미터 모델 ≈ 70 GB(압축 후) vs GPU 显存",
        "mem_line": "700억 파라미터 모델 ≈ 70 GB (압축 후)", "model": "모델 기준선",
        "card_rank": "제 {}위", "vendor_line": {"950dt": "화웨이 · 올해 4분기 출시 예정", "h200": "엔비디아 · H100과 같은 칩", "mi355x": "AMD · 장점은 한 글자: 큼", "b300": "엔비디아 · 올해 가장 많이 사용", "rubin": "엔비디아 · 정식명 Vera Rubin"},
        "spec_vram": "显存", "spec_bw": "显存 속도", "spec_note": "핵심 포인트", "extra": "비고",
        "cards": {
            "950dt": [("144 GB", "H100 80 GB의 약 1.8배"), ("每秒 4 TB", "H100 3.35 TB보다 조금 빠름"), ("算力 不如 H100", "HBM은 华为 자체 제조 · 1024张超节点")],
            "h200": [("141 GB", "H100 80 GB에서 거의 2배"), ("与 H100 同芯片", "显存을 더 크고 빠르게 교체"), ("$30k–40k", "3자 견적 · 美 수출 허가 후 字节·腾讯 ≈1만张")],
            "mi355x": [("288 GB", "H200의 2배"), ("价格 不公开", "甲骨文云 한 장 시간당 ≈$8.6"), ("短板: 소프트웨어", "하드웨어는 약점 아님 · AI 소프트웨어 대부분 NVIDIA 기준")],
            "b300": [("288 GB", "큰 다이 2개를 고속 직결해 1칩으로"), ("每秒 8 TB", "연산력 1.5배 (NVIDIA 공표 기준)"), ("≈$53,800", "≈¥37万 · 지금 5090 약 7장 값")],
            "rubin": [("288 GB · HBM4", "차세대 HBM4"), ("每秒 22 TB", "5090의 12배 (NVIDIA 초기 데이터)"), ("비소매 · 계약 판매", "가격 비공개 · 2026 1월投产→8月출하→10月云上线")],
        },
        "src": "출처: 微信视频号 治愈退休君 · 画面 카드",
    },
    "en": {
        "tag": "GPU TOP 10 · WEIXIN CHANNELS",
        "rank_title": "GPU TOP 10 — the full ranking", "rank_sub": "Part 1 (2026-12-15) 10th–6th + Part 2 (2026-12-16) 5th–1st · the creator's own list",
        "vram": "VRAM", "bw": "Data / sec", "none": "—", "top5": "Part 2 · 5th–1st", "bot5": "Part 1 · 10th–6th",
        "speed_title": "VRAM speed — bytes moved per second", "speed_sub": "Figures shown on screen · × is relative to the RTX 5090",
        "mem_title": "VRAM capacity — does the model fit?", "mem_sub": "A 70B-parameter model ≈ 70 GB after compression, against each GPU's 显存",
        "mem_line": "70B-parameter model ≈ 70 GB (compressed)", "model": "model baseline",
        "card_rank": "Rank {}", "vendor_line": {"950dt": "Huawei · ships Q4 this year", "h200": "NVIDIA · same chip as the H100", "mi355x": "AMD · the selling point is one word: big", "b300": "NVIDIA · most used this year", "rubin": "NVIDIA · full name Vera Rubin"},
        "spec_vram": "VRAM", "spec_bw": "显存 speed", "spec_note": "Key points", "extra": "Notes",
        "cards": {
            "950dt": [("144 GB", "about 1.8× the H100's 80 GB"), ("4 TB/s", "slightly above the H100's 3.35 TB/s"), ("compute below H100", "in-house Huawei HBM · 1,024-unit supernode")],
            "h200": [("141 GB", "nearly 2× the H100's 80 GB"), ("same chip as H100", "swapped for bigger, faster memory"), ("$30k–40k", "third-party quote · 字节 & 腾讯 ≈10k each after US export approval")],
            "mi355x": [("288 GB", "twice the H200"), ("price not public", "Oracle Cloud ≈$8.6 per card-hour"), ("weak spot: software", "hardware is fine · most AI software targets NVIDIA")],
            "b300": [("288 GB", "two large dies connected as one chip"), ("8 TB/s", "1.5× compute (NVIDIA's published figure)"), ("≈$53,800", "≈¥370k · about seven current 5090s")],
            "rubin": [("288 GB · HBM4", "the next HBM generation"), ("22 TB/s", "12× the 5090 (NVIDIA preliminary figure)"), ("not retail · contract only", "no public price · 2026: Jan production → Aug volume → Oct cloud launch")],
        },
        "src": "Source: WeChat Channels 治愈退休君 · on-screen cards",
    },
    "zh": {
        "tag": "GPU TOP 10 · WEIXIN CHANNELS",
        "rank_title": "显卡 TOP 10 — 完整排名", "rank_sub": "上集（2026-12-15）10～6 名 + 下集（2026-12-16）5～1 名 · 作者自己的排法",
        "vram": "显存", "bw": "每秒能搬", "none": "—", "top5": "下集 · 5～1 名", "bot5": "上集 · 10～6 名",
        "speed_title": "显存速度 — 每秒搬多少数据", "speed_sub": "画面原始数字 · 倍数为相对 RTX 5090",
        "mem_title": "显存容量 — 装不装得下大模型", "mem_sub": "700 亿参数模型压缩后约 70 GB，对照各家显存",
        "mem_line": "700 亿参数模型 ≈ 70 GB（压缩后）", "model": "模型基线",
        "card_rank": "第 {} 名", "vendor_line": {"950dt": "华为 · 今年第四季度上市", "h200": "英伟达 · 跟 H100 同一颗芯片", "mi355x": "AMD · 卖点就一个字：大", "b300": "英伟达 · 今年用得最多", "rubin": "英伟达 · 全名 Vera Rubin"},
        "spec_vram": "显存", "spec_bw": "显存速度", "spec_note": "关键点", "extra": "备注",
        "cards": {
            "950dt": [("144 GB", "约为 H100 80 GB 的 1.8 倍"), ("每秒 4 TB", "比 H100 的 3.35 TB 还快一点"), ("算力 不如 H100", "HBM 华为自己做 · 1024 张超节点")],
            "h200": [("141 GB", "比 H100 的 80 GB 差不多翻倍"), ("跟 H100 同一颗芯片", "换来更大更快的显存"), ("$30k–40k", "第三方报价 · 美国批出口后 字节·腾讯各约 1 万张")],
            "mi355x": [("288 GB", "是 H200 的两倍"), ("价格 不公开", "甲骨文云一张卡一小时 ≈$8.6"), ("短板在软件", "硬件不是短板 · 多数 AI 软件照着英伟达写")],
            "b300": [("288 GB", "两块大芯片高速直连成一颗"), ("每秒 8 TB", "算力 1.5 倍（按英伟达公布的数字）"), ("≈$53,800", "≈¥37 万 · 差不多买七张现在的 5090")],
            "rubin": [("288 GB · HBM4", "换成新一代 HBM4"), ("每秒 22 TB", "是 5090 的 12 倍（英伟达初步数据）"), ("不零售 · 只签合同", "没有公开价格 · 2026：1月投产→8月出货→10月云上线")],
        },
        "src": "来源：微信视频号 治愈退休君 · 画面卡片",
    },
    "ja": {
        "tag": "GPU TOP 10 · WEIXIN CHANNELS",
        "rank_title": "GPU TOP 10 — 全順位", "rank_sub": "上編（2026-12-15）10〜6 位 + 下編（2026-12-16）5〜1 位・作者独自の並べ方",
        "vram": "显存", "bw": "毎秒の転送量", "none": "—", "top5": "下編 · 5〜1 位", "bot5": "上編 · 10〜6 位",
        "speed_title": "メモリ速度 — 1 秒に運べるデータ量", "speed_sub": "画面の数値そのまま・倍率は RTX 5090 比",
        "mem_title": "メモリ容量 — 大規模モデルが載るか", "mem_sub": "700 億パラメータモデルは圧縮後およそ 70 GB、各 GPU の显存と比較",
        "mem_line": "700 億パラメータモデル ≈ 70 GB（圧縮後）", "model": "モデル基準線",
        "card_rank": "第 {} 位", "vendor_line": {"950dt": "Huawei · 今年第 4 四半期に発売予定", "h200": "NVIDIA · H100 と同じチップ", "mi355x": "AMD · 売りは一言「大きい」", "b300": "NVIDIA · 今年最も使われた", "rubin": "NVIDIA · 正式名 Vera Rubin"},
        "spec_vram": "显存", "spec_bw": "显存速度", "spec_note": "要点", "extra": "メモ",
        "cards": {
            "950dt": [("144 GB", "H100 の 80 GB の約 1.8 倍"), ("毎秒 4 TB", "H100 の 3.35 TB より少し速い"), ("算力は H100 未満", "HBM は Huawei 自社製造・1024 枚の超ノード")],
            "h200": [("141 GB", "H100 の 80 GB からほぼ倍増"), ("H100 と同じチップ", "显存だけ大きく速く"), ("$30k–40k", "第三者見積り・米輸出許可後に字節・騰訊が各約 1 万枚")],
            "mi355x": [("288 GB", "H200 の 2 倍"), ("価格は非公開", "Oracle クラウドで 1 枚 1 時間 ≈$8.6"), ("弱点はソフトウェア", "ハードは弱点でない・AI ソフトはほぼ NVIDIA 向け")],
            "b300": [("288 GB", "大型ダイ 2 個を高速直結して 1 チップに"), ("毎秒 8 TB", "演算 1.5 倍（NVIDIA 公表値）"), ("≈$53,800", "≈¥37 万・いまの 5090 なら約 7 枚分")],
            "rubin": [("288 GB · HBM4", "次世代 HBM4 へ"), ("毎秒 22 TB", "5090 の 12 倍（NVIDIA 公表の初期値）"), ("非販売・契約のみ", "価格非公開・2026 年 1 月投产→8 月出荷→10 月クラウド開始")],
        },
        "src": "出典：WeChat 動画 治愈退休君・画面カード",
    },
}


def fmt_bw(v):
    if v is None:
        return None
    if v < 1000:
        return f"{v} GB/s"
    t = v / 1000
    s = f"{t:.2f}".rstrip("0").rstrip(".")
    return f"{s} TB/s"


# ---------------------------------------------------------------- ranking
def ranking_svg(lang):
    d = L[lang]
    f = FONT[lang]
    W, H = 1600, 1240
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         defs(),
         frame(W, H, d["tag"], d["rank_title"], d["rank_sub"], lang)]
    y0, step, rh = 238, 93, 84
    # section labels
    p.append(f'<text x="72" y="{y0 - 14}" font-family="{f}" font-size="20" fill="{GOLD}">{esc(d["top5"])}</text>')
    p.append(f'<text x="72" y="{y0 + 5 * step - 12}" font-family="{f}" font-size="20" fill="{MUTED}">{esc(d["bot5"])}</text>')
    y = y0 + 10
    for i, (rk, name, vendor, vram, bw, key) in enumerate(RANKING):
        if rk == 6:
            y += 8
        top = rk <= 5
        fill = "#17130d" if top else "#121116"
        stroke = "#4b3a1d" if top else "#26243a"
        num_col = GOLD if top else "#7d7a86"
        p.append(f'<g>')
        p.append(f'<rect x="72" y="{y}" width="1456" height="{rh}" rx="14" fill="{fill}" stroke="{stroke}"/>')
        if top:
            p.append(f'<rect x="72" y="{y}" width="6" height="{rh}" rx="3" fill="url(#gold)"/>')
        p.append(f'<text x="122" y="{y + 58}" text-anchor="middle" font-family="{MONO}" font-size="40" font-weight="700" fill="{num_col}">{rk}</text>')
        p.append(f'<text x="168" y="{y + 42}" font-family="{f}" font-size="31" font-weight="700" fill="{INK}">{esc(name)}</text>')
        p.append(f'<text x="168" y="{y + 68}" font-family="{f}" font-size="20" fill="{MUTED}">{esc(VENDOR[lang][vendor])} · {esc(NOTE[lang][key])}</text>')
        # vram
        vx = 900
        p.append(f'<text x="{vx}" y="{y + 34}" font-family="{f}" font-size="17" fill="{MUTED}">{esc(d["vram"])}</text>')
        vram_s = f"{vram} GB" if vram else d["none"]
        p.append(f'<text x="{vx}" y="{y + 64}" font-family="{MONO}" font-size="23" fill="{INK if vram else MUTED}">{esc(vram_s)}</text>')
        # bandwidth
        if bw:
            bx = 1070
            p.append(f'<text x="{bx}" y="{y + 34}" font-family="{f}" font-size="17" fill="{MUTED}">{esc(d["bw"])}</text>')
            p.append(f'<text x="{bx}" y="{y + 64}" font-family="{MONO}" font-size="23" fill="{GOLD if top else INK}">{esc(fmt_bw(bw))}</text>')
            # mini bar
            import math
            frac = math.log10(bw / 100 + 1) / math.log10(22000 / 100 + 1)
            bw_w = int(420 * frac)
            p.append(f'<rect x="{bx}" y="{y + 70}" width="420" height="5" rx="2.5" fill="#26221a"/>')
            p.append(f'<rect x="{bx}" y="{y + 70}" width="{max(bw_w, 5)}" height="5" rx="2.5" fill="{"url(#gold)" if top else "#6e6a78"}"/>')
        p.append('</g>')
        y += step
    p.append('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- speed ladder
def speed_svg(lang):
    d = L[lang]
    f = FONT[lang]
    W, H = 1600, 940
    rows = [
        ("Rubin (Vera Rubin)", 22000, "×12 vs 5090"),
        ("B300", 8000, "×4.4"),
        ("__ASCEND__", 4000, "×2.2"),
        ("H100", 3350, "×1.9"),
        ("RTX 5090", 1800, "×1"),
        ("DGX Spark (GB10)", 273, "×0.15"),
    ]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         defs(), frame(W, H, d["tag"], d["speed_title"], d["speed_sub"], lang)]
    x0, track = 430, 900
    y, step = 258, 96
    scale_max = 22000
    for i, (name, val, mult) in enumerate(rows):
        top = i < 4
        if name == "__ASCEND__":
            name = "昇腾 950DT" if lang == "zh" else "Ascend 950DT"
        p.append(f'<text x="72" y="{y + 36}" font-family="{f}" font-size="25" font-weight="600" fill="{INK}">{esc(name)}</text>')
        p.append(f'<text x="72" y="{y + 62}" font-family="{MONO}" font-size="17" fill="{MUTED}">{esc(mult)}</text>')
        p.append(f'<rect x="{x0}" y="{y + 6}" width="{track}" height="46" rx="9" fill="#15130f" stroke="{LINE}"/>')
        bw = max(int(track * val / scale_max), 6)
        p.append(f'<rect x="{x0}" y="{y + 6}" width="{bw}" height="46" rx="9" fill="{"url(#gold)" if top else "#4a4658"}"/>')
        p.append(f'<text x="{x0 + track + 26}" y="{y + 40}" font-family="{MONO}" font-size="27" font-weight="700" fill="{GOLD if top else INK}">{esc(fmt_bw(val))}</text>')
        y += step
    p.append(f'<path d="M72 {y + 6}H1528" stroke="{LINE}"/>')
    p.append(f'<text x="72" y="{y + 46}" font-family="{f}" font-size="20" fill="{MUTED}">{esc("DGX Spark 273 GB/s → Rubin 22 TB/s (≈80×)" if lang != "zh" else "DGX Spark 273 GB/s → Rubin 22 TB/s（约 80 倍）")}</text>')
    p.append('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- memory ladder
def memory_svg(lang):
    d = L[lang]
    f = FONT[lang]
    W, H = 1600, 940
    rows = [
        ("Rubin", 288),
        ("B300", 288),
        ("AMD MI355X", 288),
        ("昇腾 950DT", 144),
        ("H200", 141),
        ("DGX Spark (GB10)", 128),
        ("H100", 80),
        ("RTX 5090", 32),
    ]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         defs(), frame(W, H, d["tag"], d["mem_title"], d["mem_sub"], lang)]
    x0, track = 430, 900
    y, step = 262, 76
    scale = 300
    for i, (name, val) in enumerate(rows):
        gold = name in ("Rubin", "B300", "AMD MI355X", "昇腾 950DT", "H200")
        p.append(f'<text x="72" y="{y + 30}" font-family="{f}" font-size="23" font-weight="600" fill="{INK}">{esc(name)}</text>')
        p.append(f'<rect x="{x0}" y="{y + 2}" width="{track}" height="34" rx="8" fill="#15130f" stroke="{LINE}"/>')
        bw = int(track * val / scale)
        p.append(f'<rect x="{x0}" y="{y + 2}" width="{bw}" height="34" rx="8" fill="{"url(#gold)" if gold else "#4a4658"}"/>')
        p.append(f'<text x="{x0 + track + 26}" y="{y + 28}" font-family="{MONO}" font-size="24" font-weight="700" fill="{GOLD if gold else INK}">{val} GB</text>')
        y += step
    # 70 GB model line
    mx = x0 + int(track * 70 / scale)
    p.append(f'<line x1="{mx}" y1="238" x2="{mx}" y2="{y + 4}" stroke="#7fe3d6" stroke-width="2" stroke-dasharray="7 7" opacity=".8"/>')
    p.append(f'<rect x="{mx - 230}" y="196" width="460" height="36" rx="18" fill="#0f1a1a" stroke="#3f8f8a"/>')
    p.append(f'<text x="{mx}" y="221" text-anchor="middle" font-family="{f}" font-size="19" fill="#9de6da">{esc(d["mem_line"])}</text>')
    p.append(f'<text x="72" y="{y + 44}" font-family="{f}" font-size="20" fill="{MUTED}">{esc("288 GB = RTX 5090 32 GB × 9" if lang != "zh" else "288 GB = RTX 5090 32 GB 的 9 倍")}</text>')
    p.append('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- spec cards (ranks 5→1)
CHIP = {
    "950dt": {"kind": "dual", "main": "die3", "hbm": "die3", "pipes": True, "lid": True},
    "h200": {"kind": "ring", "main": "die", "hbm": "die3", "pipes": False, "lid": True},
    "mi355x": {"kind": "quad", "main": "die", "hbm": "die2", "pipes": True, "lid": True},
    "b300": {"kind": "giant", "main": "die3", "hbm": "die3", "pipes": True, "lid": True},
    "rubin": {"kind": "rack", "main": "die3", "hbm": "die3", "pipes": True, "lid": False},
}
CARD_RANK = {"950dt": 5, "h200": 4, "mi355x": 3, "b300": 2, "rubin": 1}


def chip_art(kind, cx, cy, wid, spec):
    """Top-down exploded schematic: lid / dies / board stacked vertically."""
    g = []
    bw, bh = wid, int(wid * 0.62)
    # ground shadow
    g.append(f'<ellipse cx="{cx}" cy="{cy + bh * 0.62}" rx="{bw * 0.52}" ry="26" fill="#000" opacity=".55" filter="url(#soft)"/>')
    # PCB board
    by = cy + bh * 0.28
    g.append(f'<rect x="{cx - bw / 2}" y="{by}" width="{bw}" height="{bh * 0.42}" rx="14" fill="url(#pcb)" stroke="#5b4a2a"/>')
    g.append(f'<rect x="{cx - bw / 2 + 8}" y="{by + 8}" width="{bw - 16}" height="{bh * 0.42 - 16}" rx="10" fill="url(#dots)" opacity=".7"/>')
    # board edge pins
    for i in range(0, 14):
        g.append(f'<rect x="{cx - bw / 2 + 16 + i * (bw - 32) / 14}" y="{by + bh * 0.42 - 10}" width="10" height="7" rx="2" fill="url(#gold)" opacity=".8"/>')
    # central socket
    g.append(f'<rect x="{cx - bw * 0.34}" y="{by + bh * 0.12}" width="{bw * 0.68}" height="{bh * 0.2}" rx="8" fill="#0b0a09" stroke="#3c3221"/>')

    # die plate
    py = cy - bh * 0.16
    pw, ph = bw * 0.78, bh * 0.46
    g.append(f'<rect x="{cx - pw / 2}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#12110d" stroke="url(#goldDim)" stroke-width="2"/>')

    if kind in ("dual",):
        # two central dies + two columns of HBM stacks
        for sx in (-1, 1):
            g.append(f'<rect x="{cx - pw * 0.3 + (sx + 1) * pw * 0.3 - 6}" y="{py + ph * 0.18}" width="{pw * 0.27}" height="{ph * 0.58}" rx="6" fill="url(#die3)" stroke="#f2d69a" stroke-opacity=".6"/>')
        for i in range(4):
            for sx in (-1, 1):
                hx = cx + sx * (pw * 0.44) - (pw * 0.075 if sx > 0 else 0)
                g.append(f'<rect x="{hx}" y="{py + 10 + i * (ph - 20) / 4}" width="{pw * 0.075}" height="{(ph - 34) / 4}" rx="4" fill="url(#die3)" stroke="#e0b871" stroke-opacity=".5"/>')
    elif kind == "ring":
        g.append(f'<rect x="{cx - pw * 0.28}" y="{py + ph * 0.16}" width="{pw * 0.56}" height="{ph * 0.68}" rx="8" fill="url(#die)" stroke="#9fe0d6" stroke-opacity=".5"/>')
        for i in range(3):
            for sy in (-1, 1):
                g.append(f'<rect x="{cx - pw * 0.42 + i * pw * 0.31}" y="{py + (10 if sy < 0 else ph * 0.78 - 4)}" width="{pw * 0.2}" height="{ph * 0.2}" rx="5" fill="url(#die3)" stroke="#e6c17e" stroke-opacity=".5"/>')
    elif kind == "quad":
        for ix in range(4):
            for iy in range(2):
                g.append(f'<rect x="{cx - pw * 0.36 + ix * pw * 0.19}" y="{py + ph * 0.1 + iy * ph * 0.42}" width="{pw * 0.15}" height="{ph * 0.34}" rx="5" fill="url({spec["main"]})" stroke="#8fe2d5" stroke-opacity=".45"/>')
        for i in range(3):
            for sx in (-1, 1):
                g.append(f'<rect x="{cx + sx * pw * 0.48 - (pw * 0.06 if sx > 0 else 0)}" y="{py + 8 + i * (ph - 16) / 3}" width="{pw * 0.06}" height="{(ph - 30) / 3}" rx="4" fill="url(#die2)" stroke="#c1b5ff" stroke-opacity=".4"/>')
    elif kind == "giant":
        for sx in (-1, 1):
            g.append(f'<rect x="{cx - pw * 0.45 + (sx + 1) * pw * 0.23}" y="{py + ph * 0.14}" width="{pw * 0.42}" height="{ph * 0.68}" rx="7" fill="url(#die3)" stroke="#f2d69a" stroke-opacity=".55"/>')
            for i in range(3):
                g.append(f'<rect x="{cx - pw * 0.45 + (sx + 1) * pw * 0.23}" y="{py + ph * 0.14 + i * ph * 0.23}" width="{pw * 0.42}" height="2" fill="#3d2c12" opacity=".7"/>')
        for sx in (-1, 1):
            g.append(f'<rect x="{cx + sx * pw * 0.55 - pw * 0.05}" y="{py + 12}" width="{pw * 0.05}" height="{ph - 24}" rx="4" fill="url(#die3)" opacity=".85"/>')
    elif kind == "rack":
        # long rack module: 3 gold lids across a board
        g2 = []
        rw, rh = bw * 1.02, bh * 0.46
        g2.append(f'<rect x="{cx - rw / 2}" y="{cy - rh * 0.1}" width="{rw}" height="{rh * 0.9}" rx="12" fill="url(#pcb)" stroke="#5b4a2a"/>')
        for i in range(3):
            bx = cx - rw / 2 + 24 + i * (rw - 48) / 3
            g2.append(f'<rect x="{bx}" y="{cy - rh * 0.3}" width="{(rw - 48) / 3 - 12}" height="{rh * 0.62}" rx="8" fill="url(#gold)" stroke="#fbe4b0" stroke-opacity=".6"/>')
            g2.append(f'<rect x="{bx + 14}" y="{cy - rh * 0.3 + 14}" width="{(rw - 48) / 3 - 40}" height="{rh * 0.62 - 28}" rx="5" fill="#2b2315" opacity=".35"/>')
        # connectors left/right
        for sx in (-1, 1):
            g2.append(f'<rect x="{cx + sx * (rw / 2 - 10) - 8}" y="{cy - rh * 0.2}" width="16" height="{rh * 0.7}" rx="3" fill="#2a2418" stroke="#8a7040"/>')
        return "".join(g2)

    # lid / cold plate floating above
    if spec.get("lid"):
        ly = py - ph * 0.86
        lw, lh = pw * 0.94, ph * 0.7
        g.append(f'<rect x="{cx - lw / 2}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="url(#gold)" opacity=".92" stroke="#fce8bd" stroke-opacity=".7"/>')
        g.append(f'<rect x="{cx - lw / 2 + 22}" y="{ly + 18}" width="{lw - 44}" height="{lh - 36}" rx="9" fill="#1c160c" opacity=".22"/>')
        g.append(f'<path d="M{cx - lw / 2 + 30} {ly + 12}H{cx + lw / 2 - 30}" stroke="#fff1cf" stroke-width="2" opacity=".55"/>')
        # drop lines from lid to die plate
        for lx in (-lw * 0.32, lw * 0.32):
            g.append(f'<line x1="{cx + lx}" y1="{ly + lh}" x2="{cx + lx}" y2="{py}" stroke="#c69a4c" stroke-dasharray="5 6" opacity=".45"/>')
    # heat pipes
    if spec.get("pipes") and kind != "rack":
        g.append(f'<path d="M{cx - bw * 0.2} {cy - bh * 0.56} C{cx - bw * 0.1} {cy - bh * 0.74}, {cx + bw * 0.1} {cy - bh * 0.74}, {cx + bw * 0.2} {cy - bh * 0.56}" fill="none" stroke="url(#goldDim)" stroke-width="14" stroke-linecap="round" opacity=".9"/>')
        g.append(f'<path d="M{cx - bw * 0.2} {cy - bh * 0.56} C{cx - bw * 0.1} {cy - bh * 0.74}, {cx + bw * 0.1} {cy - bh * 0.74}, {cx + bw * 0.2} {cy - bh * 0.56}" fill="none" stroke="#f5dfae" stroke-width="4" stroke-linecap="round" opacity=".6"/>')
    return "".join(g)


def card_svg(lang, key):
    d = L[lang]
    f = FONT[lang]
    W, H = 760, 1040
    rank = CARD_RANK[key]
    name = {"950dt": "Ascend 950DT", "h200": "H200", "mi355x": "AMD MI355X", "b300": "B300", "rubin": "Rubin (Vera Rubin)"}[key]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         defs(),
         f'<rect width="{W}" height="{H}" rx="28" fill="url(#bgGlow)"/>',
         f'<rect width="{W}" height="{H}" rx="28" fill="url(#halo)"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="27" fill="none" stroke="#3a2f1c"/>',
         f'<text x="48" y="62" font-family="{MONO}" font-size="17" letter-spacing="3" fill="{MUTED}">{esc(d["tag"])}</text>',
         f'<text x="48" y="138" font-family="{f}" font-size="30" font-weight="600" fill="{GOLD}">{esc(d["card_rank"].format(rank))}</text>',
         f'<text x="48" y="196" font-family="{f}" font-size="46" font-weight="800" fill="{INK}">{esc(name)}</text>',
         f'<text x="48" y="232" font-family="{f}" font-size="21" fill="{MUTED}">{esc(d["vendor_line"][key])}</text>']
    p.append(chip_art(CHIP[key]["kind"], 380, 488, 560, CHIP[key]))
    # spec pills
    cards = d["cards"][key]
    y = 742
    for i, (big, small) in enumerate(cards):
        p.append(f'<rect x="48" y="{y}" width="664" height="74" rx="14" fill="#14120f" stroke="#2c2418"/>')
        p.append(f'<rect x="48" y="{y}" width="5" height="74" rx="2.5" fill="url(#gold)"/>')
        p.append(f'<text x="74" y="{y + 34}" font-family="{MONO}" font-size="25" font-weight="700" fill="{INK}">{esc(big)}</text>')
        p.append(f'<text x="74" y="{y + 59}" font-family="{f}" font-size="18" fill="{MUTED}">{esc(small)}</text>')
        y += 88
    p.append(f'<text x="48" y="{H - 34}" font-family="{f}" font-size="15" fill="{MUTED}">{esc(d["src"])}</text>')
    p.append('</svg>')
    return "\n".join(p)


def main():
    for lang in LANGS:
        out = OUT / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "ranking.svg").write_text(ranking_svg(lang), encoding="utf-8")
        (out / "speed.svg").write_text(speed_svg(lang), encoding="utf-8")
        (out / "memory.svg").write_text(memory_svg(lang), encoding="utf-8")
        for key in CHIP:
            (out / f"card_rank{CARD_RANK[key]}.svg").write_text(card_svg(lang, key), encoding="utf-8")
        print("wrote svgs for", lang)


if __name__ == "__main__":
    main()
