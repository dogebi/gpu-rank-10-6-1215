#!/usr/bin/env python3
"""gpu-rank-10-6-1215 — 视频号 GPU TOP 10 (10–6위) 영상 해부 사이트, 4개 언어."""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.16"
SLUG = "gpu-rank-10-6-1215"
BASE = f"https://dogebi.github.io/{SLUG}/"
VIDEO = "https://weixin.qq.com/sph/A7OK0neKUF"
AUTHOR = "治愈退休君"
TITLE = "一张 RTX 5090，5 个月从 2 万涨到 5 万 — 显卡 TOP 10 · 上集（第 10～6 名）"

T = {
"ko": {
 "title": "GPU 랭킹 TOP 10 · 上편 — 대형 모델 기준 10위~6위 (视频号 해부)",
 "desc": "治愈退休君의 4분 21초 중국어 세로 영상 해부: 대형 모델(显存·带宽·算力) 기준 GPU 10~6위 — RTX 5090, DGX Spark(GB10), RTX PRO 6000, 昇腾 910C, H100 — 의 수치·가격·화면 구성과 rea-video 분해 결과.",
 "kicker": "영상 해부 노트 · 微信视频号",
 "h1a": "게임이 아니라",
 "h1b": "대형 모델로 줄 세운",
 "h1e": "显卡 TOP 10 · 10–6위",
 "lede": "4분 21초 세로 영상 하나. 중국어 채널 治愈退休君이 대형 모델을 돌리는 능력(显存·带宽·算力) 기준으로 GPU 10위부터 6위까지 다섯 제품을 한 대씩 분해해서 보여준다. RTX 5090의 가격 급등, GB10의 273 GB/s, H100의 3.35 TB/s, Meta가 밝힌 16,000+ 장의 H100 — 수치와 출처는 모두 영상 화면과 아웃트로 목록에 적힌 그대로다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "微信视频号 · 治愈退休君 · GPU TOP 10 上편 (10–6위)",
 "toc_title": "목차",
 "toc": [["s1", "한눈에"], ["s2", "순위 기준"], ["s3", "10~6위 5개 제품"], ["s4", "대역폭과 가격"], ["s5", "화면 구성"], ["s6", "한계"], ["s7", "스펙 · 분해"], ["s8", "출처"]],
 "s1": {"h": "한눈에",
   "p": "어두운 무대에 금색으로 빛나는 3D 분해도, 상단 왼쪽의 '第 N 名 + 제품명', 하단 큰 자막, 그리고 수치 카드가 반복되는 4분 21초 영상이다. 중국어로 '一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十'이라고 말하면서, 이번 편에서 10위부터 6위까지 소개하고 1~5위는 다음 편 예고로 남긴다.",
   "k": [["4:21", "영상 길이 · 720×1280 24fps"], ["10→6위", "이번 편 순위 · 5개 제품"], ["1.8 TB/s", "RTX 5090 메모리 대역폭"], ["16,000+", "H100 — Meta Llama 3.1 학습 규모"]],
   "note": "수치는 영상 화면·아웃트로 출처 목록과 ffprobe·rea-video 측정값 기준입니다.",
   "cover": ["f01.jpg", "00:04", "오프닝 — RTX 5090과 5개월 가격 추이 카드(¥50,000)"]},
 "s2": {"h": "순위 기준",
   "p": "영상은 스스로 '기관 순위가 아니라 내 방식(我自己的排法 · 不是机构榜单)'이라고 밝힌다. 기준은 세 가지다. ① 显存多大 — 700억 파라미터 모델이 양자화 후 약 70 GB를 차지하니, 그걸 담을 수 있는가. ② 显存多快 — 초당 데이터 이동량이 답변 생성 속도(吐字快不快)를 좌우한다. ③ 算力 — 모델 학습과 동시 사용자 처리를 받치는다.",
   "ul": [
     "01 显存多大 — '700 亿参数 ≈ 70 GB（压缩后）'를 담을 수 있는가",
     "02 显存多快 — '每秒搬多少数据 → 吐字快不快'",
     "03 算力 — '训练模型、同时接很多人'"],
   "p2": "시장도 둘로 나눈다. '个人能买的卡(개인이 살 수 있는 카드)'와 '机房里的卡(서버룸의 카드)'를 같은 축에서 비교한다. 설명란에도 '排名看的不是打游戏，是显存、带宽和能不能多卡连起来'라고 못박아 게임 성능 기준이 아님을 강조한다.",
   "gallery": [
     ["f03.jpg", "00:34", "기준 설명 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "기준 세 가지 완성 + 个人能买的卡 / 机房里的卡"]]},
 "s3": {"h": "10~6위 5개 제품",
   "p": "각 제품은 제조사·한 줄 성격이 적힌 헤더, 금색 분해도와 01/02 라벨, 하단 자막, 그리고 수치 카드의 같은 템플릿으로 차례로 소개된다.",
   "th": ["순위", "제품", "제조사 · 한 줄 소개", "화면에 나온 수치와 문구"],
   "tr": [
     ["10", "RTX 5090", "엔비디아 · 개인용 그래픽카드", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000 (5개월, 快科技 2026-12-08) · 还经常买不到"],
     ["9", "DGX Spark (GB10)", "엔비디아 · 안의 칩 이름이 GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "엔비디아 · 5090과 같은 칩", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026년 8월 공식가 $16,000 (Wccftech 2026-08-12)"],
     ["7", "昇腾 910C", "화웨이 · 서버에 들어가는 가속 모듈", "01 芯片 × 2 — 두 칩을 한 패키지에 · 买不到英伟达高端卡的公司常用 · 가격 华为未公开"],
     ["6", "H100", "엔비디아 · 데이터센터 카드", "带宽 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta Llama 3.1 최대 모델 16,000+ 张 H100 · 上一代 · 租卡平台上最常见 · 新卡 $25k–31k (IntuitionLabs 2026-12-03)"],
   ],
   "note": "영상 속 중국어 인용은 화면 자막·카드 그대로 옮겼습니다. 가격·수치의 출처 날짜는 카드에 표기된 값입니다.",
   "strip": [
     ["f05.jpg", "01:00", "10위 RTX 5090 — 분해도와 32 GB / 1.8 TB 라벨"],
     ["f07.jpg", "01:40", "9위 DGX Spark — 128 GB CPU/GPU 공용"],
     ["f09.jpg", "02:20", "8위 RTX PRO 6000 — 5090과 같은 칩"],
     ["f11.jpg", "02:58", "7위 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "6위 H100 — Meta 16,000+ 张"]]},
 "s4": {"h": "대역폭과 가격",
   "p": "영상이 반복해서 강조하는 축은 '초당 데이터 이동량(显存多快)'이다. 같은 화면에서 DGX Spark 273 GB/s, RTX 5090 1.8 TB/s, H100 3.35 TB/s를 나란히 보여주고, H100은 '上一代 · 租卡平台上最常见'이라고 덧붙인다.",
   "chart": "bandwidth",
   "rows": [
     ["RTX 5090", "国内非官方渠道报价 ¥50,000 · 5개월 사이 2만→5만 위안 (快科技 2026-12-08)"],
     ["RTX PRO 6000", "首发价 ≈$8,000 → 2026년 8월 공식가 $16,000 (Wccftech 2026-08-12)"],
     ["H100", "新卡 第三方报价 $25k–31k (IntuitionLabs 2026-12-03)"],
     ["昇腾 910C", "华为未公开 (영상 카드 표기)"],
   ],
   "note": "가격은 영상이 인용한 시점·경로별 값이며, 서로 다른 출처이므로 단순 비교표로 읽지 않는 편이 좋습니다."},
 "s5": {"h": "화면 구성",
   "p": "거의 검은 배경 위에 금색·구리색 금속 질감의 3D 부품 분해도를 띄운다. 부품은 유리 패널처럼 위아래로 떠 있고, 핵심 부품에 01/02 번호 라벨과 리더 라인이 붙는다. 상단 왼쪽에 순위·제품명·한 줄 설명, 하단 중앙에 큰 중국어 자막, 사이사이 수치 카드(가격·밴드위스 비교·큰 숫자)가 등장한다.",
   "ul": [
     "오프닝 — RTX 5090 렌더 + '国内非官方渠道报价 · 5个月 ¥50,000' 카드와 상승 곡선",
     "기준 설명 — 3개 항목 카드(显存多大·显存多快·算力)와 个人能买的卡 / 机房里的卡 두 갈래",
     "제품 소개 — 금색 분해도 + 01/02 라벨·리더 라인 + 상단 '第 N 名' 헤더",
     "수치 카드 — 273 GB vs 1.8 TB 막대 비교, $8,000→$16,000, 3.35 TB vs 1.8 TB, 16,000+ 张, $25k–31k",
     "아웃트로 — 前五名 5→1 물음표 티저, 이어서 显卡 TOP 10 · 上集 과 资料来源 목록"],
   "p2": "rea-video는 12개 샷(평균 21.8초)으로 잘랐고 대부분 정지 카메라 + 디졸브 전환이다. 카메라는 거의 고정이고, 움직임은 분해 애니메이션·금속 하이라이트·카드 등장이 만든다. 제작자는 아웃트로에 '画面里的显卡是 AI 生成的示意图，不是实拍'이라고 적어, 화면 속 제품 그래픽이 AI 생성 모식도임을 직접 밝힌다.",
   "strip": [
     ["f08.jpg", "02:00", "9위 DGX Spark — 273 GB vs 1.8 TB 비교 카드"],
     ["f10.jpg", "02:40", "8위 RTX PRO 6000 — $8,000 → $16,000 카드"],
     ["f14.jpg", "03:58", "前五名 티저 — 5→1 물음표"],
     ["f15.jpg", "04:16", "아웃트로 — 资料来源 목록과 AI 생성 모식도 고지"]]},
 "s6": {"h": "한계",
   "p": "이 영상은 기관 벤치마크가 아니라 개인 채널의 자체 순위다. 영상 스스로 그 점을 밝히고, 그래픽도 AI 생성 모식도라고 적는다.",
   "ul": [
     "자체 순위 — 아웃트로에 '排名是我自己的排法，不是机构榜单'",
     "AI 생성 모식도 — '画面里的显卡是 AI 生成的示意图，不是实拍'",
     "가격 시점·경로 혼재 — 国内非官方渠道报价, 官方挂牌, 第三方报价가 섞여 있고 카드마다 수집 날짜가 다름",
     "공개 자료 의존 — 昇腾 910C는 '按公开资料' 언급, 가격은 华为未公开",
     "시리즈 상편 — 1~5위는 '下集揭晓前五' 예고만 있고 이번 편에 없음",
     "자동 분석의 한계 — rea-video 제작 방식 비율은 픽셀 통계 기반 추정(VLM 미사용, confidence 0.76)이라 제작자가 밝힌 'AI 생성 모식도' 설명과 분류 체계가 다름"],
   },
 "s7": {"h": "스펙 · 분해",
   "rows": [
     ["길이", "261.4초 (4:21)"],
     ["해상도 · fps", "720×1280 (9:16) · 24fps"],
     ["코덱 · 비트레이트", "H.264 약 210 kbps + AAC 약 59 kbps 스테레오 48 kHz"],
     ["파일 크기", "8.9 MB (8,909,582 bytes)"],
     ["공개", "2026-12-15 09:41 · 微信视频号 · 治愈退休君"],
     ["자막", "화면 내장 중국어 자막 (별도 자막 트랙 없음)"],
     ["원본 링크", "weixin.qq.com/sph/A7OK0neKUF"],
     ["해석기 표기", "'1080p'(공유링크 해석기 라벨) — 실제 파일은 720×1280"],
   ],
   "p2": "rea-video decompose(--no-stems --no-asr --no-ocr --no-packaging): 12개 샷(평균 21.8초), 제작 혼합 — 코드/템플릿 렌더 97%(11샷, 252.4초) + 3D 렌더 3%(1샷, 9.0초), confidence 0.761. 음성 57%(여성 성향 약 267 Hz), 음악 있음 약 132.5 BPM, 효과음 후보 34개(미확정).",
   "chart": "mix",
   "th2": ["#", "구간", "길이", "추정 (confidence)"],
   "tr2": [
     ["01", "00:00–00:09", "9.0s", "3D 렌더 57% (낮음)"],
     ["02", "00:09–01:24", "75.2s", "코드 렌더 82%"],
     ["03", "01:24–01:28", "4.0s", "코드 렌더 80%"],
     ["04", "01:28–02:10", "42.0s", "코드 렌더 73%"],
     ["05", "02:10–02:46", "36.0s", "코드 렌더 89%"],
     ["06", "02:46–02:55", "9.3s", "코드 렌더 50% (낮음)"],
     ["07", "02:55–03:14", "18.8s", "코드 렌더 76%"],
     ["08", "03:14–03:22", "8.3s", "코드 렌더 66%"],
     ["09", "03:22–03:52", "29.7s", "코드 렌더 68%"],
     ["10", "03:52–04:08", "16.0s", "코드 렌더 79%"],
     ["11", "04:08–04:15", "6.9s", "코드 렌더 85%"],
     ["12", "04:15–04:21", "6.2s", "코드 렌더 63%"],
   ]},
 "s8": {"h": "출처",
   "p": "영상과 그래픽의 권리는 채널 治愈退休君에게 있다. 이 페이지는 수치와 화면을 인용한 해부 노트이며 원본 mp4를 호스팅하지 않는다. 권리자 요청 시 내린다.",
   "p2": "분석: 视频号 공유 링크 해석(공개 API) · ffprobe · rea-video decompose · 영상 화면과 아웃트로 출처 목록.",
   "links": [["원본 영상 (微信视频号)", VIDEO]],
   "ul_title": "영상 아웃트로에 적힌 资料出处",
   "ul": [
     "英伟达官网 (RTX 5090、DGX Spark)",
     "快科技 2026-12-07、12-08 (新浪科技转载)",
     "Hardware Busters 2026-10-02",
     "Wccftech 2026-08-12",
     "新浪财经 2026-04-09 · 华为云 · Tom's Hardware",
     "Meta 官方博客 · IntuitionLabs 2026-12-03",
     "Tom's Hardware 2026-08-21 · Thunder Compute 2026-12",
   ]},
 "footer": ["원본: 治愈退休君 · 微信视频号, 2026-12-15", "분석: ffmpeg · rea-video"],
 "srcnote": "원본 영상과 화면의 권리는 채널 治愈退休君에게 있습니다. 인용 목적의 해부 노트이며 원본 mp4는 배포하지 않습니다.",
},
"en": {
 "title": "GPU ranking TOP 10, part 1 — 10th to 6th by running large models (WeChat Channels teardown)",
 "desc": "Teardown of 治愈退休君's 4:21 vertical Chinese video: GPUs ranked 10th to 6th for running large models — RTX 5090, DGX Spark (GB10), RTX PRO 6000, Ascend 910C, H100 — with on-screen figures, prices, layout notes and rea-video decomposition.",
 "kicker": "VIDEO TEARDOWN · WECHAT CHANNELS",
 "h1a": "Not gaming —",
 "h1b": "ranked for large models",
 "h1e": "GPU TOP 10 · 10th–6th",
 "lede": "One 4:21 vertical video. Chinese-language channel 治愈退休君 ranks GPUs 10th to 6th by their ability to run large models (VRAM, bandwidth, compute), taking each product apart on screen. The RTX 5090 price surge, GB10's 273 GB/s, H100's 3.35 TB/s, Meta's 16,000+ H100s — every number and credit comes straight from the on-screen cards and the outro source list.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "WeChat Channels · 治愈退休君 · GPU TOP 10 part 1 (10th–6th)",
 "toc_title": "Contents",
 "toc": [["s1", "At a glance"], ["s2", "Ranking criteria"], ["s3", "Products 10th–6th"], ["s4", "Bandwidth and price"], ["s5", "Screen layout"], ["s6", "Caveats"], ["s7", "Specs · decomposition"], ["s8", "Source"]],
 "s1": {"h": "At a glance",
   "p": "A 4:21 vertical video built from repeating parts: a gold-lit 3D exploded hardware render on a near-black stage, '第 N 名 + product name' top-left, large Chinese captions at the bottom, and numeric cards in between. Its lead line is '一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十' — this episode covers 10th through 6th and leaves 1st–5th as a teaser for the next one.",
   "k": [["4:21", "running time · 720×1280 24 fps"], ["10→6", "ranks covered · 5 products"], ["1.8 TB/s", "RTX 5090 memory bandwidth"], ["16,000+", "H100 GPUs — Meta's Llama 3.1 training run"]],
   "note": "Figures come from the on-screen cards, the outro source list, ffprobe and rea-video measurements.",
   "cover": ["f01.jpg", "00:04", "Opening — RTX 5090 and the five-month price chart (¥50,000)"]},
 "s2": {"h": "Ranking criteria",
   "p": "The video states outright that this is 'not an agency list, my own ranking' (我自己的排法 · 不是机构榜单). Three axes: 01 how much VRAM (显存多大) — enough to hold a 70B-parameter model at roughly 70 GB after compression; 02 how fast the VRAM moves data (显存多快) — bytes per second drive tokens per second (吐字快不快); 03 compute (算力) — for training and serving many users at once.",
   "ul": [
     "01 显存多大 — '700 亿参数 ≈ 70 GB（压缩后）'",
     "02 显存多快 — '每秒搬多少数据 → 吐字快不快'",
     "03 算力 — '训练模型、同时接很多人'"],
   "p2": "It also splits the market in two — cards an individual can buy (个人能买的卡) versus cards in a machine room (机房里的卡) — and compares both on the same axes. The description adds '排名看的不是打游戏，是显存、带宽和能不能多卡连起来': not a gaming ranking.",
   "gallery": [
     ["f03.jpg", "00:34", "Criteria — 01 VRAM size / 02 VRAM speed"],
     ["f04.jpg", "00:50", "All three criteria plus the two market groups"]]},
 "s3": {"h": "Products 10th–6th",
   "p": "Each product uses the same template: a header with maker and one-line descriptor, a gold exploded render with 01/02 callouts, bottom captions, and numeric cards.",
   "th": ["Rank", "Product", "Maker · one-line description", "Figures and lines shown on screen"],
   "tr": [
     ["10", "RTX 5090", "NVIDIA · consumer graphics card", "VRAM 32 GB · 1.8 TB/s · domestic unofficial-channel quote ¥50,000 over 5 months (快科技 2026-12-08) · '还经常买不到'"],
     ["9", "DGX Spark (GB10)", "NVIDIA · the chip inside is called GB10", "Memory 128 GB shared by CPU/GPU · 273 GB/s vs RTX 5090 1.8 TB/s · '适合 试模型 / 不适合 很多人一起用' · '装得下，但吐字慢'"],
     ["8", "RTX PRO 6000", "NVIDIA · same chip as the 5090", "'电路板正反两面都贴满了' · launch ≈$8,000 → August 2026 list $16,000 (Wccftech 2026-08-12)"],
     ["7", "Ascend 910C (昇腾 910C)", "Huawei · server accelerator module", "01 chip × 2 — two dies in one package · '买不到英伟达高端卡的公司常用' · price 华为未公开"],
     ["6", "H100", "NVIDIA · data-centre card", "3.35 TB/s vs RTX 5090 1.8 TB/s · Meta trained its largest Llama 3.1 on 16,000+ H100s · '上一代 · 租卡平台上最常见' · new card $25k–31k (IntuitionLabs 2026-12-03)"],
   ],
   "note": "Chinese lines are quoted as they appear on the cards and captions; source dates are the ones printed on each card.",
   "strip": [
     ["f05.jpg", "01:00", "10th RTX 5090 — exploded view, 32 GB / 1.8 TB labels"],
     ["f07.jpg", "01:40", "9th DGX Spark — 128 GB shared by CPU and GPU"],
     ["f09.jpg", "02:20", "8th RTX PRO 6000 — same chip as the 5090"],
     ["f11.jpg", "02:58", "7th Ascend 910C — two dies in one package"],
     ["f13.jpg", "03:35", "6th H100 — Meta, 16,000+ units"]]},
 "s4": {"h": "Bandwidth and price",
   "p": "The axis the video keeps returning to is bytes per second (显存多快). One card puts DGX Spark 273 GB/s, RTX 5090 1.8 TB/s and H100 3.35 TB/s side by side, noting the H100 is '上一代 · 租卡平台上最常见' (previous generation, most common on rental platforms).",
   "chart": "bandwidth",
   "rows": [
     ["RTX 5090", "Domestic unofficial-channel quote ¥50,000 — ¥20,000 to ¥50,000 in five months (快科技 2026-12-08)"],
     ["RTX PRO 6000", "Launch ≈$8,000 → official listing $16,000 in August 2026 (Wccftech 2026-08-12)"],
     ["H100", "New card, third-party quote $25k–31k (IntuitionLabs 2026-12-03)"],
     ["Ascend 910C", "华为未公开 — Huawei has not published a price (on-screen card)"],
   ],
   "note": "Prices come from different sources and dates; treat the list as quotes from the video, not a single comparison table."},
 "s5": {"h": "Screen layout",
   "p": "A gold and copper-toned 3D exploded render floats over a near-black stage, parts separated vertically like glass plates, with 01/02 callout labels and leader lines on key components. Top-left carries the rank, product name and one-line descriptor; large Chinese captions sit bottom centre; numeric cards appear in between.",
   "ul": [
     "Opening — RTX 5090 render plus '国内非官方渠道报价 · 5个月 ¥50,000' card with a rise curve",
     "Criteria — three item cards (显存多大 · 显存多快 · 算力) and the two market groups",
     "Product shot — gold exploded render with 01/02 labels, leader lines and the 第 N 名 header",
     "Numeric cards — 273 GB vs 1.8 TB bar chart, $8,000→$16,000, 3.35 TB vs 1.8 TB, 16,000+ units, $25k–31k",
     "Outro — 前五名 5→1 question-mark teaser, then 显卡 TOP 10 · 上集 and the source list"],
   "p2": "rea-video cuts the video into 12 shots (21.8 s average), mostly static camera with dissolves. The motion comes from the exploded-view animation, metallic highlights and cards appearing. In the outro the creator states '画面里的显卡是 AI 生成的示意图，不是实拍' — the hardware graphics are AI-generated illustrations, not photographs.",
   "strip": [
     ["f08.jpg", "02:00", "9th DGX Spark — 273 GB vs 1.8 TB card"],
     ["f10.jpg", "02:40", "8th RTX PRO 6000 — $8,000 → $16,000 card"],
     ["f14.jpg", "03:58", "Top-five teaser — 5 to 1 with question marks"],
     ["f15.jpg", "04:16", "Outro — source list and the AI-illustration disclaimer"]]},
 "s6": {"h": "Caveats",
   "p": "This is a personal ranking, not an institutional benchmark; the video says so itself and also notes the hardware graphics are AI-generated illustrations.",
   "ul": [
     "Self-declared ranking — outro: '排名是我自己的排法，不是机构榜单'",
     "AI illustrations — '画面里的显卡是 AI 生成的示意图，不是实拍'",
     "Mixed price contexts — domestic unofficial quote, official listing and third-party quotes sit side by side, each with its own date",
     "Public sources only — Ascend 910C is discussed '按公开资料', its price listed as 华为未公开",
     "Part 1 of a series — ranks 1–5 are only a '下集揭晓前五' teaser",
     "Automated estimate limits — rea-video's production mix is inferred from pixel statistics (no VLM, confidence 0.76); its 3D/code labels do not map one-to-one onto the creator's own 'AI illustration' statement"],
   },
 "s7": {"h": "Specs · decomposition",
   "rows": [
     ["Length", "261.4 s (4:21)"],
     ["Resolution · fps", "720×1280 (9:16) · 24 fps"],
     ["Codec · bitrate", "H.264 ~210 kbps + AAC ~59 kbps stereo 48 kHz"],
     ["File size", "8.9 MB (8,909,582 bytes)"],
     ["Published", "2026-12-15 09:41 · WeChat Channels · 治愈退休君"],
     ["Captions", "Chinese subtitles burned into the picture (no separate track)"],
     ["Source link", "weixin.qq.com/sph/A7OK0neKUF"],
     ["Resolver label", "'1080p' on the share-link resolver — the actual file is 720×1280"],
   ],
   "p2": "rea-video decompose (--no-stems --no-asr --no-ocr --no-packaging): 12 shots (21.8 s average), mixed production — code/template render 97% (11 shots, 252.4 s) + 3D render 3% (1 shot, 9.0 s), confidence 0.761. Voice 57% (female-leaning, ~267 Hz), music present at ~132.5 BPM, 34 unconfirmed SFX candidates.",
   "chart": "mix",
   "th2": ["#", "Span", "Length", "Estimate (confidence)"],
   "tr2": [
     ["01", "00:00–00:09", "9.0s", "3D render 57% (low)"],
     ["02", "00:09–01:24", "75.2s", "code render 82%"],
     ["03", "01:24–01:28", "4.0s", "code render 80%"],
     ["04", "01:28–02:10", "42.0s", "code render 73%"],
     ["05", "02:10–02:46", "36.0s", "code render 89%"],
     ["06", "02:46–02:55", "9.3s", "code render 50% (low)"],
     ["07", "02:55–03:14", "18.8s", "code render 76%"],
     ["08", "03:14–03:22", "8.3s", "code render 66%"],
     ["09", "03:22–03:52", "29.7s", "code render 68%"],
     ["10", "03:52–04:08", "16.0s", "code render 79%"],
     ["11", "04:08–04:15", "6.9s", "code render 85%"],
     ["12", "04:15–04:21", "6.2s", "code render 63%"],
   ]},
 "s8": {"h": "Source",
   "p": "Rights in the video and its graphics belong to 治愈退休君. This page is a teardown quoting figures and frames and so does not host the mp4. It will be removed on request.",
   "p2": "Analysis: WeChat Channels share-link resolver (public API) · ffprobe · rea-video decompose · on-screen cards and the outro source list.",
   "links": [["Original video (WeChat Channels)", VIDEO]],
   "ul_title": "资料出处 listed in the video's outro",
   "ul": [
     "英伟达官网 (RTX 5090、DGX Spark)",
     "快科技 2026-12-07、12-08 (via 新浪科技)",
     "Hardware Busters 2026-10-02",
     "Wccftech 2026-08-12",
     "新浪财经 2026-04-09 · 华为云 · Tom's Hardware",
     "Meta 官方博客 · IntuitionLabs 2026-12-03",
     "Tom's Hardware 2026-08-21 · Thunder Compute 2026-12",
   ]},
 "footer": ["Source: 治愈退休君 · WeChat Channels, 2026-12-15", "Analysis: ffmpeg · rea-video"],
 "srcnote": "Rights in the video and frames belong to the channel 治愈退休君. This teardown quotes them and does not host the mp4.",
},
"zh": {
 "title": "显卡 TOP 10 · 上集 — 按跑大模型能力排的第 10～6 名（视频号拆解）",
 "desc": "治愈退休君 4 分 21 秒竖屏视频拆解：按跑大模型能力（显存·带宽·算力）排出的第 10～6 名 — RTX 5090、DGX Spark（GB10）、RTX PRO 6000、昇腾 910C、H100 — 含画面数字、价格、版式与 rea-video 分解结果。",
 "kicker": "视频拆解 · 微信视频号",
 "h1a": "不看游戏，",
 "h1b": "按跑大模型的能力排",
 "h1e": "显卡 TOP 10 · 10～6 名",
 "lede": "一段 4 分 21 秒的竖屏视频。中文频道「治愈退休君」按跑大模型的能力（显存、带宽、算力）把显卡排到第 10 位，本集一路拆到第 6 位。RTX 5090 五个从 2 万涨到 5 万、GB10 的 273 GB/s、H100 的 3.35 TB/s、Meta 公布的 16,000+ 张 H100——数字和出处都照画面卡片与片尾来源列表原样整理。",
 "meta": {"src": "原视频", "pub": "发布", "sub": "对象"},
 "subjects": "微信视频号 · 治愈退休君 · 显卡 TOP 10 上集（10～6 名）",
 "toc_title": "目录",
 "toc": [["s1", "概览"], ["s2", "排名标准"], ["s3", "10～6 名五款产品"], ["s4", "带宽与价格"], ["s5", "画面构成"], ["s6", "局限"], ["s7", "规格 · 分解"], ["s8", "来源"]],
 "s1": {"h": "概览",
   "p": "黑底舞台、金色发光的 3D 分解图、左上角「第 N 名 + 产品名」、底部大号中文字幕、中间穿插数字卡片——整支 4 分 21 秒的视频重复这套结构。开头一句「一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十」，本集讲到第 10～6 名，前五名留到下集预告。",
   "k": [["4:21", "视频长度 · 720×1280 24fps"], ["10→6", "本集名次 · 5 款产品"], ["1.8 TB/s", "RTX 5090 显存带宽"], ["16,000+", "H100 — Meta Llama 3.1 训练规模"]],
   "note": "数字来自画面卡片、片尾来源列表、ffprobe 与 rea-video 测量。",
   "cover": ["f01.jpg", "00:04", "开场 — RTX 5090 与五个月价格走势卡（¥50,000）"]},
 "s2": {"h": "排名标准",
   "p": "视频自己说明「我自己的排法 · 不是机构榜单」。看三样：01 显存多大——700 亿参数模型压缩后约 70 GB，装不装得下；02 显存多快——每秒搬多少数据，决定吐字快不快；03 算力——训练模型、同时接很多人。",
   "ul": [
     "01 显存多大 — 「700 亿参数 ≈ 70 GB（压缩后）」",
     "02 显存多快 — 「每秒搬多少数据 → 吐字快不快」",
     "03 算力 — 「训练模型、同时接很多人」"],
   "p2": "市场也分两拨：「个人能买的卡」和「机房里的卡」，放在同一组轴上比较。简介里还强调「排名看的不是打游戏，是显存、带宽和能不能多卡连起来」。",
   "gallery": [
     ["f03.jpg", "00:34", "标准说明 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "三条标准齐全 + 个人能买的卡 / 机房里的卡"]]},
 "s3": {"h": "10～6 名五款产品",
   "p": "每款产品沿用同一模板：厂商与一句话定位的标题、金色分解图加 01/02 标注、底部字幕，以及穿插的数字卡片。",
   "th": ["名次", "产品", "厂商 · 一句话定位", "画面上的数字与文案"],
   "tr": [
     ["10", "RTX 5090", "英伟达 · 个人用显卡", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000（5 个月，快科技 2026-12-08）· 还经常买不到"],
     ["9", "DGX Spark (GB10)", "英伟达 · 里面的芯片叫 GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "英伟达 · 和 5090 同一颗芯片", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026 年 8 月官方挂牌 $16,000（Wccftech 2026-08-12）"],
     ["7", "昇腾 910C", "华为 · 装在服务器里的加速模组", "01 芯片 × 2，两颗封在一起 · 买不到英伟达高端卡的公司常用 · 价格 华为未公开"],
     ["6", "H100", "英伟达 · 数据中心卡", "带宽 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta 训练 Llama 3.1 最大的模型 16,000+ 张 H100 · 上一代 · 租卡平台上最常见 · 新卡 $25k–31k（IntuitionLabs 2026-12-03）"],
   ],
   "note": "中文引文照画面卡片与字幕原样转录；价格与数字的出处日期均取自对应卡片。",
   "strip": [
     ["f05.jpg", "01:00", "第 10 名 RTX 5090 — 分解图与 32 GB / 1.8 TB 标注"],
     ["f07.jpg", "01:40", "第 9 名 DGX Spark — 128 GB CPU/GPU 共用"],
     ["f09.jpg", "02:20", "第 8 名 RTX PRO 6000 — 和 5090 同一颗芯片"],
     ["f11.jpg", "02:58", "第 7 名 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "第 6 名 H100 — Meta 16,000+ 张"]]},
 "s4": {"h": "带宽与价格",
   "p": "视频反复强调的一根轴是「显存多快」。同一张卡片把 DGX Spark 273 GB/s、RTX 5090 1.8 TB/s、H100 3.35 TB/s 并排，并补充 H100 是「上一代 · 租卡平台上最常见」。",
   "chart": "bandwidth",
   "rows": [
     ["RTX 5090", "国内非官方渠道报价 ¥50,000 · 5 个月从 2 万涨到 5 万（快科技 2026-12-08）"],
     ["RTX PRO 6000", "首发价 ≈$8,000 → 2026 年 8 月官方挂牌 $16,000（Wccftech 2026-08-12）"],
     ["H100", "一张新卡（第三方报价）$25k–31k（IntuitionLabs 2026-12-03）"],
     ["昇腾 910C", "华为未公开（画面卡片原文）"],
   ],
   "note": "价格来自不同时间、不同渠道，读作视频引用的报价而不是同一张对比表。"},
 "s5": {"h": "画面构成",
   "p": "近乎全黑的舞台上悬浮着金色、铜色金属质感的 3D 分解图，零件像玻璃板一样上下分开，关键部件带 01/02 编号与引线。左上角是名次、产品名和一句话定位，底部中央是大号中文字幕，其间插入数字卡片。",
   "ul": [
     "开场 — RTX 5090 渲染 + 「国内非官方渠道报价 · 5 个月 ¥50,000」上升曲线卡",
     "标准说明 — 三张条目卡（显存多大 · 显存多快 · 算力）与个人/机房两组",
     "产品段 — 金色分解图 + 01/02 标注与引线 + 左上「第 N 名」标题",
     "数字卡 — 273 GB vs 1.8 TB 条形对比、$8,000→$16,000、3.35 TB vs 1.8 TB、16,000+ 张、$25k–31k",
     "片尾 — 前五名 5→1 问号预告，接着是 显卡 TOP 10 · 上集 与 资料出处 列表"],
   "p2": "rea-video 切成 12 个镜头（平均 21.8 秒），多为固定机位加叠化转场；画面动态来自分解动画、金属高光与卡片出现。创作者在片尾明确写着「画面里的显卡是 AI 生成的示意图，不是实拍」。",
   "strip": [
     ["f08.jpg", "02:00", "第 9 名 DGX Spark — 273 GB vs 1.8 TB 对比卡"],
     ["f10.jpg", "02:40", "第 8 名 RTX PRO 6000 — $8,000 → $16,000 卡片"],
     ["f14.jpg", "03:58", "前五名预告 — 5→1 问号"],
     ["f15.jpg", "04:16", "片尾 — 资料出处列表与 AI 示意图声明"]]},
 "s6": {"h": "局限",
   "p": "这不是机构基准，而是个人频道的自排序；视频自己声明了这一点，也注明画面里的显卡是 AI 生成的示意图。",
   "ul": [
     "个人排序 — 片尾写「排名是我自己的排法，不是机构榜单」",
     "AI 示意图 — 「画面里的显卡是 AI 生成的示意图，不是实拍」",
     "价格口径混杂 — 国内非官方渠道报价、官方挂牌、第三方报价并列，日期各不相同",
     "依赖公开资料 — 昇腾 910C「按公开资料」讨论，价格标为 华为未公开",
     "系列上集 — 第 1～5 名只有「下集揭晓前五」的预告",
     "自动分析的边界 — rea-video 的制作方式比例基于像素统计（未用 VLM，confidence 0.76），其「3D/代码」标签与创作者自述的「AI 示意图」不是同一套口径"],
   },
 "s7": {"h": "规格 · 分解",
   "rows": [
     ["长度", "261.4 秒（4:21）"],
     ["分辨率 · fps", "720×1280（9:16）· 24fps"],
     ["编码 · 码率", "H.264 约 210 kbps + AAC 约 59 kbps 立体声 48 kHz"],
     ["文件大小", "8.9 MB（8,909,582 字节）"],
     ["发布", "2026-12-15 09:41 · 微信视频号 · 治愈退休君"],
     ["字幕", "画面内嵌中文字幕（无独立字幕轨）"],
     ["原始链接", "weixin.qq.com/sph/A7OK0neKUF"],
     ["解析器标注", "「1080p」（分享链接解析器标签）— 实际文件为 720×1280"],
   ],
   "p2": "rea-video decompose（--no-stems --no-asr --no-ocr --no-packaging）：12 个镜头（平均 21.8 秒），混合制作 — 代码/模板渲染 97%（11 镜，252.4 秒）+ 3D 渲染 3%（1 镜，9.0 秒），confidence 0.761。人声占 57%（偏女声，约 267 Hz），有音乐，约 132.5 BPM，未确认音效候选 34 个。",
   "chart": "mix",
   "th2": ["#", "区间", "长度", "推测（confidence）"],
   "tr2": [
     ["01", "00:00–00:09", "9.0s", "3D 渲染 57%（低）"],
     ["02", "00:09–01:24", "75.2s", "代码渲染 82%"],
     ["03", "01:24–01:28", "4.0s", "代码渲染 80%"],
     ["04", "01:28–02:10", "42.0s", "代码渲染 73%"],
     ["05", "02:10–02:46", "36.0s", "代码渲染 89%"],
     ["06", "02:46–02:55", "9.3s", "代码渲染 50%（低）"],
     ["07", "02:55–03:14", "18.8s", "代码渲染 76%"],
     ["08", "03:14–03:22", "8.3s", "代码渲染 66%"],
     ["09", "03:22–03:52", "29.7s", "代码渲染 68%"],
     ["10", "03:52–04:08", "16.0s", "代码渲染 79%"],
     ["11", "04:08–04:15", "6.9s", "代码渲染 85%"],
     ["12", "04:15–04:21", "6.2s", "代码渲染 63%"],
   ]},
 "s8": {"h": "来源",
   "p": "视频与画面的权利归频道 治愈退休君所有。本页是引用数字与画面的拆解笔记，不托管原 mp4。权利方要求即下架。",
   "p2": "分析工具：视频号分享链接解析（公开 API）· ffprobe · rea-video decompose · 画面卡片与片尾来源列表。",
   "links": [["原视频（微信视频号）", VIDEO]],
   "ul_title": "片尾列出的 资料出处",
   "ul": [
     "英伟达官网 (RTX 5090、DGX Spark)",
     "快科技 2026-12-07、12-08（新浪科技转载）",
     "Hardware Busters 2026-10-02",
     "Wccftech 2026-08-12",
     "新浪财经 2026-04-09 · 华为云 · Tom's Hardware",
     "Meta 官方博客 · IntuitionLabs 2026-12-03",
     "Tom's Hardware 2026-08-21 · Thunder Compute 2026-12",
   ]},
 "footer": ["原视频：治愈退休君 · 微信视频号, 2026-12-15", "分析：ffmpeg · rea-video"],
 "srcnote": "原视频与画面的权利归频道 治愈退休君所有。本页为引用性拆解笔记，不托管原 mp4。",
},
"ja": {
 "title": "GPU ランキング TOP 10 · 上編 — 大規模モデル基準で 10〜6 位（WeChat 動画の解剖）",
 "desc": "治愈退休君の 4 分 21 秒縦型動画の解剖：大規模モデル（VRAM・帯域・演算）で並べた GPU 10〜6 位 — RTX 5090、DGX Spark（GB10）、RTX PRO 6000、昇腾 910C、H100 — 画面の数値・価格・構成と rea-video の分解結果。",
 "kicker": "動画解剖ノート · WeChat 動画",
 "h1a": "ゲームではなく、",
 "h1b": "大規模モデルで並べた",
 "h1e": "GPU TOP 10 · 10〜6 位",
 "lede": "4 分 21 秒の縦型動画。中国語チャンネル「治愈退休君」が大規模モデルを動かす力（VRAM・帯域・演算）で GPU を 10 位から並べ、今回は 6 位までを 1 製品ずつ分解して見せる。RTX 5090 の価格高騰、GB10 の 273 GB/s、H100 の 3.35 TB/s、Meta が公表した 16,000+ 枚の H100——数値と出典はすべて画面カードとエンディングの出典リストどおり。",
 "meta": {"src": "元動画", "pub": "公開", "sub": "対象"},
 "subjects": "WeChat 動画 · 治愈退休君 · GPU TOP 10 上編（10〜6 位）",
 "toc_title": "目次",
 "toc": [["s1", "概要"], ["s2", "順位の基準"], ["s3", "10〜6 位の 5 製品"], ["s4", "帯域と価格"], ["s5", "画面構成"], ["s6", "限界"], ["s7", "仕様 · 分解"], ["s8", "出典"]],
 "s1": {"h": "概要",
   "p": "黒に近い舞台に浮かぶ金色の 3D 分解図、左上の「第 N 名 + 製品名」、下部の大きな中国語字幕、そして数値カード——この 4 分 21 秒の動画は同じ型を繰り返す。冒頭は「一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十」。今回は 10〜6 位を扱い、1〜5 位は次回予告に残す。",
   "k": [["4:21", "尺 · 720×1280 24fps"], ["10→6", "今回の順位 · 5 製品"], ["1.8 TB/s", "RTX 5090 メモリ帯域"], ["16,000+", "H100 — Meta Llama 3.1 の学習規模"]],
   "note": "数値は画面カード・エンディングの出典リスト・ffprobe・rea-video の計測による。",
   "cover": ["f01.jpg", "00:04", "冒頭 — RTX 5090 と 5 か月の価格チャート（¥50,000）"]},
 "s2": {"h": "順位の基準",
   "p": "動画は「機関のランキングではなく自分なりの並べ方（我自己的排法 · 不是机构榜单）」と明言する。軸は三つ。01 显存多大 — 700 億パラメータのモデルは量子化後およそ 70 GB、それを載せられるか。02 显存多快 — 1 秒に運べるデータ量が回答生成の速さ（吐字快不快）を決める。03 算力 — 学習と同時接続を支える力。",
   "ul": [
     "01 显存多大 — 「700 亿参数 ≈ 70 GB（压缩后）」",
     "02 显存多快 — 「每秒搬多少数据 → 吐字快不快」",
     "03 算力 — 「训练模型、同时接很多人」"],
   "p2": "市場も「个人能买的卡（個人が買えるカード）」と「机房里的卡（サーバー室のカード）」の二つに分け、同じ軸で比べる。概要欄には「排名看的不是打游戏，是显存、带宽和能不能多卡连起来」とあり、ゲーム性能の順位ではないと断っている。",
   "gallery": [
     ["f03.jpg", "00:34", "基準 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "三つの基準と二つの市場区分"]]},
 "s3": {"h": "10〜6 位の 5 製品",
   "p": "各製品は同じ型で紹介される。メーカーと一行説明のヘッダー、金色の分解図と 01/02 ラベル、下部字幕、そして数値カード。",
   "th": ["順位", "製品", "メーカー · 一行説明", "画面に出た数値と文言"],
   "tr": [
     ["10", "RTX 5090", "NVIDIA · 個人向けグラフィックカード", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000（5 か月、快科技 2026-12-08）· 还经常买不到"],
     ["9", "DGX Spark (GB10)", "NVIDIA · 中のチップは GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "NVIDIA · 5090 と同じチップ", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026 年 8 月の公式価格 $16,000（Wccftech 2026-08-12）"],
     ["7", "昇腾 910C", "Huawei · サーバー用アクセラレータ", "01 芯片 × 2 — 2 ダイを 1 パッケージに · 买不到英伟达高端卡的公司常用 · 価格は 华为未公开"],
     ["6", "H100", "NVIDIA · データセンターカード", "帯域 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta が Llama 3.1 最大モデルを 16,000+ 张 H100 で学習 · 上一代 · 租卡平台上最常见 · 新カード $25k–31k（IntuitionLabs 2026-12-03）"],
   ],
   "note": "中国語の引用は画面カードと字幕の原文どおり。価格・数値の出典日付は各カードの表記。",
   "strip": [
     ["f05.jpg", "01:00", "10 位 RTX 5090 — 分解図と 32 GB / 1.8 TB"],
     ["f07.jpg", "01:40", "9 位 DGX Spark — 128 GB CPU/GPU 共用"],
     ["f09.jpg", "02:20", "8 位 RTX PRO 6000 — 5090 と同じチップ"],
     ["f11.jpg", "02:58", "7 位 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "6 位 H100 — Meta 16,000+ 枚"]]},
 "s4": {"h": "帯域と価格",
   "p": "動画が繰り返す軸は「显存多快」— 1 秒に運べるデータ量。同じカードで DGX Spark 273 GB/s、RTX 5090 1.8 TB/s、H100 3.35 TB/s を並べ、H100 には「上一代 · 租卡平台上最常见」と添える。",
   "chart": "bandwidth",
   "rows": [
     ["RTX 5090", "国内非公式ルートの見積り ¥50,000 — 5 か月で 2 万元から 5 万元へ（快科技 2026-12-08）"],
     ["RTX PRO 6000", "発売時 ≈$8,000 → 2026 年 8 月の公式価格 $16,000（Wccftech 2026-08-12）"],
     ["H100", "新カード（第三者見積り）$25k–31k（IntuitionLabs 2026-12-03）"],
     ["昇腾 910C", "华为未公开 — 価格は Huawei が未公表（画面カード表記）"],
   ],
   "note": "価格は時点もルートも異なる発信元の引用なので、一枚の比較表ではなく引用リストとして読むのが妥当です。"},
 "s5": {"h": "画面構成",
   "p": "ほぼ黒の舞台に金色・銅色の金属質な 3D 分解図が浮かび、部品はガラス板のように上下に分かれる。主要部品には 01/02 のラベルと引き出し線。左上に順位・製品名・一行説明、下部中央に大きな中国語字幕、間に数値カードが入る。",
   "ul": [
     "冒頭 — RTX 5090 のレンダー＋「国内非官方渠道报价 · 5 个月 ¥50,000」上昇カーブのカード",
     "基準 — 3 枚の項目カード（显存多大·显存多快·算力）と個人/サーバー室の二区分",
     "製品パート — 金色の分解図＋01/02 ラベルと引き出し線＋左上「第 N 名」",
     "数値カード — 273 GB vs 1.8 TB のバー比較、$8,000→$16,000、3.35 TB vs 1.8 TB、16,000+ 枚、$25k–31k",
     "エンディング — 前五名 5→1 のクエスチョンマーク予告、続いて 显卡 TOP 10 · 上集 と 资料出处 リスト"],
   "p2": "rea-video は 12 ショット（平均 21.8 秒）に分け、多くは固定カメラ＋ディゾルブ転換。動きは分解アニメーション・金属のハイライト・カードの登場による。制作者はエンディングに「画面里的显卡是 AI 生成的示意图，不是实拍」と明記している。",
   "strip": [
     ["f08.jpg", "02:00", "9 位 DGX Spark — 273 GB vs 1.8 TB カード"],
     ["f10.jpg", "02:40", "8 位 RTX PRO 6000 — $8,000 → $16,000 カード"],
     ["f14.jpg", "03:58", "前五名の予告 — 5→1 のクエスチョンマーク"],
     ["f15.jpg", "04:16", "エンディング — 出典リストと AI 模式図の注記"]]},
 "s6": {"h": "限界",
   "p": "機関のベンチマークではなく、個人チャンネル独自の順位です。動画自身がそう明記し、グラフィックも AI 生成の模式図だと書いています。",
   "ul": [
     "独自の順位 — エンディングに「排名是我自己的排法，不是机构榜单」",
     "AI の模式図 — 「画面里的显卡是 AI 生成的示意图，不是实拍」",
     "価格の条件が混在 — 国内非公式ルート、公式価格、第三者見積りが並び、カードごとに日付も違う",
     "公開資料に依拠 — 昇腾 910C は「按公开资料」で語られ、価格は 华为未公开",
     "シリーズ上編 — 1〜5 位は「下集揭晓前五」の予告のみ",
     "自動分析の限界 — rea-video の制作手法比は画素統計ベース（VLM 未使用、confidence 0.76）で、制作者の言う「AI 模式図」とは分類の枠組みが異なる"],
   },
 "s7": {"h": "仕様 · 分解",
   "rows": [
     ["長さ", "261.4 秒（4:21）"],
     ["解像度 · fps", "720×1280（9:16）· 24fps"],
     ["コーデック · ビットレート", "H.264 約 210 kbps + AAC 約 59 kbps ステレオ 48 kHz"],
     ["ファイルサイズ", "8.9 MB（8,909,582 バイト）"],
     ["公開", "2026-12-15 09:41 · WeChat 動画 · 治愈退休君"],
     ["字幕", "画面に焼き込まれた中国語字幕（独立トラックなし）"],
     ["元リンク", "weixin.qq.com/sph/A7OK0neKUF"],
     ["リゾルバ表記", "「1080p」（共有リンク解析のラベル）— 実ファイルは 720×1280"],
   ],
   "p2": "rea-video decompose（--no-stems --no-asr --no-ocr --no-packaging）：12 ショット（平均 21.8 秒）、混合制作 — コード/テンプレート 97%（11 ショット、252.4 秒）＋3D レンダー 3%（1 ショット、9.0 秒）、confidence 0.761。音声 57%（女性寄り約 267 Hz）、音楽あり約 132.5 BPM、未確認の効果音候補 34 件。",
   "chart": "mix",
   "th2": ["#", "区間", "長さ", "推定（confidence）"],
   "tr2": [
     ["01", "00:00–00:09", "9.0s", "3D レンダー 57%（低）"],
     ["02", "00:09–01:24", "75.2s", "コード 82%"],
     ["03", "01:24–01:28", "4.0s", "コード 80%"],
     ["04", "01:28–02:10", "42.0s", "コード 73%"],
     ["05", "02:10–02:46", "36.0s", "コード 89%"],
     ["06", "02:46–02:55", "9.3s", "コード 50%（低）"],
     ["07", "02:55–03:14", "18.8s", "コード 76%"],
     ["08", "03:14–03:22", "8.3s", "コード 66%"],
     ["09", "03:22–03:52", "29.7s", "コード 68%"],
     ["10", "03:52–04:08", "16.0s", "コード 79%"],
     ["11", "04:08–04:15", "6.9s", "コード 85%"],
     ["12", "04:15–04:21", "6.2s", "コード 63%"],
   ]},
 "s8": {"h": "出典",
   "p": "動画と画面の権利はチャンネル 治愈退休君 に帰属します。本ページは数値と画面を引用した解剖ノートで、元 mp4 はホストしません。権利者の要請があれば削除します。",
   "p2": "分析：WeChat 動画の共有リンク解析（公開 API）· ffprobe · rea-video decompose · 画面カードとエンディングの出典リスト。",
   "links": [["元動画（WeChat 動画）", VIDEO]],
   "ul_title": "エンディングに記された 资料出处",
   "ul": [
     "英伟达官网 (RTX 5090、DGX Spark)",
     "快科技 2026-12-07、12-08（新浪科技転載）",
     "Hardware Busters 2026-10-02",
     "Wccftech 2026-08-12",
     "新浪财经 2026-04-09 · 华为云 · Tom's Hardware",
     "Meta 官方博客 · IntuitionLabs 2026-12-03",
     "Tom's Hardware 2026-08-21 · Thunder Compute 2026-12",
   ]},
 "footer": ["元動画：治愈退休君 · WeChat 動画, 2026-12-15", "分析：ffmpeg · rea-video"],
 "srcnote": "元動画と画面の権利はチャンネル 治愈退休君 にあります。引用目的の解剖ノートで、元 mp4 は配布しません。",
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8"]
CHART_CAPTION = {"ko": "차트", "en": "Chart", "zh": "图表", "ja": "チャート"}


def esc(s):
    return html.escape(str(s), quote=True)


def table(rows, head=None, cls=""):
    c = f' class="{cls}"' if cls else ""
    out = [f'<div class="tablewrap"><table{c}>']
    if head:
        out.append('<thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead>')
    out.append('<tbody>')
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(x)}</td>' for x in r) + '</tr>')
    out.append('</tbody></table></div>')
    return "".join(out)


def figures(items, pre, cls="vgrid"):
    out = [f'<div class="{cls}">']
    for fn, ts, cap in items:
        out.append(f'<figure><img src="{pre}assets/frames/{fn}" alt="{esc(cap)}" width="540" height="960">'
                   f'<figcaption><b>{esc(ts)}</b> {esc(cap)}</figcaption></figure>')
    out.append('</div>')
    return "".join(out)


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f6f5fa" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#0c0b14" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{BASE}{"" if lg == "ko" else lg + "/"}">')
    w.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    theme_btn = ('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
                 '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right">{theme_btn}<span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{esc(AUTHOR)}<br>微信视频号 · 2026-12-15</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026-12-15 · 4:21 · 720×1280</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{esc(t["toc_title"])}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    for i, key in enumerate(SECTIONS, 1):
        s = t[key]
        w.append(f'<section id="{key}"><h2><span class="num">{i:02d}</span>{esc(s["h"])}</h2>')
        if "p" in s:
            w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div>')
            w.append(f'<p class="small">{esc(s["note"])}</p>')
            fn, ts, cap = s["cover"]
            w.append(f'<figure class="cover-shot"><img src="{pre}assets/frames/{fn}" alt="{esc(cap)}" width="540" height="960">'
                     f'<figcaption><b>{esc(ts)}</b> {esc(cap)}</figcaption></figure>')
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "ul" in s:
            if s.get("ul_title"):
                w.append(f'<h3>{esc(s["ul_title"])}</h3>')
            w.append('<ul>' + "".join(f'<li>{esc(x)}</li>' for x in s["ul"]) + '</ul>')
        if "rows" in s:
            w.append(table(s["rows"], cls="plain"))
        if "p2" in s and s["p2"]:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "chart" in s:
            cid = s["chart"]
            w.append(f'<figure><img src="{pre}assets/svg/{lang}/{cid}.svg" alt="{esc(s["h"])}" width="1600" height="900">'
                     f'<figcaption><b>{CHART_CAPTION[lang]}</b> {esc(s["h"])}</figcaption></figure>')
        if "note" in s and key != "s1":
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "gallery" in s:
            w.append(figures(s["gallery"], pre, "vgrid"))
        if "strip" in s:
            w.append(figures(s["strip"], pre, "vstrip"))
        if "tr2" in s:
            w.append(table(s["tr2"], s["th2"]))
        if "links" in s:
            for label, url in s["links"]:
                w.append(f'<p><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></p>')
        w.append('</section>')

    w.append(f'<p class="small" style="padding-bottom:40px">{esc(t["srcnote"])}</p>')
    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{lang}";</script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('document.documentElement.style.scrollBehavior="auto";')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append("const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle(\"on\",a.getAttribute(\"href\")===\"#\"+e.target.id));}),{rootMargin:\"-15% 0px -70% 0px\"});")
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def main():
    for lang, t in T.items():
        out = ROOT if lang == "ko" else ROOT / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", out / "index.html")


if __name__ == "__main__":
    main()
