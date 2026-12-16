#!/usr/bin/env python3
"""gpu-rank-10-6-1215 — 视频号 显卡 TOP 10 上下편(1~10위) 영상 해부 사이트, 4개 언어."""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.16"
SLUG = "gpu-rank-10-6-1215"
BASE = f"https://dogebi.github.io/{SLUG}/"
VIDEO = "https://weixin.qq.com/sph/A7OK0neKUF"
VIDEO2 = "https://weixin.qq.com/sph/AHCsiZntwd"
AUTHOR = "治愈退休君"

T = {
"ko": {
 "title": "GPU 랭킹 TOP 10 · 완전판 — 대형 모델 기준 1~10위 (视频号 해부)",
 "desc": "治愈退休君 微信视频号 2부작 해부: 대형 모델(显存·带宽·算力) 기준 GPU 1~10위 — 1편 10~6위(2026-12-15) + 2편 5~1위(2026-12-16), 수치·가격·고품질 SVG 차트.",
 "kicker": "영상 해부 노트 · 微信视频号",
 "cta": "1→10위 비교 보기",
 "h1a": "게임이 아니라",
 "h1b": "대형 모델로 줄 세운",
 "h1e": "显卡 TOP 10 · 1–10위",
 "lede": "视频号 채널 治愈退休君의 2부작, 합쳐서 7분 58초. 대형 모델을 돌리는 능력(显存·带宽·算力) 기준으로 GPU 10위부터 1위까지를 한 대씩 분해한다. 1편(10~6위)은 RTX 5090에서 H100까지, 2편(5~1위)은 昇腾 950DT → H200 → AMD MI355X → B300 → Rubin 순. 최종 순위는 1 Rubin, 2 B300, 3 MI355X, 4 H200, 5 昇腾 950DT / 6 H100, 7 昇腾 910C, 8 RTX PRO 6000, 9 DGX Spark, 10 RTX 5090이다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "微信视频号 · 治愈退休君 · 显卡 TOP 10 上편(10–6위) + 下편(5–1위)",
 "toc_title": "목차",
 "toc": [["s1", "한눈에"], ["s2", "순위 기준"], ["scmp", "1→10위 비교"], ["s3", "1편 · 10~6위"], ["s3b", "2편 · 5~1위"], ["s4", "대역폭·용량·가격"], ["s5", "화면 구성"], ["s6", "한계"], ["s7", "1편 스펙·분해"], ["s7b", "2편 스펙·분해"], ["s8", "출처"]],
 "s1": {"h": "한눈에",
   "p": "어두운 무대에 금색으로 빛나는 3D 분해도, 상단 왼쪽의 '第 N 名 + 제품명', 하단 큰 자막, 그리고 숫자 카드가 반복되는 시리즈. 1편은 '一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十'으로 시작해 10~6위를, 2편은 '上期排第六的 H100…到了前五名，它连上场的资格都没有'으로 시작해 5~1위를 다룬다. 아웃트로의 '今年前五' 표: 1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT.",
   "k": [["10개", "전체 순위 1~10위 (2부작)"], ["22 TB/s", "Rubin — 5090의 12배"], ["288 GB", "Rubin · B300 · MI355X 공통 显存"], ["16,000+", "H100 — Meta Llama 3.1 학습 규모"]],
   "note": "수치는 두 영상의 화면 카드·아웃트로 출처 목록과 ffprobe·rea-video 측정값 기준입니다.",
   "cover": ["f01.jpg", "00:04", "1편 오프닝 — RTX 5090과 5개월 가격 추이 카드(¥50,000)"]},
 "s2": {"h": "순위 기준",
   "p": "영상은 스스로 '기관 순위가 아니라 내 방식(我自己的排法 · 不是机构榜单)'이라고 밝힌다. 기준은 두 편 모두 같다. ① 显存多大 — 700억 파라미터 모델이 양자화 후 약 70 GB를 차지하니, 그걸 담을 수 있는가. ② 显存多快 — 초당 데이터 이동량이 답변 생성 속도(吐字快不快)를 좌우한다. ③ 算力 — 모델 학습과 동시 사용자 처리를 받치는다.",
   "ul": [
     "01 显存多大 — '700 亿参数 ≈ 70 GB（压缩后）'를 담을 수 있는가",
     "02 显存多快 — '每秒搬多少数据 → 吐字快不快'",
     "03 算力 — '训练模型、同时接很多人'"],
   "p2": "시장은 '个人能买的卡(개인용)'와 '机房里的卡(서버룸)'로 나눠 같은 축에서 비교한다. 설명란에도 '排名看的不是打游戏，是显存、带宽和能不能多卡连起来'라고 적어 게임 성능 순위가 아님을 강조한다. 2편 아웃트로는 '排完这十张，我的感受: 1 先看显存 装不装得下 / 2 再看速度 搬得快不快 / 3 最后才是算力'로 기준을 다시 요약한다.",
   "gallery": [
     ["f03.jpg", "00:34", "1편 기준 설명 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "기준 세 가지 완성 + 个人能买的卡 / 机房里的卡"],
     ["p12.jpg", "03:32", "2편 아웃트로 — '今年前五' 표와 다음 편 예고"]]},
 "scmp": {"h": "1→10위 한눈 비교",
   "p": "두 편의 10개 제품을 1위부터 10위까지 한 줄로 세웠다. 수치는 모두 영상 카드에 적힌 값이고, 우월점과 차이·약점은 영상이 직접 띄운 비교(비교표·카드·자막)에서 읽히는 것만 적었다. 제품 이미지는 각 편 영상의 원본 해상도 스틸(2편 1080×1920, 1편 720×1280)이다.",
   "th": ["순위", "제품", "显存", "每秒 데이터", "가격", "우월점", "차이 · 약점"],
   "tr": [
     ["1", "Rubin (엔비디아)", "288 GB · HBM4", "22 TB/s (5090×12)", "비공개 · 不零售", "대역폭 1위 · 288 GB · 계약 판매로 대형 고객 확보", "소매 없음·가격 미공개 · 2026 일정(1月投产→8月출하→10月云上线)"],
     ["2", "B300 (엔비디아)", "288 GB", "8 TB/s", "≈$53,800 (≈¥37万)", "올해 가장 많이 씀 · 288 GB + 8 TB/s · 算力 1.5× (NVIDIA 공표)", "5090 약 7장 값 · 소비자용 아님"],
     ["3", "AMD MI355X", "288 GB (H200×2)", "화면 미표기", "AMD 비공개 · 云 $8.6/시간", "한 장에 288 GB · 클라우드 시간당 저렴", "소프트웨어 생태계가 약점(제작자 견해) · 칩이 한 덩어리 아님"],
     ["4", "H200 (엔비디아)", "141 GB", "화면 미표기", "$30k–40k (3자)", "H100과 같은 칩에 显存 ≈2배 · 美 수출 허가 후 字节·腾讯 ≈1만张", "이전 세대 · 3자 견적 편차 · 대역폭 카드 미표기"],
     ["5", "昇腾 950DT (화웨이)", "144 GB", "4 TB/s (H100 3.35 TB보다 빠름)", "가격 카드 없음", "H100급 이상 显存·대역폭 · HBM 자체 제조 · 1024张 超节点", "算力은 H100보다 낮음(不如 H100) · 올해 4분기 출시 예정"],
     ["6", "H100 (엔비디아)", "80 GB", "3.35 TB/s", "$25k–31k", "Meta Llama 3.1 16,000+ 张 검증 · 렌탈 플랫폼에서 가장 흔함", "上一代 — 1편 10~6위 · 대역폭은 Rubin의 1/6.5"],
     ["7", "昇腾 910C (화웨이)", "화면 미표기", "화면 미표기", "华为未公开", "芯片×2 패키지 · 엔비디아 고급 카드를 못 사는 회사들이 사용", "수치 카드 없음(공개 자료 기준) · 가격 미공개"],
     ["8", "RTX PRO 6000 (엔비디아)", "화면 미표기", "화면 미표기", "$8,000→$16,000", "5090과 같은 칩 · 양면 PCB로 확장", "같은 칩인데 가격 2배($8k→$16k)"],
     ["9", "DGX Spark · GB10 (엔비디아)", "128 GB (CPU/GPU 공유)", "273 GB/s", "—", "작은 데스크톱에 128 GB 공유 메모리", "대역폭 273 GB/s로 5090의 1/6.6 · '试模型엔 좋고 多人용은 아님'"],
     ["10", "RTX 5090 (엔비디아)", "32 GB", "1.8 TB/s", "¥50,000 (5개월 2万→5万)", "소비자용 카드 최상급 · 개인 구매 가능", "显存 32 GB로 10위 중 최소 · 5개월 2.5배 급등 · 품절 빈번"],
   ],
   "note": "우월점·약점은 영상의 비교표·자막과 카드 수치에서 정리한 것입니다. '화면 미표기'는 영상에 해당 수치 카드가 없었음을 뜻합니다.",
   "cmp": [
     ["t01.jpg", "#1", "Rubin — 288 GB HBM4 · 22 TB/s (5090×12)"],
     ["t02.jpg", "#2", "B300 — 288 GB · 8 TB/s · ≈$53,800"],
     ["t03.jpg", "#3", "AMD MI355X — 288 GB (H200×2)"],
     ["t04.jpg", "#4", "H200 — 141 GB · H100과 같은 칩"],
     ["t05.jpg", "#5", "昇腾 950DT — 144 GB · 4 TB/s"],
     ["t06.jpg", "#6", "H100 — 80 GB · 3.35 TB/s"],
     ["t07.jpg", "#7", "昇腾 910C — 芯片×2"],
     ["t08.jpg", "#8", "RTX PRO 6000 — 5090과 같은 칩"],
     ["t09.jpg", "#9", "DGX Spark (GB10) — 128 GB · 273 GB/s"],
     ["t10.jpg", "#10", "RTX 5090 — 32 GB · 1.8 TB/s"]]},
 "s3": {"h": "1편 · 10~6위 다섯 제품",
   "p": "1편(2026-12-15, 4:21, 720×1280). 각 제품은 제조사·한 줄 성격이 적힌 헤더, 금색 분해도와 01/02 라벨, 하단 자막, 그리고 수치 카드의 같은 템플릿으로 소개된다.",
   "th": ["순위", "제품", "제조사 · 한 줄 소개", "화면에 나온 수치와 문구"],
   "tr": [
     ["10", "RTX 5090", "엔비디아 · 개인용 그래픽카드", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000 (5개월, 快科技 2026-12-08) · 还经常买不到"],
     ["9", "DGX Spark (GB10)", "엔비디아 · 안의 칩 이름이 GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "엔비디아 · 5090과 같은 칩", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026년 8월 공식가 $16,000 (Wccftech 2026-08-12)"],
     ["7", "昇腾 910C", "화웨이 · 서버에 들어가는 가속 모듈", "01 芯片 × 2 — 두 칩을 한 패키지에 · 买不到英伟达高端卡的公司常用 · 가격 华为未公开"],
     ["6", "H100", "엔비디아 · 데이터센터 카드", "显存 80 GB · 带宽 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta Llama 3.1 최대 모델 16,000+ 张 H100 · 上一代 · 租卡平台上最常见 · 新卡 $25k–31k (IntuitionLabs 2026-12-03)"],
   ],
   "note": "영상 속 중국어 인용은 화면 자막·카드 그대로 옮겼습니다. 가격·수치의 출처 날짜는 카드에 표기된 값입니다.",
   "strip": [
     ["f05.jpg", "01:00", "10위 RTX 5090 — 분해도와 32 GB / 1.8 TB 라벨"],
     ["f07.jpg", "01:40", "9위 DGX Spark — 128 GB CPU/GPU 공용"],
     ["f09.jpg", "02:20", "8위 RTX PRO 6000 — 5090과 같은 칩"],
     ["f11.jpg", "02:58", "7위 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "6위 H100 — Meta 16,000+ 张"]]},
 "s3b": {"h": "2편 · 5~1위 다섯 제품",
   "p": "2편(2026-12-16, 3:37, 1080×1920). 같은 템플릿으로 5위 昇腾 950DT, 4위 H200, 3위 AMD MI355X, 2위 B300, 1위 Rubin을 차례로 다룬다. 각 제품 이미지는 영상에서 캡처한 실제 화면 스틸이며, 아래 표에는 화면에 나온 숫자만 적었다.",
   "th": ["순위", "제품", "제조사 · 한 줄 소개", "화면에 나온 수치와 문구"],
   "tr": [
     ["5", "昇腾 950DT", "화웨이 · 올해 4분기 출시 예정", "显存 144 GB (H100 80 GB) · 每秒能搬 4 TB (H100 3.35 TB) · 算力 不如 H100 · 高带宽显存(HBM) 华为自己做的 · 超节点 1024 张 950DT 连在一起"],
     ["4", "H200", "엔비디아 · H100과 같은 칩", "显存 141 GB (H100 80 GB의 약 1.8배) · 美国批了出口 → 字节 ≈1万张 · 腾讯 ≈1万张 (Tom's Hardware 2026-08-21) · 一张（第三方报价）$30k–40k (IntuitionLabs 2026-12-03)"],
     ["3", "AMD MI355X", "AMD · 장점은 한 글자: 큼", "显存 288 GB = H200의 2배 · 芯片不是一整块 · AMD 官方 不公开 · 甲骨文云 한 장 시간당 ≈$8.6 · 硬件 不是短板 / 软件 短板在这"],
     ["2", "B300", "엔비디아 · 올해 가장 많이 사용", "两块大芯片，高速直连成一颗 · 显存 288 GB · 每秒 8 TB · 算力 1.5 倍 (按英伟达公布的数字) · 一张 ≈$53,800 (≈¥37万) — 지금 5090 약 7장 값"],
     ["1", "Rubin (Vera Rubin)", "엔비디아 · 정식명 Vera Rubin", "01 显存 288 GB · HBM4 · 02 每秒 22 TB (5090의 12배) · 2026 타임라인 1月投产 → 8月大批出货 → 10月底甲骨文云上线 (Thunder Compute 2026-12) · 零售 不卖 · 只跟大客户签合同 · 价格 没有公开"],
   ],
   "note": "2편 아웃트로의 '今年前五' 표(1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT)와 일치합니다. 950DT 超节点 카드는 1024 张을 표시하며 배율 숫자가 애니메이션으로 오르내려 배율은 적지 않았습니다. 950DT 가격은 카드에 없습니다.",
   "strip": [
     ["p01.jpg", "00:28", "5위 昇腾 950DT — 화웨이 · 올해 4분기 출시 예정"],
     ["p03.jpg", "01:10", "4위 H200 — 엔비디아 · H100과 같은 칩"],
     ["p05.jpg", "01:40", "3위 AMD MI355X — 显存 288 GB · H200의 2배"],
     ["p07.jpg", "02:22", "2위 B300 — 显存 288 GB · 每秒 8 TB"],
     ["p09.jpg", "02:54", "1위 Rubin — 显存 288 GB HBM4 · 每秒 22 TB"]]},
 "s4": {"h": "대역폭·용량·가격",
   "p": "두 영상이 반복해서 강조하는 축은 '显存多快(초당 데이터 이동량)'와 '显存多大(용량)'다. 1편은 DGX Spark 273 GB/s · RTX 5090 1.8 TB/s · H100 3.35 TB/s를, 2편은 昇腾 950DT 4 TB/s · B300 8 TB/s · Rubin 22 TB/s(5090의 12배)를 놓는다. 용량은 950DT 144 GB · H200 141 GB · MI355X·B300·Rubin 288 GB이며, 70B 모델(압축 후 ≈70 GB)이 들어가는지를 기준선으로 삼는다.",
   "charts": ["speed", "memory"],
   "rows": [
     ["RTX 5090", "国内非官方渠道报价 ¥50,000 · 5개월 사이 2만→5만 위안 (快科技 2026-12-08)"],
     ["RTX PRO 6000", "首发价 ≈$8,000 → 2026년 8월 공식가 $16,000 (Wccftech 2026-08-12)"],
     ["H100", "新卡 3자 견적 $25k–31k (IntuitionLabs 2026-12-03)"],
     ["昇腾 950DT", "가격 카드 없음 · 올해 4분기 출시 예정"],
     ["H200", "一张（第三方报价）$30k–40k (IntuitionLabs 2026-12-03) · 美 수출 허가 후 字节·腾讯 ≈1만张"],
     ["AMD MI355X", "AMD 官方 不公开 · 甲骨文云 한 장 시간당 ≈$8.6 (IntuitionLabs 2026-12-03)"],
     ["B300", "한 장 ≈$53,800 (≈¥37万, IntuitionLabs 2026-12-03 · 5090 약 ¥7.9万) — 지금 5090 약 7장 값"],
     ["Rubin", "零售 不卖 · 只跟大客户 签合同 · 价格 没有公开 (Thunder Compute 2026-12)"],
   ],
   "pcards": [
     ["RTX 5090", "¥50,000", "5개월 2만→5만 위안 · 国内非官方报价"],
     ["RTX PRO 6000", "$16,000", "2026-08 공식가 · 발매가 $8,000"],
     ["H200", "$30k–40k", "3자 견적 · 美 수출 허가 후 字节·腾讯"],
     ["B300", "$53,800", "≈¥37万 · 지금 5090 약 7장 값"],
   ],
   "note": "수치는 각 영상 카드에 적힌 값입니다. H200·MI355X·昇腾 910C·RTX PRO 6000은 显存速度(대역폭) 카드가 제시되지 않아 차트에서 비웠습니다. 가격은 서로 다른 출처·시점의 인용이므로 단순 비교표로 읽지 않는 편이 좋습니다."},
 "s5": {"h": "화면 구성",
   "p": "거의 검은 배경 위에 금색·구리색 금속 질감의 3D 부품 분해도를 띄운다. 부품은 위아래로 떠 있고, 핵심 부품에 01/02 번호 라벨과 리더 라인이 붙는다. 상단 왼쪽에 순위·제품명·한 줄 설명, 하단 중앙에 큰 중국어 자막, 사이사이 숫자 카드가 등장한다.",
   "ul": [
     "오프닝 — RTX 5090 렌더 + '国内非官方渠道报价 · 5个月 ¥50,000' 카드 / 2편은 H100 회상 카드(16,000+ 张)로 시작",
     "기준 설명 — 3개 항목 카드(显存多大·显存多快·算力)와 个人能买的卡 / 机房里的卡 두 갈래",
     "제품 소개 — 금색 분해도 + 01/02 라벨·리더 라인 + 상단 '第 N 名' 헤더",
     "수치 카드 — 950DT vs H100 비교표 · 1024张 초노드 도트 · H200 显存 bar · 字节/腾讯 카드 · MI355X '硬件/软件' 카드 · B300 '算力 1.5倍' bar · Rubin 타임라인·구매 카드",
     "아웃트로 — 2편 '今年前五' 표와 '明年的第一名，还会是英伟达吗？' 질문, 资料出处 목록"],
   "p2": "rea-video는 1편을 12개 샷(평균 21.8초), 2편을 13개 샷(평균 16.6초)으로 잘랐고 대부분 정지 카메라 + 디졸브다. 2편은 해상도가 1080×1920으로 올라간다. 두 편 아웃트로 모두 '画面里的显卡是 AI 生成的示意图，不是实拍'이라고 적어 화면 속 제품 그래픽이 AI 생성 모식도임을 밝힌다.",
   "strip": [
     ["f08.jpg", "02:00", "1편 9위 DGX Spark — 273 GB vs 1.8 TB 비교 카드"],
     ["f10.jpg", "02:40", "1편 8위 RTX PRO 6000 — $8,000 → $16,000 카드"],
     ["f14.jpg", "03:58", "1편 前五名 티저 — 5→1 물음표"],
     ["f15.jpg", "04:16", "1편 아웃트로 — 资料来源 목록과 AI 생성 모식도 고지"]],
   "strip2": [
     ["p01.jpg", "00:28", "2편 5위 昇腾 950DT — 금색 분해도"],
     ["p04.jpg", "01:24", "2편 4위 H200 — $30k–40k 카드"],
     ["p07.jpg", "02:22", "2편 2위 B300 — 显存 288 GB · 每秒 8 TB"],
     ["p09.jpg", "02:54", "2편 1위 Rubin — 每秒 22 TB (5090의 12배)"],
     ["p12.jpg", "03:32", "2편 아웃트로 — 显卡 TOP 10 · 下集 (5~1위)"]]},
 "s6": {"h": "한계",
   "p": "이 시리즈는 기관 벤치마크가 아니라 개인 채널의 자체 순위다. 두 편 모두 영상 스스로 그 점과 AI 모식도임을 밝힌다.",
   "ul": [
     "자체 순위 — 아웃트로에 '排名是我自己的排法，不是机构榜单'",
     "AI 생성 모식도 — '画面里的显卡是 AI 生成的示意图，不是实拍'",
     "가격 시점·경로 혼재 — 国内非官方渠道报价, 官方挂牌, 第三方报价, 云 시간당 요금이 섞여 있고 카드마다 수집 날짜가 다름",
     "공개 자료 의존 — 昇腾 950DT는 '按华为公布的数字'이고 올해 4분기 출시 예정, 昇腾 910C 가격은 华为未公开",
     "2편의 조건부 숫자 — B300 算力 1.5倍는 '按英伟达公布的数字', Rubin 22 TB/s는 '英伟达初步数据', Rubin 타임라인(1月投产→8月出货→10月云上线)은 Thunder Compute 인용",
     "주관·미확인 주장 — MI355X '短板在软件'는 '我自己的看法', H200 '美国批了出口 · 字节·腾讯 ≈1万张'은 Tom's Hardware 인용",
     "자동 분석의 한계 — rea-video의 제작 방식 비율은 픽셀 통계 기반 추정(VLM 미사용, 1편 0.761 · 2편 0.724)이라 제작자가 밝힌 'AI 생성 모식도'와 분류 체계가 다름"],
   },
 "s7": {"h": "1편 스펙 · 분해",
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
 "s7b": {"h": "2편 스펙 · 분해",
   "rows": [
     ["길이", "216.4초 (3:37)"],
     ["해상도 · fps", "1080×1920 (9:16) · 24fps"],
     ["코덱 · 비트레이트", "H.264 + AAC 스테레오 48 kHz · 전체 약 350 kbps"],
     ["파일 크기", "9.5 MB (9,476,473 bytes)"],
     ["공개", "2026-12-16 09:20 · 微信视频号 · 治愈退休君"],
     ["자막", "화면 내장 중국어 자막 (별도 자막 트랙 없음)"],
     ["원본 링크", "weixin.qq.com/sph/AHCsiZntwd · AzyfG8JwNG (동일)"],
     ["해석기 표기", "'1080p' — 실제 파일 1080×1920"],
   ],
   "p2": "rea-video decompose(--no-stems --no-asr --no-ocr --no-packaging): 13개 샷(평균 16.6초), 제작 혼합 — 코드/템플릿 렌더 82%(10샷, 177.5초) + 3D 렌더 15%(2샷, 32.3초) + 정지 이미지·줌 3%(1샷, 6.6초), confidence 0.724. 음성 55%(여성 성향 약 271 Hz), 음악 있음 약 132.5 BPM, 효과음 후보 41개(미확정).",
   "chart": "mix2",
   "th2": ["#", "구간", "길이", "추정"],
   "tr2": [
     ["01", "00:00–00:07", "6.6s", "정지 이미지 + 줌"],
     ["02", "00:07–00:09", "2.6s", "코드 렌더"],
     ["03", "00:09–00:46", "36.5s", "코드 렌더"],
     ["04", "00:46–00:46", "0.6s", "코드 렌더"],
     ["05", "00:46–00:55", "8.6s", "코드 렌더"],
     ["06", "00:55–01:30", "35.3s", "코드 렌더"],
     ["07", "01:30–02:07", "37.0s", "코드 렌더"],
     ["08", "02:07–02:40", "32.2s", "코드 렌더"],
     ["09", "02:40–02:42", "2.0s", "3D 렌더"],
     ["10", "02:42–03:12", "30.3s", "3D 렌더"],
     ["11", "03:12–03:21", "9.2s", "코드 렌더"],
     ["12", "03:21–03:30", "8.5s", "코드 렌더"],
     ["13", "03:30–03:36", "6.8s", "코드 렌더"],
   ]},
 "s8": {"h": "출처",
   "p": "두 영상과 그래픽의 권리는 채널 治愈退休君에게 있다. 이 페이지는 수치와 화면을 인용한 해부 노트이며 원본 mp4를 호스팅하지 않는다. 권리자 요청 시 내린다.",
   "p2": "분석: 视频号 공유 링크 해석(공개 API) · ffprobe · rea-video decompose · 영상 화면과 아웃트로 출처 목록. SVG 차트·제품 카드는 영상 화면의 수치를 벡터로 다시 그린 것(원본 픽셀 복사 아님).",
   "links": [["1편 — 显卡 TOP 10 · 上集 (10~6위)", VIDEO], ["2편 — 显卡 TOP 10 · 下集 (5~1위)", VIDEO2]],
   "ul_title": "두 영상 아웃트로에 적힌 资料出处",
   "ul": [
     "英伟达官网 / 官方规格 (RTX 5090、DGX Spark、H100、H200、B300、Rubin)",
     "AMD 官方 (MI355X) · Meta 官方博客",
     "快科技 2026-12-07、12-08 (新浪科技转载)",
     "腾讯新闻 2026-05-22 · 新浪财经 2026-04-09",
     "Hardware Busters 2026-10-02 · Wccftech 2026-08-12",
     "Tom's Hardware 2026-08-21 (H200 进中国) · Tom's Hardware (B300 规格)",
     "IntuitionLabs 2026-12-03 (价格、租用价)",
     "Thunder Compute 2026-12 (Rubin、昇腾还差参数)",
   ]},
 "footer": ["원본: 治愈退休君 · 微信视频号, 2026-12-15 / 12-16", "분석: ffmpeg · rea-video"],
 "srcnote": "원본 영상과 화면의 권리는 채널 治愈退休君에게 있습니다. 인용 목적의 해부 노트이며 원본 mp4는 배포하지 않습니다.",
},
"en": {
 "title": "GPU ranking TOP 10, complete — 1st to 10th by running large models (WeChat Channels teardown)",
 "desc": "Teardown of 治愈退休君's two-part WeChat Channels series: GPUs ranked 1st to 10th for running large models — part 1 (10th–6th, 2026-12-15) and part 2 (5th–1st, 2026-12-16), with figures, prices and high-quality SVG graphics.",
 "kicker": "VIDEO TEARDOWN · WECHAT CHANNELS",
 "cta": "View the 1–10 comparison",
 "h1a": "Not gaming —",
 "h1b": "ranked for large models",
 "h1e": "GPU TOP 10 · 1st–10th",
 "lede": "A two-part series from Chinese-language channel 治愈退休君, 7:58 in total. GPUs are ranked 10th to 1st by their ability to run large models (VRAM, bandwidth, compute), each taken apart on screen. Part 1 (10th–6th) runs from the RTX 5090 to the H100; part 2 (5th–1st) goes 昇腾 950DT → H200 → AMD MI355X → B300 → Rubin. Final order: 1 Rubin, 2 B300, 3 MI355X, 4 H200, 5 昇腾 950DT / 6 H100, 7 昇腾 910C, 8 RTX PRO 6000, 9 DGX Spark, 10 RTX 5090.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "WeChat Channels · 治愈退休君 · GPU TOP 10 part 1 (10th–6th) + part 2 (5th–1st)",
 "toc_title": "Contents",
 "toc": [["s1", "At a glance"], ["s2", "Ranking criteria"], ["scmp", "1st–10th comparison"], ["s3", "Part 1 · 10th–6th"], ["s3b", "Part 2 · 5th–1st"], ["s4", "Bandwidth, VRAM, price"], ["s5", "Screen layout"], ["s6", "Caveats"], ["s7", "Part 1 specs"], ["s7b", "Part 2 specs"], ["s8", "Source"]],
 "s1": {"h": "At a glance",
   "p": "Gold-lit 3D exploded hardware renders over a near-black stage, '第 N 名 + product name' top-left, large Chinese captions at the bottom, numeric cards in between. Part 1 opens with '一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十' and covers 10th–6th; part 2 opens with '上期排第六的 H100…到了前五名，它连上场的资格都没有' and covers 5th–1st. The outro's '今年前五' table: 1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT.",
   "k": [["10", "whole ranking, two parts"], ["22 TB/s", "Rubin — 12× the RTX 5090"], ["288 GB", "VRAM shared by Rubin · B300 · MI355X"], ["16,000+", "H100 GPUs — Meta's Llama 3.1 training run"]],
   "note": "Figures come from the on-screen cards and outro source lists, plus ffprobe and rea-video measurements.",
   "cover": ["f01.jpg", "00:04", "Part 1 opening — RTX 5090 and the five-month price chart (¥50,000)"]},
 "s2": {"h": "Ranking criteria",
   "p": "The video states outright that this is 'not an agency list, my own ranking' (我自己的排法 · 不是机构榜单). The same three axes apply to both parts: 01 how much VRAM (显存多大) — enough to hold a 70B-parameter model at roughly 70 GB after compression; 02 how fast the VRAM moves data (显存多快) — bytes per second drive tokens per second (吐字快不快); 03 compute (算力) — for training and serving many users at once.",
   "ul": [
     "01 显存多大 — '700 亿参数 ≈ 70 GB（压缩后）'",
     "02 显存多快 — '每秒搬多少数据 → 吐字快不快'",
     "03 算力 — '训练模型、同时接很多人'"],
   "p2": "The market is split into cards an individual can buy (个人能买的卡) and cards in a machine room (机房里的卡), compared on the same axes. The description adds '排名看的不是打游戏，是显存、带宽和能不能多卡连起来'. Part 2's outro repeats the order: '排完这十张，我的感受: 1 先看显存 装不装得下 / 2 再看速度 搬得快不快 / 3 最后才是算力'.",
   "gallery": [
     ["f03.jpg", "00:34", "Part 1 criteria — 01 VRAM size / 02 VRAM speed"],
     ["f04.jpg", "00:50", "All three criteria plus the two market groups"],
     ["p12.jpg", "03:32", "Part 2 outro — the '今年前五' table and next-episode teaser"]]},
 "scmp": {"h": "1st–10th side by side",
   "p": "All ten products from both parts, in order from 1st to 10th. Every figure is quoted from the on-screen cards; strengths and differences are taken from the video's own comparison tables, cards and captions. Product images are stills at each video's native resolution (part 2 1080×1920, part 1 720×1280).",
   "th": ["Rank", "Product", "VRAM", "Data / sec", "Price", "Strength", "Difference · weakness"],
   "tr": [
     ["1", "Rubin (NVIDIA)", "288 GB · HBM4", "22 TB/s (12× 5090)", "no public price · not retail", "fastest bandwidth · 288 GB · contract sales to big customers", "not sold at retail · price undisclosed · 2026 timeline (Jan production → Aug volume → Oct cloud)"],
     ["2", "B300 (NVIDIA)", "288 GB", "8 TB/s", "≈$53,800 (≈¥370k)", "most used this year · 288 GB + 8 TB/s · 1.5× compute (NVIDIA figure)", "costs about seven 5090s · not a consumer card"],
     ["3", "AMD MI355X", "288 GB (2× H200)", "not shown", "AMD: not public · cloud $8.6/h", "288 GB on one card · cheap per hour on Oracle Cloud", "software ecosystem is the weak spot (creator's view) · chip is not one piece"],
     ["4", "H200 (NVIDIA)", "141 GB", "not shown", "$30k–40k (third party)", "same chip as the H100 with ≈2× the VRAM · 字节 & 腾讯 ≈10k each after US export approval", "previous generation · wide third-party quote range · no bandwidth card shown"],
     ["5", "Ascend 950DT (Huawei)", "144 GB", "4 TB/s (above H100's 3.35 TB/s)", "no price card", "H100-class or better VRAM and bandwidth · in-house HBM · 1,024-unit supernode", "compute below the H100 · ships Q4 this year"],
     ["6", "H100 (NVIDIA)", "80 GB", "3.35 TB/s", "$25k–31k", "proven at Meta Llama 3.1 scale — 16,000+ H100s · most common on rental platforms", "previous generation (part 1, 10th–6th) · 1/6.5 of Rubin's bandwidth"],
     ["7", "Ascend 910C (Huawei)", "not shown", "not shown", "Huawei: not public", "two dies in one package · used by firms that cannot buy high-end NVIDIA cards", "no numeric card (public sources only) · price undisclosed"],
     ["8", "RTX PRO 6000 (NVIDIA)", "not shown", "not shown", "$8,000→$16,000", "same chip as the 5090 · boards on both sides of the PCB", "same silicon at twice the price ($8k→$16k)"],
     ["9", "DGX Spark · GB10 (NVIDIA)", "128 GB (CPU/GPU shared)", "273 GB/s", "—", "128 GB of shared memory in a small desktop box", "273 GB/s is 1/6.6 of the 5090 · good for trying models, not for many users"],
     ["10", "RTX 5090 (NVIDIA)", "32 GB", "1.8 TB/s", "¥50,000 (¥20k→¥50k in 5 months)", "top consumer card · anyone can buy one", "32 GB is the smallest here · 2.5× price jump in five months · often out of stock"],
   ],
   "note": "Strengths and weaknesses are summarised from the videos' comparison tables, captions and card figures. 'Not shown' means no numeric card for that item appears in the video.",
   "cmp": [
     ["t01.jpg", "#1", "Rubin — 288 GB HBM4 · 22 TB/s (12× 5090)"],
     ["t02.jpg", "#2", "B300 — 288 GB · 8 TB/s · ≈$53,800"],
     ["t03.jpg", "#3", "AMD MI355X — 288 GB (2× H200)"],
     ["t04.jpg", "#4", "H200 — 141 GB · same chip as the H100"],
     ["t05.jpg", "#5", "Ascend 950DT — 144 GB · 4 TB/s"],
     ["t06.jpg", "#6", "H100 — 80 GB · 3.35 TB/s"],
     ["t07.jpg", "#7", "Ascend 910C — two dies in one package"],
     ["t08.jpg", "#8", "RTX PRO 6000 — same chip as the 5090"],
     ["t09.jpg", "#9", "DGX Spark (GB10) — 128 GB · 273 GB/s"],
     ["t10.jpg", "#10", "RTX 5090 — 32 GB · 1.8 TB/s"]]},
 "s3": {"h": "Part 1 · 10th–6th",
   "p": "Part 1 (2026-12-15, 4:21, 720×1280). Each product uses the same template: a header with maker and one-line descriptor, a gold exploded render with 01/02 callouts, bottom captions, and numeric cards.",
   "th": ["Rank", "Product", "Maker · one-line description", "Figures and lines shown on screen"],
   "tr": [
     ["10", "RTX 5090", "NVIDIA · consumer graphics card", "VRAM 32 GB · 1.8 TB/s · domestic unofficial-channel quote ¥50,000 over 5 months (快科技 2026-12-08) · '还经常买不到'"],
     ["9", "DGX Spark (GB10)", "NVIDIA · the chip inside is called GB10", "Memory 128 GB shared by CPU/GPU · 273 GB/s vs RTX 5090 1.8 TB/s · '适合 试模型 / 不适合 很多人一起用' · '装得下，但吐字慢'"],
     ["8", "RTX PRO 6000", "NVIDIA · same chip as the 5090", "'电路板正反两面都贴满了' · launch ≈$8,000 → August 2026 list $16,000 (Wccftech 2026-08-12)"],
     ["7", "Ascend 910C (昇腾 910C)", "Huawei · server accelerator module", "01 chip × 2 — two dies in one package · '买不到英伟达高端卡的公司常用' · price 华为未公开"],
     ["6", "H100", "NVIDIA · data-centre card", "VRAM 80 GB · 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta trained its largest Llama 3.1 on 16,000+ H100s · '上一代 · 租卡平台上最常见' · new card $25k–31k (IntuitionLabs 2026-12-03)"],
   ],
   "note": "Chinese lines are quoted as they appear on the cards and captions; source dates are the ones printed on each card.",
   "strip": [
     ["f05.jpg", "01:00", "10th RTX 5090 — exploded view, 32 GB / 1.8 TB labels"],
     ["f07.jpg", "01:40", "9th DGX Spark — 128 GB shared by CPU and GPU"],
     ["f09.jpg", "02:20", "8th RTX PRO 6000 — same chip as the 5090"],
     ["f11.jpg", "02:58", "7th Ascend 910C — two dies in one package"],
     ["f13.jpg", "03:35", "6th H100 — Meta, 16,000+ units"]]},
 "s3b": {"h": "Part 2 · 5th–1st",
   "p": "Part 2 (2026-12-16, 3:37, 1080×1920). The same template covers 5th 昇腾 950DT, 4th H200, 3rd AMD MI355X, 2nd B300 and 1st Rubin. Each product image below is an actual still captured from the video; the table lists only numbers shown on screen.",
   "th": ["Rank", "Product", "Maker · one-line description", "Figures and lines shown on screen"],
   "tr": [
     ["5", "Ascend 950DT (昇腾 950DT)", "Huawei · ships Q4 this year", "VRAM 144 GB (H100 80 GB) · 4 TB/s (H100 3.35 TB) · compute below H100 · high-bandwidth memory (HBM) made in-house by Huawei · supernode of 1,024× 950DT"],
     ["4", "H200", "NVIDIA · same chip as the H100", "VRAM 141 GB (about 1.8× H100's 80 GB) · '美国批了出口' → 字节 ≈10k · 腾讯 ≈10k (Tom's Hardware 2026-08-21) · third-party quote $30k–40k (IntuitionLabs 2026-12-03)"],
     ["3", "AMD MI355X", "AMD · the selling point is one word: big", "VRAM 288 GB = 2× the H200 · the chip is not one piece · AMD list price not public · Oracle Cloud ≈$8.6 per card-hour · hardware not the weak spot / software is"],
     ["2", "B300", "NVIDIA · most used this year", "two large dies connected as one chip · VRAM 288 GB · 8 TB/s · 1.5× compute (NVIDIA's published figure) · ≈$53,800 (≈¥370k) — about seven current 5090s"],
     ["1", "Rubin (Vera Rubin)", "NVIDIA · full name Vera Rubin", "01 VRAM 288 GB · HBM4 · 02 22 TB/s (12× the 5090) · 2026 timeline: Jan production → Aug volume shipments → end-Oct Oracle Cloud launch (Thunder Compute 2026-12) · not sold at retail · contract only with big customers · no public price"],
   ],
   "note": "Matches the outro's '今年前五' table (1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT). The 950DT supernode card shows 1,024 units; its multiplier animates up and down, so no multiplier is quoted. No price card for the 950DT appears.",
   "strip": [
     ["p01.jpg", "00:28", "5th Ascend 950DT — Huawei · ships Q4 this year"],
     ["p03.jpg", "01:10", "4th H200 — NVIDIA · same chip as the H100"],
     ["p05.jpg", "01:40", "3rd AMD MI355X — VRAM 288 GB · 2× the H200"],
     ["p07.jpg", "02:22", "2nd B300 — VRAM 288 GB · 8 TB/s"],
     ["p09.jpg", "02:54", "1st Rubin — VRAM 288 GB HBM4 · 22 TB/s"]]},
 "s4": {"h": "Bandwidth, VRAM, price",
   "p": "The axes both videos keep returning to are bytes per second (显存多快) and capacity (显存多大). Part 1 puts DGX Spark 273 GB/s, RTX 5090 1.8 TB/s and H100 3.35 TB/s side by side; part 2 adds 昇腾 950DT 4 TB/s, B300 8 TB/s and Rubin 22 TB/s (12× the 5090). Capacities: 950DT 144 GB, H200 141 GB, MI355X / B300 / Rubin 288 GB, with a 70B model (≈70 GB compressed) as the baseline line.",
   "charts": ["speed", "memory"],
   "rows": [
     ["RTX 5090", "Domestic unofficial-channel quote ¥50,000 — ¥20,000 to ¥50,000 in five months (快科技 2026-12-08)"],
     ["RTX PRO 6000", "Launch ≈$8,000 → official listing $16,000 in August 2026 (Wccftech 2026-08-12)"],
     ["H100", "New card, third-party quote $25k–31k (IntuitionLabs 2026-12-03)"],
     ["Ascend 950DT", "No price card shown · ships Q4 this year"],
     ["H200", "Third-party quote $30k–40k (IntuitionLabs 2026-12-03) · after US export approval, 字节 & 腾讯 ≈10k each"],
     ["AMD MI355X", "AMD list price not public · Oracle Cloud ≈$8.6 per card-hour (IntuitionLabs 2026-12-03)"],
     ["B300", "≈$53,800 (≈¥370k, IntuitionLabs 2026-12-03 · 5090 around ¥79k) — about seven current 5090s"],
     ["Rubin", "零售 不卖 · contract only with big customers · no public price (Thunder Compute 2026-12)"],
   ],
   "pcards": [
     ["RTX 5090", "¥50,000", "Five months ¥20k→¥50k · domestic unofficial quote"],
     ["RTX PRO 6000", "$16,000", "Official listing Aug 2026 · launched at $8,000"],
     ["H200", "$30k–40k", "Third-party quote · after US export approval"],
     ["B300", "$53,800", "≈¥370k · about seven current 5090s"],
   ],
   "note": "Figures are quoted from the on-screen cards. No bandwidth card was shown for the H200, MI355X, Ascend 910C or RTX PRO 6000, so those rows are blank in the chart. Prices come from different sources and dates; treat them as quotes, not one comparison table."},
 "s5": {"h": "Screen layout",
   "p": "A gold and copper-toned 3D exploded render floats over a near-black stage, parts separated vertically, with 01/02 callout labels and leader lines on key components. Top-left carries the rank, product name and one-line descriptor; large Chinese captions sit bottom centre; numeric cards appear in between.",
   "ul": [
     "Opening — RTX 5090 render plus '国内非官方渠道报价 · 5个月 ¥50,000' card / part 2 opens with an H100 recap card (16,000+ units)",
     "Criteria — three item cards (显存多大 · 显存多快 · 算力) and the two market groups",
     "Product shot — gold exploded render with 01/02 labels, leader lines and the 第 N 名 header",
     "Numeric cards — 950DT vs H100 table · 1,024-unit supernode dot matrix · H200 VRAM bar · 字节/腾讯 card · MI355X hardware/software card · B300 compute 1.5× bar · Rubin timeline and purchase card",
     "Outro — part 2's '今年前五' table and '明年的第一名，还会是英伟达吗？' question, then the source list"],
   "p2": "rea-video cuts part 1 into 12 shots (21.8 s average) and part 2 into 13 shots (16.6 s average), mostly static camera with dissolves; part 2 is 1080×1920. Both outtros state '画面里的显卡是 AI 生成的示意图，不是实拍' — the hardware graphics are AI-generated illustrations.",
   "strip": [
     ["f08.jpg", "02:00", "Part 1, 9th DGX Spark — 273 GB vs 1.8 TB card"],
     ["f10.jpg", "02:40", "Part 1, 8th RTX PRO 6000 — $8,000 → $16,000 card"],
     ["f14.jpg", "03:58", "Part 1 top-five teaser — 5 to 1 with question marks"],
     ["f15.jpg", "04:16", "Part 1 outro — source list and the AI-illustration disclaimer"]],
   "strip2": [
     ["p01.jpg", "00:28", "Part 2, 5th Ascend 950DT — gold exploded render"],
     ["p04.jpg", "01:24", "Part 2, 4th H200 — $30k–40k card"],
     ["p07.jpg", "02:22", "Part 2, 2nd B300 — VRAM 288 GB · 8 TB/s"],
     ["p09.jpg", "02:54", "Part 2, 1st Rubin — 22 TB/s (12× the 5090)"],
     ["p12.jpg", "03:32", "Part 2 outro — 显卡 TOP 10 · 下集 (5th–1st)"]]},
 "s6": {"h": "Caveats",
   "p": "This is a personal ranking, not an institutional benchmark; both videos say so themselves and note that the hardware graphics are AI-generated illustrations.",
   "ul": [
     "Self-declared ranking — outro: '排名是我自己的排法，不是机构榜单'",
     "AI illustrations — '画面里的显卡是 AI 生成的示意图，不是实拍'",
     "Mixed price contexts — domestic unofficial quote, official listing, third-party quote and hourly cloud rate sit side by side, each with its own date",
     "Public figures only — Ascend 950DT is '按华为公布的数字' and due Q4 this year; Ascend 910C price is 华为未公开",
     "Conditional numbers in part 2 — B300 1.5× compute is '按英伟达公布的数字', Rubin 22 TB/s is '英伟达初步数据', and the Rubin timeline (Jan production → Aug shipments → Oct cloud) cites Thunder Compute",
     "Opinion and unverified claims — MI355X '短板在软件' is '我自己的看法'; H200 '美国批了出口 · 字节·腾讯 ≈1万张' cites Tom's Hardware",
     "Automated estimate limits — rea-video's production mix is inferred from pixel statistics (no VLM, confidence 0.761 / 0.724), which does not map one-to-one onto the creator's 'AI illustration' statement"],
   },
 "s7": {"h": "Part 1 specs · decomposition",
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
 "s7b": {"h": "Part 2 specs · decomposition",
   "rows": [
     ["Length", "216.4 s (3:37)"],
     ["Resolution · fps", "1080×1920 (9:16) · 24 fps"],
     ["Codec · bitrate", "H.264 + AAC stereo 48 kHz · ~350 kbps overall"],
     ["File size", "9.5 MB (9,476,473 bytes)"],
     ["Published", "2026-12-16 09:20 · WeChat Channels · 治愈退休君"],
     ["Captions", "Chinese subtitles burned into the picture (no separate track)"],
     ["Source link", "weixin.qq.com/sph/AHCsiZntwd · AzyfG8JwNG (identical)"],
     ["Resolver label", "'1080p' — the actual file is 1080×1920"],
   ],
   "p2": "rea-video decompose (--no-stems --no-asr --no-ocr --no-packaging): 13 shots (16.6 s average), mixed production — code/template render 82% (10 shots, 177.5 s) + 3D render 15% (2 shots, 32.3 s) + still image with pan/zoom 3% (1 shot, 6.6 s), confidence 0.724. Voice 55% (female-leaning, ~271 Hz), music present at ~132.5 BPM, 41 unconfirmed SFX candidates.",
   "chart": "mix2",
   "th2": ["#", "Span", "Length", "Estimate"],
   "tr2": [
     ["01", "00:00–00:07", "6.6s", "still image + pan/zoom"],
     ["02", "00:07–00:09", "2.6s", "code render"],
     ["03", "00:09–00:46", "36.5s", "code render"],
     ["04", "00:46–00:46", "0.6s", "code render"],
     ["05", "00:46–00:55", "8.6s", "code render"],
     ["06", "00:55–01:30", "35.3s", "code render"],
     ["07", "01:30–02:07", "37.0s", "code render"],
     ["08", "02:07–02:40", "32.2s", "code render"],
     ["09", "02:40–02:42", "2.0s", "3D render"],
     ["10", "02:42–03:12", "30.3s", "3D render"],
     ["11", "03:12–03:21", "9.2s", "code render"],
     ["12", "03:21–03:30", "8.5s", "code render"],
     ["13", "03:30–03:36", "6.8s", "code render"],
   ]},
 "s8": {"h": "Source",
   "p": "Rights in both videos and their graphics belong to 治愈退休君. This page is a teardown quoting figures and frames and does not host either mp4. It will be removed on request.",
   "p2": "Analysis: WeChat Channels share-link resolver (public API) · ffprobe · rea-video decompose · on-screen cards and outro source lists. SVG charts and product cards redraw the on-screen figures as vectors (not pixel copies).",
   "links": [["Part 1 — 显卡 TOP 10 · 上集 (10th–6th)", VIDEO], ["Part 2 — 显卡 TOP 10 · 下集 (5th–1st)", VIDEO2]],
   "ul_title": "资料出处 listed in both videos' outros",
   "ul": [
     "英伟达官网 / official specs (RTX 5090、DGX Spark、H100、H200、B300、Rubin)",
     "AMD 官方 (MI355X) · Meta 官方博客",
     "快科技 2026-12-07、12-08 (via 新浪科技)",
     "腾讯新闻 2026-05-22 · 新浪财经 2026-04-09",
     "Hardware Busters 2026-10-02 · Wccftech 2026-08-12",
     "Tom's Hardware 2026-08-21 (H200 in China) · Tom's Hardware (B300 specs)",
     "IntuitionLabs 2026-12-03 (prices, rental rates)",
     "Thunder Compute 2026-12 (Rubin, Ascend parameters)",
   ]},
 "footer": ["Source: 治愈退休君 · WeChat Channels, 2026-12-15 / 12-16", "Analysis: ffmpeg · rea-video"],
 "srcnote": "Rights in the videos and frames belong to the channel 治愈退休君. This teardown quotes them and does not host the mp4s.",
},
"zh": {
 "title": "显卡 TOP 10 · 完整版 — 按跑大模型能力排的第 1～10 名（视频号拆解）",
 "desc": "治愈退休君 微信视频号两集拆解：按跑大模型能力（显存·带宽·算力）排的 GPU 第 1～10 名 — 上集 10～6 名（2026-12-15）+ 下集 5～1 名（2026-12-16），含画面数字、价格与高质量 SVG 图表。",
 "kicker": "视频拆解 · 微信视频号",
 "cta": "查看 1～10 名对比",
 "h1a": "不看游戏，",
 "h1b": "按跑大模型的能力排",
 "h1e": "显卡 TOP 10 · 1～10 名",
 "lede": "中文频道「治愈退休君」的两集视频，合计 7 分 58 秒。按跑大模型的能力（显存、带宽、算力）把显卡从第 10 名一路拆到第 1 名：上集讲 10～6 名，从 RTX 5090 到 H100；下集讲 5～1 名，昇腾 950DT → H200 → AMD MI355X → B300 → Rubin。最终排名：1 Rubin、2 B300、3 MI355X、4 H200、5 昇腾 950DT / 6 H100、7 昇腾 910C、8 RTX PRO 6000、9 DGX Spark、10 RTX 5090。",
 "meta": {"src": "原视频", "pub": "发布", "sub": "对象"},
 "subjects": "微信视频号 · 治愈退休君 · 显卡 TOP 10 上集（10～6 名）+ 下集（5～1 名）",
 "toc_title": "目录",
 "toc": [["s1", "概览"], ["s2", "排名标准"], ["scmp", "1～10 名对比"], ["s3", "上集 · 10～6 名"], ["s3b", "下集 · 5～1 名"], ["s4", "带宽·显存·价格"], ["s5", "画面构成"], ["s6", "局限"], ["s7", "上集规格·分解"], ["s7b", "下集规格·分解"], ["s8", "来源"]],
 "s1": {"h": "概览",
   "p": "黑底舞台上悬浮金色发光的 3D 分解图，左上角「第 N 名 + 产品名」，底部大号中文字幕，中间穿插数字卡片。上集开头「一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十」讲 10～6 名；下集开头「上期排第六的 H100…到了前五名，它连上场的资格都没有」讲 5～1 名。片尾「今年前五」表：1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT。",
   "k": [["10 款", "完整排名 1～10 名（两集）"], ["22 TB/s", "Rubin — 5090 的 12 倍"], ["288 GB", "Rubin · B300 · MI355X 共同显存"], ["16,000+", "H100 — Meta Llama 3.1 训练规模"]],
   "note": "数字来自两集画面卡片、片尾来源列表、ffprobe 与 rea-video 测量。",
   "cover": ["f01.jpg", "00:04", "上集开场 — RTX 5090 与五个月价格走势卡（¥50,000）"]},
 "s2": {"h": "排名标准",
   "p": "视频自己说明「我自己的排法 · 不是机构榜单」。两集标准相同：01 显存多大——700 亿参数模型压缩后约 70 GB，装不装得下；02 显存多快——每秒搬多少数据，决定吐字快不快；03 算力——训练模型、同时接很多人。",
   "ul": [
     "01 显存多大 — 「700 亿参数 ≈ 70 GB（压缩后）」",
     "02 显存多快 — 「每秒搬多少数据 → 吐字快不快」",
     "03 算力 — 「训练模型、同时接很多人」"],
   "p2": "市场也分「个人能买的卡」和「机房里的卡」两拨，放在同一组轴上比较，并强调「排名看的不是打游戏，是显存、带宽和能不能多卡连起来」。下集片尾再次总结：「排完这十张，我的感受：1 先看显存 装不装得下 / 2 再看速度 搬得快不快 / 3 最后才是算力」。",
   "gallery": [
     ["f03.jpg", "00:34", "上集标准说明 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "三条标准齐全 + 个人能买的卡 / 机房里的卡"],
     ["p12.jpg", "03:32", "下集片尾 — 「今年前五」表与下集预告"]]},
 "scmp": {"h": "1～10 名一览对比",
   "p": "把两集里的 10 款产品按第 1 名到第 10 名排成一列。数字都引自画面卡片；优越点与差异·短板只依据视频自己给出的对比表、卡片和字幕。产品图片按各集原始分辨率截取（下集 1080×1920，上集 720×1280）。",
   "th": ["名次", "产品", "显存", "每秒能搬", "价格", "优越点", "差异 · 短板"],
   "tr": [
     ["1", "Rubin（英伟达）", "288 GB · HBM4", "22 TB/s（5090 的 12 倍）", "未公开 · 不零售", "带宽第一 · 288 GB · 只跟大客户签合同", "不零售、无公开价 · 2026 时间线（1 月投产→8 月出货→10 月云上线）"],
     ["2", "B300（英伟达）", "288 GB", "8 TB/s", "≈$53,800（≈¥37 万）", "今年用得最多 · 288 GB + 8 TB/s · 算力 1.5 倍（英伟达公布）", "约等于七张 5090 · 不是消费卡"],
     ["3", "AMD MI355X", "288 GB（H200 的 2 倍）", "画面未标", "AMD 不公开 · 云 $8.6/时", "单卡 288 GB · 甲骨文云按小时便宜", "短板在软件（作者看法）· 芯片不是一整块"],
     ["4", "H200（英伟达）", "141 GB", "画面未标", "$30k–40k（第三方）", "和 H100 同一颗芯片、显存约 2 倍 · 美国批出口后 字节·腾讯各约 1 万张", "上一代 · 第三方报价跨度大 · 无带宽卡片"],
     ["5", "昇腾 950DT（华为）", "144 GB", "4 TB/s（比 H100 3.35 TB 快）", "无价格卡片", "显存·带宽达到或超过 H100 · HBM 自研 · 1024 张超节点", "算力不如 H100 · 今年第四季度才上市"],
     ["6", "H100（英伟达）", "80 GB", "3.35 TB/s", "$25k–31k", "Meta Llama 3.1 用 16,000+ 张验证 · 租卡平台最常见", "上一代（上集 10～6 名）· 带宽约为 Rubin 的 1/6.5"],
     ["7", "昇腾 910C（华为）", "画面未标", "画面未标", "华为未公开", "芯片 × 2 封在一颗 · 买不到英伟达高端卡的公司常用", "无数字卡片（按公开资料）· 价格未公开"],
     ["8", "RTX PRO 6000（英伟达）", "画面未标", "画面未标", "$8,000→$16,000", "和 5090 同一颗芯片 · 电路板正反两面都贴满", "同一颗芯片价格翻倍（$8k→$16k）"],
     ["9", "DGX Spark · GB10（英伟达）", "128 GB（CPU/GPU 共用）", "273 GB/s", "—", "小盒子里 128 GB 共享内存", "273 GB/s 只有 5090 的 1/6.6 · 适合试模型、不适合很多人一起用"],
     ["10", "RTX 5090（英伟达）", "32 GB", "1.8 TB/s", "¥50,000（5 个月 2 万→5 万）", "消费卡天花板 · 个人买得到", "显存 32 GB 全场最小 · 五个月涨 2.5 倍 · 还经常买不到"],
   ],
   "note": "优越点与短板根据视频的对比表、字幕与卡片数字整理；“画面未标”表示该集没有对应的数字卡片。",
   "cmp": [
     ["t01.jpg", "#1", "Rubin — 288 GB HBM4 · 22 TB/s（5090 的 12 倍）"],
     ["t02.jpg", "#2", "B300 — 288 GB · 8 TB/s · ≈$53,800"],
     ["t03.jpg", "#3", "AMD MI355X — 288 GB（H200 的 2 倍）"],
     ["t04.jpg", "#4", "H200 — 141 GB · 和 H100 同一颗芯片"],
     ["t05.jpg", "#5", "昇腾 950DT — 144 GB · 4 TB/s"],
     ["t06.jpg", "#6", "H100 — 80 GB · 3.35 TB/s"],
     ["t07.jpg", "#7", "昇腾 910C — 芯片 × 2"],
     ["t08.jpg", "#8", "RTX PRO 6000 — 和 5090 同一颗芯片"],
     ["t09.jpg", "#9", "DGX Spark (GB10) — 128 GB · 273 GB/s"],
     ["t10.jpg", "#10", "RTX 5090 — 32 GB · 1.8 TB/s"]]},
 "s3": {"h": "上集 · 10～6 名",
   "p": "上集（2026-12-15，4 分 21 秒，720×1280）。每款产品沿用同一模板：厂商与一句话定位的标题、金色分解图加 01/02 标注、底部字幕，以及穿插的数字卡片。",
   "th": ["名次", "产品", "厂商 · 一句话定位", "画面上的数字与文案"],
   "tr": [
     ["10", "RTX 5090", "英伟达 · 个人用显卡", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000（5 个月，快科技 2026-12-08）· 还经常买不到"],
     ["9", "DGX Spark (GB10)", "英伟达 · 里面的芯片叫 GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "英伟达 · 和 5090 同一颗芯片", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026 年 8 月官方挂牌 $16,000（Wccftech 2026-08-12）"],
     ["7", "昇腾 910C", "华为 · 装在服务器里的加速模组", "01 芯片 × 2，两颗封在一起 · 买不到英伟达高端卡的公司常用 · 价格 华为未公开"],
     ["6", "H100", "英伟达 · 数据中心卡", "显存 80 GB · 带宽 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta 训练 Llama 3.1 最大的模型 16,000+ 张 H100 · 上一代 · 租卡平台上最常见 · 新卡 $25k–31k（IntuitionLabs 2026-12-03）"],
   ],
   "note": "中文引文照画面卡片与字幕原样转录；价格与数字的出处日期均取自对应卡片。",
   "strip": [
     ["f05.jpg", "01:00", "第 10 名 RTX 5090 — 分解图与 32 GB / 1.8 TB 标注"],
     ["f07.jpg", "01:40", "第 9 名 DGX Spark — 128 GB CPU/GPU 共用"],
     ["f09.jpg", "02:20", "第 8 名 RTX PRO 6000 — 和 5090 同一颗芯片"],
     ["f11.jpg", "02:58", "第 7 名 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "第 6 名 H100 — Meta 16,000+ 张"]]},
 "s3b": {"h": "下集 · 5～1 名",
   "p": "下集（2026-12-16，3 分 37 秒，1080×1920）。同一模板依次讲第 5 名昇腾 950DT、第 4 名 H200、第 3 名 AMD MI355X、第 2 名 B300、第 1 名 Rubin。以下每款产品图片都是视频画面截取的实拍图，表格只列画面出现的数字。",
   "th": ["名次", "产品", "厂商 · 一句话定位", "画面上的数字与文案"],
   "tr": [
     ["5", "昇腾 950DT", "华为 · 今年第四季度上市", "显存 144 GB（H100 80 GB）· 每秒能搬 4 TB（H100 3.35 TB）· 算力 不如 H100 · 高带宽显存（HBM）华为自己做 · 超节点 1024 张 950DT 连在一起"],
     ["4", "H200", "英伟达 · 跟 H100 同一颗芯片", "显存 141 GB（约 H100 80 GB 的 1.8 倍）· 美国批了出口 → 字节 ≈1 万张 · 腾讯 ≈1 万张（Tom's Hardware 2026-08-21）· 一张（第三方报价）$30k–40k（IntuitionLabs 2026-12-03）"],
     ["3", "AMD MI355X", "AMD · 卖点就一个字：大", "显存 288 GB = H200 的 2 倍 · 芯片不是一整块 · AMD 官方 不公开 · 甲骨文云一张卡一小时 ≈$8.6 · 硬件 不是短板 / 软件 短板在这"],
     ["2", "B300", "英伟达 · 今年用得最多", "两块大芯片，高速直连成一颗 · 显存 288 GB · 每秒 8 TB · 算力 1.5 倍（按英伟达公布的数字）· 一张 ≈$53,800（≈¥37 万）— 差不多买七张现在的 5090"],
     ["1", "Rubin (Vera Rubin)", "英伟达 · 全名 Vera Rubin", "01 显存 288 GB · HBM4 · 02 每秒 22 TB（5090 的 12 倍）· 2026 时间线：1 月投产 → 8 月大批出货 → 10 月底甲骨文云上线（Thunder Compute 2026-12）· 零售 不卖 · 只跟大客户签合同 · 价格 没有公开"],
   ],
   "note": "与片尾「今年前五」表一致（1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT）。950DT 超节点卡片显示 1024 张，倍数数字为滚动动画因此未引用；950DT 无价格卡片。",
   "strip": [
     ["p01.jpg", "00:28", "第 5 名 昇腾 950DT — 华为 · 今年第四季度上市"],
     ["p03.jpg", "01:10", "第 4 名 H200 — 英伟达 · 跟 H100 同一颗芯片"],
     ["p05.jpg", "01:40", "第 3 名 AMD MI355X — 显存 288 GB · H200 的 2 倍"],
     ["p07.jpg", "02:22", "第 2 名 B300 — 显存 288 GB · 每秒 8 TB"],
     ["p09.jpg", "02:54", "第 1 名 Rubin — 显存 288 GB HBM4 · 每秒 22 TB"]]},
 "s4": {"h": "带宽·显存·价格",
   "p": "两集反复强调的两根轴是「显存多快」和「显存多大」。上集把 DGX Spark 273 GB/s、RTX 5090 1.8 TB/s、H100 3.35 TB/s 并排；下集加上昇腾 950DT 4 TB/s、B300 8 TB/s、Rubin 22 TB/s（5090 的 12 倍）。容量方面：950DT 144 GB、H200 141 GB、MI355X/B300/Rubin 288 GB，并用 700 亿参数模型（压缩后约 70 GB）画了基线。",
   "charts": ["speed", "memory"],
   "rows": [
     ["RTX 5090", "国内非官方渠道报价 ¥50,000 · 5 个月从 2 万涨到 5 万（快科技 2026-12-08）"],
     ["RTX PRO 6000", "首发价 ≈$8,000 → 2026 年 8 月官方挂牌 $16,000（Wccftech 2026-08-12）"],
     ["H100", "一张新卡（第三方报价）$25k–31k（IntuitionLabs 2026-12-03）"],
     ["昇腾 950DT", "无价格卡片 · 今年第四季度上市"],
     ["H200", "一张（第三方报价）$30k–40k（IntuitionLabs 2026-12-03）· 美国批出口后 字节·腾讯各约 1 万张"],
     ["AMD MI355X", "AMD 官方 不公开 · 甲骨文云一张卡一小时 ≈$8.6（IntuitionLabs 2026-12-03）"],
     ["B300", "一张 ≈$53,800（≈¥37 万，IntuitionLabs 2026-12-03 · 5090 约 ¥7.9 万）— 差不多买七张现在的 5090"],
     ["Rubin", "零售 不卖 · 只跟大客户签合同 · 价格 没有公开（Thunder Compute 2026-12）"],
   ],
   "pcards": [
     ["RTX 5090", "¥50,000", "5 个月 2 万→5 万 · 国内非官方渠道报价"],
     ["RTX PRO 6000", "$16,000", "2026 年 8 月官方挂牌 · 首发价 $8,000"],
     ["H200", "$30k–40k", "第三方报价 · 美国批出口后 字节·腾讯"],
     ["B300", "$53,800", "≈¥37 万 · 差不多买七张现在的 5090"],
   ],
   "note": "数字均为画面卡片原文。H200、MI355X、昇腾 910C、RTX PRO 6000 没有单独的显存速度卡片，所以图表留空。价格来自不同时间、不同渠道，读作视频引用的报价而不是同一张对比表。"},
 "s5": {"h": "画面构成",
   "p": "近乎全黑的舞台上悬浮着金色、铜色金属质感的 3D 分解图，零件像玻璃板一样上下分开，关键部件带 01/02 编号与引线。左上角是名次、产品名和一句话定位，底部中央是大号中文字幕，其间插入数字卡片。",
   "ul": [
     "开场 — RTX 5090 渲染 + 「国内非官方渠道报价 · 5 个月 ¥50,000」上升曲线卡 / 下集以 H100 回顾卡（16,000+ 张）开场",
     "标准说明 — 三张条目卡（显存多大 · 显存多快 · 算力）与个人/机房两组",
     "产品段 — 金色分解图 + 01/02 标注与引线 + 左上「第 N 名」标题",
     "数字卡 — 950DT vs H100 对比表 · 1024 张超节点点阵 · H200 显存条形 · 字节/腾讯卡 · MI355X「硬件/软件」卡 · B300「算力 1.5 倍」条 · Rubin 时间线与购买卡",
     "片尾 — 下集「今年前五」表与「明年的第一名，还会是英伟达吗？」提问，随后是 资料出处 列表"],
   "p2": "rea-video 把上集切成 12 个镜头（平均 21.8 秒），下集切成 13 个镜头（平均 16.6 秒），多为固定机位加叠化；下集分辨率升到 1080×1920。两集片尾都写着「画面里的显卡是 AI 生成的示意图，不是实拍」。",
   "strip": [
     ["f08.jpg", "02:00", "上集 第 9 名 DGX Spark — 273 GB vs 1.8 TB 对比卡"],
     ["f10.jpg", "02:40", "上集 第 8 名 RTX PRO 6000 — $8,000 → $16,000 卡片"],
     ["f14.jpg", "03:58", "上集 前五名预告 — 5→1 问号"],
     ["f15.jpg", "04:16", "上集片尾 — 资料出处列表与 AI 示意图声明"]],
   "strip2": [
     ["p01.jpg", "00:28", "下集 第 5 名 昇腾 950DT — 金色分解图"],
     ["p04.jpg", "01:24", "下集 第 4 名 H200 — $30k–40k 卡片"],
     ["p07.jpg", "02:22", "下集 第 2 名 B300 — 显存 288 GB · 每秒 8 TB"],
     ["p09.jpg", "02:54", "下集 第 1 名 Rubin — 每秒 22 TB（5090 的 12 倍）"],
     ["p12.jpg", "03:32", "下集片尾 — 显卡 TOP 10 · 下集（5～1 名）"]]},
 "s6": {"h": "局限",
   "p": "这不是机构基准，而是个人频道的自排序；两集都自己声明了这一点，并注明画面里的显卡是 AI 生成的示意图。",
   "ul": [
     "个人排序 — 片尾写「排名是我自己的排法，不是机构榜单」",
     "AI 示意图 — 「画面里的显卡是 AI 生成的示意图，不是实拍」",
     "价格口径混杂 — 国内非官方渠道报价、官方挂牌、第三方报价、云按小时价并列，日期各不相同",
     "依赖公开资料 — 昇腾 950DT「按华为公布的数字」且今年第四季度才上市，昇腾 910C 价格标为 华为未公开",
     "下集的条件性数字 — B300 算力 1.5 倍「按英伟达公布的数字」，Rubin 22 TB/s 为「英伟达初步数据」，Rubin 时间线（1 月投产→8 月出货→10 月云上线）引用 Thunder Compute",
     "主观与未核实 — MI355X「短板在软件」是「我自己的看法」，H200「美国批了出口 · 字节·腾讯 ≈1 万张」引用 Tom's Hardware",
     "自动分析的边界 — rea-video 的制作方式比例基于像素统计（未用 VLM，上集 0.761 / 下集 0.724），其「3D/代码」标签与创作者自述的「AI 示意图」不是同一套口径"],
   },
 "s7": {"h": "上集规格 · 分解",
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
 "s7b": {"h": "下集规格 · 分解",
   "rows": [
     ["长度", "216.4 秒（3:37）"],
     ["分辨率 · fps", "1080×1920（9:16）· 24fps"],
     ["编码 · 码率", "H.264 + AAC 立体声 48 kHz · 整体约 350 kbps"],
     ["文件大小", "9.5 MB（9,476,473 字节）"],
     ["发布", "2026-12-16 09:20 · 微信视频号 · 治愈退休君"],
     ["字幕", "画面内嵌中文字幕（无独立字幕轨）"],
     ["原始链接", "weixin.qq.com/sph/AHCsiZntwd · AzyfG8JwNG（同一视频）"],
     ["解析器标注", "「1080p」— 实际文件 1080×1920"],
   ],
   "p2": "rea-video decompose（--no-stems --no-asr --no-ocr --no-packaging）：13 个镜头（平均 16.6 秒），混合制作 — 代码/模板渲染 82%（10 镜，177.5 秒）+ 3D 渲染 15%（2 镜，32.3 秒）+ 静态图推拉 3%（1 镜，6.6 秒），confidence 0.724。人声占 55%（偏女声，约 271 Hz），有音乐，约 132.5 BPM，未确认音效候选 41 个。",
   "chart": "mix2",
   "th2": ["#", "区间", "长度", "推测"],
   "tr2": [
     ["01", "00:00–00:07", "6.6s", "静态图 + 推拉"],
     ["02", "00:07–00:09", "2.6s", "代码渲染"],
     ["03", "00:09–00:46", "36.5s", "代码渲染"],
     ["04", "00:46–00:46", "0.6s", "代码渲染"],
     ["05", "00:46–00:55", "8.6s", "代码渲染"],
     ["06", "00:55–01:30", "35.3s", "代码渲染"],
     ["07", "01:30–02:07", "37.0s", "代码渲染"],
     ["08", "02:07–02:40", "32.2s", "代码渲染"],
     ["09", "02:40–02:42", "2.0s", "3D 渲染"],
     ["10", "02:42–03:12", "30.3s", "3D 渲染"],
     ["11", "03:12–03:21", "9.2s", "代码渲染"],
     ["12", "03:21–03:30", "8.5s", "代码渲染"],
     ["13", "03:30–03:36", "6.8s", "代码渲染"],
   ]},
 "s8": {"h": "来源",
   "p": "两集视频与画面的权利归频道 治愈退休君所有。本页是引用数字与画面的拆解笔记，不托管原 mp4。权利方要求即下架。",
   "p2": "分析工具：视频号分享链接解析（公开 API）· ffprobe · rea-video decompose · 画面卡片与片尾来源列表。SVG 图表与产品卡按画面数字重绘为矢量图（非像素复制）。",
   "links": [["上集 — 显卡 TOP 10 · 上集（10～6 名）", VIDEO], ["下集 — 显卡 TOP 10 · 下集（5～1 名）", VIDEO2]],
   "ul_title": "两集片尾列出的 资料出处",
   "ul": [
     "英伟达官网 / 官方规格（RTX 5090、DGX Spark、H100、H200、B300、Rubin）",
     "AMD 官方（MI355X）· Meta 官方博客",
     "快科技 2026-12-07、12-08（新浪科技转载）",
     "腾讯新闻 2026-05-22 · 新浪财经 2026-04-09",
     "Hardware Busters 2026-10-02 · Wccftech 2026-08-12",
     "Tom's Hardware 2026-08-21（H200 进中国）· Tom's Hardware（B300 规格）",
     "IntuitionLabs 2026-12-03（价格、租用价）",
     "Thunder Compute 2026-12（Rubin、昇腾还差参数）",
   ]},
 "footer": ["原视频：治愈退休君 · 微信视频号, 2026-12-15 / 12-16", "分析：ffmpeg · rea-video"],
 "srcnote": "原视频与画面的权利归频道 治愈退休君所有。本页为引用性拆解笔记，不托管原 mp4。",
},
"ja": {
 "title": "GPU ランキング TOP 10 · 完全版 — 大規模モデル基準で 1〜10 位（WeChat 動画の解剖）",
 "desc": "治愈退休君の WeChat 動画 2 本の解剖：大規模モデル（VRAM・帯域・演算）で並べた GPU 1〜10 位 — 上編 10〜6 位（2026-12-15）＋下編 5〜1 位（2026-12-16）、画面の数値・価格・高品質 SVG グラフィック。",
 "kicker": "動画解剖ノート · WeChat 動画",
 "cta": "1〜10 位の比較を見る",
 "h1a": "ゲームではなく、",
 "h1b": "大規模モデルで並べた",
 "h1e": "GPU TOP 10 · 1〜10 位",
 "lede": "中国語チャンネル「治愈退休君」の 2 本、合計 7 分 58 秒。大規模モデルを動かす力（VRAM・帯域・演算）で GPU を 10 位から 1 位まで 1 製品ずつ分解する。上編（10〜6 位）は RTX 5090 から H100 まで、下編（5〜1 位）は 昇腾 950DT → H200 → AMD MI355X → B300 → Rubin。最終順位：1 Rubin、2 B300、3 MI355X、4 H200、5 昇腾 950DT ／ 6 H100、7 昇腾 910C、8 RTX PRO 6000、9 DGX Spark、10 RTX 5090。",
 "meta": {"src": "元動画", "pub": "公開", "sub": "対象"},
 "subjects": "WeChat 動画 · 治愈退休君 · GPU TOP 10 上編（10〜6 位）＋下編（5〜1 位）",
 "toc_title": "目次",
 "toc": [["s1", "概要"], ["s2", "順位の基準"], ["scmp", "1〜10 位の比較"], ["s3", "上編 · 10〜6 位"], ["s3b", "下編 · 5〜1 位"], ["s4", "帯域・VRAM・価格"], ["s5", "画面構成"], ["s6", "限界"], ["s7", "上編 仕様・分解"], ["s7b", "下編 仕様・分解"], ["s8", "出典"]],
 "s1": {"h": "概要",
   "p": "黒に近い舞台に浮かぶ金色の 3D 分解図、左上の「第 N 名 + 製品名」、下部の大きな中国語字幕、間に数値カード。上編は「一张 RTX 5090，5 个月从 2 万涨到 5 万，可按跑大模型的能力排，它只能排第十」で始まり 10〜6 位、下編は「上期排第六的 H100…到了前五名，它连上场的资格都没有」で始まり 5〜1 位を扱う。エンディングの「今年前五」表：1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT。",
   "k": [["10 製品", "全順位 1〜10 位（2 本）"], ["22 TB/s", "Rubin — 5090 の 12 倍"], ["288 GB", "Rubin · B300 · MI355X 共通の VRAM"], ["16,000+", "H100 — Meta Llama 3.1 学習規模"]],
   "note": "数値は 2 本の画面カード・エンディングの出典リスト・ffprobe・rea-video の計測による。",
   "cover": ["f01.jpg", "00:04", "上編の冒頭 — RTX 5090 と 5 か月の価格チャート（¥50,000）"]},
 "s2": {"h": "順位の基準",
   "p": "動画は「機関のランキングではなく自分なりの並べ方（我自己的排法 · 不是机构榜单）」と明言する。基準は 2 本共通。01 显存多大 — 700 億パラメータのモデルは量子化後およそ 70 GB、それを載せられるか。02 显存多快 — 1 秒に運べるデータ量が回答生成の速さ（吐字快不快）を決める。03 算力 — 学習と同時接続を支える力。",
   "ul": [
     "01 显存多大 — 「700 亿参数 ≈ 70 GB（压缩后）」",
     "02 显存多快 — 「每秒搬多少数据 → 吐字快不快」",
     "03 算力 — 「训练模型、同时接很多人」"],
   "p2": "市場も「个人能买的卡（個人が買えるカード）」と「机房里的卡（サーバー室のカード）」に分け、同じ軸で比べる。概要欄には「排名看的不是打游戏，是显存、带宽和能不能多卡连起来」とある。下編のエンディングは「排完这十张，我的感受：1 先看显存 装不装得下 / 2 再看速度 搬得快不快 / 3 最后才是算力」と要約する。",
   "gallery": [
     ["f03.jpg", "00:34", "上編の基準 — 01 显存多大 / 02 显存多快"],
     ["f04.jpg", "00:50", "三つの基準と二つの市場区分"],
     ["p12.jpg", "03:32", "下編エンディング — 「今年前五」表と次回予告"]]},
 "scmp": {"h": "1〜10 位の一覧比較",
   "p": "2 本に出た 10 製品を第 1 位から第 10 位まで順に並べた。数値はすべて画面カードの記載、強みと違い・弱点は動画自身の比較表・カード・字幕から整理したもの。製品画像は各動画の元解像度のスチル（下編 1080×1920、上編 720×1280）。",
   "th": ["順位", "製品", "显存", "毎秒の転送量", "価格", "強み", "違い · 弱点"],
   "tr": [
     ["1", "Rubin（NVIDIA）", "288 GB · HBM4", "22 TB/s（5090 の 12 倍）", "非公開 · 非販売", "帯域 1 位 · 288 GB · 大口顧客と契約販売", "小売なし・価格非公開 · 2026 年（1 月投产→8 月出荷→10 月クラウド）"],
     ["2", "B300（NVIDIA）", "288 GB", "8 TB/s", "≈$53,800（≈¥37 万）", "今年最も使われた · 288 GB + 8 TB/s · 演算 1.5 倍（NVIDIA 公表）", "5090 約 7 枚分 · コンシューマ向けではない"],
     ["3", "AMD MI355X", "288 GB（H200 の 2 倍）", "画面表記なし", "AMD 非公開 · クラウド $8.6/h", "1 枚で 288 GB · Oracle クラウドの時間単価が安い", "ソフトウェアが弱点（作者の見方）· チップは 1 枚物ではない"],
     ["4", "H200（NVIDIA）", "141 GB", "画面表記なし", "$30k–40k（第三者）", "H100 と同じチップで VRAM 約 2 倍 · 米輸出許可後 字節・騰訊 各 ≈1 万枚", "前世代 · 第三者見積りの幅が大きい · 帯域カードなし"],
     ["5", "昇腾 950DT（Huawei）", "144 GB", "4 TB/s（H100 3.35 TB より速い）", "価格カードなし", "VRAM・帯域とも H100 級以上 · HBM 自社製造 · 1024 枚超ノード", "演算は H100 未満 · 今年第 4 四半期に発売予定"],
     ["6", "H100（NVIDIA）", "80 GB", "3.35 TB/s", "$25k–31k", "Meta Llama 3.1 で 16,000+ 枚の実績 · レンタルで最も一般的", "前世代（上編 10〜6 位）· 帯域は Rubin の 1/6.5"],
     ["7", "昇腾 910C（Huawei）", "画面表記なし", "画面表記なし", "华为未公開", "2 ダイを 1 パッケージに · NVIDIA の上位カードが買えない企業で多用", "数値カードなし（公開資料ベース）· 価格非公開"],
     ["8", "RTX PRO 6000（NVIDIA）", "画面表記なし", "画面表記なし", "$8,000→$16,000", "5090 と同じチップ · 基板の両面に配置", "同じチップで価格 2 倍（$8k→$16k）"],
     ["9", "DGX Spark · GB10（NVIDIA）", "128 GB（CPU/GPU 共用）", "273 GB/s", "—", "小さな筐体に 128 GB 共有メモリ", "273 GB/s は 5090 の 1/6.6 · モデル試用向きで多人数向けではない"],
     ["10", "RTX 5090（NVIDIA）", "32 GB", "1.8 TB/s", "¥50,000（5 か月で 2 万→5 万）", "コンシューマ最上位 · 個人でも買える", "VRAM 32 GB で最少 · 5 か月で 2.5 倍 · 品切れが多い"],
   ],
   "note": "強み・弱点は動画の比較表・字幕・カードの数値から整理。「画面表記なし」はその項目の数値カードが動画に無いことを意味する。",
   "cmp": [
     ["t01.jpg", "#1", "Rubin — 288 GB HBM4 · 22 TB/s（5090 の 12 倍）"],
     ["t02.jpg", "#2", "B300 — 288 GB · 8 TB/s · ≈$53,800"],
     ["t03.jpg", "#3", "AMD MI355X — 288 GB（H200 の 2 倍）"],
     ["t04.jpg", "#4", "H200 — 141 GB · H100 と同じチップ"],
     ["t05.jpg", "#5", "昇腾 950DT — 144 GB · 4 TB/s"],
     ["t06.jpg", "#6", "H100 — 80 GB · 3.35 TB/s"],
     ["t07.jpg", "#7", "昇腾 910C — 芯片 × 2"],
     ["t08.jpg", "#8", "RTX PRO 6000 — 5090 と同じチップ"],
     ["t09.jpg", "#9", "DGX Spark (GB10) — 128 GB · 273 GB/s"],
     ["t10.jpg", "#10", "RTX 5090 — 32 GB · 1.8 TB/s"]]},
 "s3": {"h": "上編 · 10〜6 位",
   "p": "上編（2026-12-15、4 分 21 秒、720×1280）。各製品は同じ型で紹介される。メーカーと一行説明のヘッダー、金色の分解図と 01/02 ラベル、下部字幕、そして数値カード。",
   "th": ["順位", "製品", "メーカー · 一行説明", "画面に出た数値と文言"],
   "tr": [
     ["10", "RTX 5090", "NVIDIA · 個人向けグラフィックカード", "显存 32 GB · 每秒 1.8 TB · 国内非官方渠道报价 ¥50,000（5 か月、快科技 2026-12-08）· 还经常买不到"],
     ["9", "DGX Spark (GB10)", "NVIDIA · 中のチップは GB10", "内存 128 GB CPU/GPU 共用 · 273 GB/s vs RTX 5090 1.8 TB/s · 适合 试模型 / 不适合 很多人一起用 · 装得下，但吐字慢"],
     ["8", "RTX PRO 6000", "NVIDIA · 5090 と同じチップ", "电路板正反两面都贴满了 · 首发价 ≈$8,000 → 2026 年 8 月の公式価格 $16,000（Wccftech 2026-08-12）"],
     ["7", "昇腾 910C", "Huawei · サーバー用アクセラレータ", "01 芯片 × 2 — 2 ダイを 1 パッケージに · 买不到英伟达高端卡的公司常用 · 価格は 华为未公开"],
     ["6", "H100", "NVIDIA · データセンターカード", "显存 80 GB · 帯域 3.35 TB/s vs RTX 5090 1.8 TB/s · Meta が Llama 3.1 最大モデルを 16,000+ 张 H100 で学習 · 上一代 · 租卡平台上最常见 · 新カード $25k–31k（IntuitionLabs 2026-12-03）"],
   ],
   "note": "中国語の引用は画面カードと字幕の原文どおり。価格・数値の出典日付は各カードの表記。",
   "strip": [
     ["f05.jpg", "01:00", "10 位 RTX 5090 — 分解図と 32 GB / 1.8 TB"],
     ["f07.jpg", "01:40", "9 位 DGX Spark — 128 GB CPU/GPU 共用"],
     ["f09.jpg", "02:20", "8 位 RTX PRO 6000 — 5090 と同じチップ"],
     ["f11.jpg", "02:58", "7 位 昇腾 910C — 芯片 × 2"],
     ["f13.jpg", "03:35", "6 位 H100 — Meta 16,000+ 枚"]]},
 "s3b": {"h": "下編 · 5〜1 位",
   "p": "下編（2026-12-16、3 分 37 秒、1080×1920）。同じ型で 5 位 昇腾 950DT、4 位 H200、3 位 AMD MI355X、2 位 B300、1 位 Rubin を順に扱う。下の製品画像はすべて動画から取得した実際のスチルで、表には画面に出た数字だけを載せた。",
   "th": ["順位", "製品", "メーカー · 一行説明", "画面に出た数値と文言"],
   "tr": [
     ["5", "昇腾 950DT", "Huawei · 今年第 4 四半期に発売予定", "显存 144 GB（H100 80 GB）· 每秒能搬 4 TB（H100 3.35 TB）· 算力 不如 H100 · 高帯域メモリ（HBM）は Huawei 自社製造 · 超ノード 1024 张 950DT 连在一起"],
     ["4", "H200", "NVIDIA · H100 と同じチップ", "显存 141 GB（H100 80 GB の約 1.8 倍）· 美国批了出口 → 字節 ≈1 万张 · 騰訊 ≈1 万张（Tom's Hardware 2026-08-21）· 第三者見積り $30k–40k（IntuitionLabs 2026-12-03）"],
     ["3", "AMD MI355X", "AMD · 売りは一言「大きい」", "显存 288 GB = H200 の 2 倍 · チップは 1 枚物ではない · AMD 公式 非公開 · Oracle クラウドで 1 枚 1 時間 ≈$8.6 · ハードは弱点でない / ソフトが弱点"],
     ["2", "B300", "NVIDIA · 今年最も使われた", "大型ダイ 2 個を高速直結して 1 チップに · 显存 288 GB · 每秒 8 TB · 演算 1.5 倍（NVIDIA 公表値）· ≈$53,800（≈¥37 万）— いまの 5090 約 7 枚分"],
     ["1", "Rubin (Vera Rubin)", "NVIDIA · 正式名 Vera Rubin", "01 显存 288 GB · HBM4 · 02 每秒 22 TB（5090 の 12 倍）· 2026 年：1 月投产 → 8 月大批出货 → 10 月底 Oracle クラウド開始（Thunder Compute 2026-12）· 非販売 · 大口顧客と契約のみ · 価格非公開"],
   ],
   "note": "下編エンディングの「今年前五」表（1 Rubin · 2 B300 · 3 MI355X · 4 H200 · 5 昇腾 950DT）と一致。950DT 超ノードカードは 1024 枚と表示し、倍率数字はカウントアニメーションのため引用していない。950DT に価格カードはない。",
   "strip": [
     ["p01.jpg", "00:28", "5 位 昇腾 950DT — Huawei · 今年第 4 四半期に発売予定"],
     ["p03.jpg", "01:10", "4 位 H200 — NVIDIA · H100 と同じチップ"],
     ["p05.jpg", "01:40", "3 位 AMD MI355X — 显存 288 GB · H200 の 2 倍"],
     ["p07.jpg", "02:22", "2 位 B300 — 显存 288 GB · 毎秒 8 TB"],
     ["p09.jpg", "02:54", "1 位 Rubin — 显存 288 GB HBM4 · 毎秒 22 TB"]]},
 "s4": {"h": "帯域・VRAM・価格",
   "p": "2 本が繰り返す軸は「显存多快（1 秒のデータ移動量）」と「显存多大（容量）」。上編は DGX Spark 273 GB/s・RTX 5090 1.8 TB/s・H100 3.35 TB/s を、下編は 昇腾 950DT 4 TB/s・B300 8 TB/s・Rubin 22 TB/s（5090 の 12 倍）を並べる。容量は 950DT 144 GB、H200 141 GB、MI355X・B300・Rubin 288 GB。700 億パラメータモデル（圧縮後 ≈70 GB）を基準線にしている。",
   "charts": ["speed", "memory"],
   "rows": [
     ["RTX 5090", "国内非公式ルートの見積り ¥50,000 — 5 か月で 2 万元から 5 万元へ（快科技 2026-12-08）"],
     ["RTX PRO 6000", "発売時 ≈$8,000 → 2026 年 8 月の公式価格 $16,000（Wccftech 2026-08-12）"],
     ["H100", "新カード（第三者見積り）$25k–31k（IntuitionLabs 2026-12-03）"],
     ["昇腾 950DT", "価格カードなし · 今年第 4 四半期に発売予定"],
     ["H200", "第三者見積り $30k–40k（IntuitionLabs 2026-12-03）· 米輸出許可後、字節・騰訊が各 ≈1 万枚"],
     ["AMD MI355X", "AMD 公式 非公開 · Oracle クラウド 1 枚 1 時間 ≈$8.6（IntuitionLabs 2026-12-03）"],
     ["B300", "≈$53,800（≈¥37 万、IntuitionLabs 2026-12-03・5090 は約 ¥7.9 万）— いまの 5090 約 7 枚分"],
     ["Rubin", "零售 不卖 · 大口顧客と契約のみ · 価格 没有公开（Thunder Compute 2026-12）"],
   ],
   "pcards": [
     ["RTX 5090", "¥50,000", "5 か月で 2 万→5 万 · 国内非公式ルート"],
     ["RTX PRO 6000", "$16,000", "2026 年 8 月の公式価格 · 発売時 $8,000"],
     ["H200", "$30k–40k", "第三者見積り · 米輸出許可後 字節・騰訊"],
     ["B300", "$53,800", "≈¥37 万 · いまの 5090 約 7 枚分"],
   ],
   "note": "数値は各カードの表記どおり。H200・MI355X・昇腾 910C・RTX PRO 6000 には VRAM 帯域のカードが無いためグラフでは空欄。価格は時点もルートも異なる引用なので、一枚の比較表ではなく引用リストとして読むのが妥当です。"},
 "s5": {"h": "画面構成",
   "p": "ほぼ黒の舞台に金色・銅色の金属質な 3D 分解図が浮かび、部品は上下に分かれる。主要部品には 01/02 のラベルと引き出し線。左上に順位・製品名・一行説明、下部中央に大きな中国語字幕、間に数値カードが入る。",
   "ul": [
     "冒頭 — RTX 5090 レンダー＋「国内非官方渠道报价 · 5 个月 ¥50,000」カード / 下編は H100 の振り返りカード（16,000+ 枚）で開始",
     "基準 — 3 枚の項目カード（显存多大·显存多快·算力）と個人/サーバー室の二区分",
     "製品パート — 金色の分解図＋01/02 ラベルと引き出し線＋左上「第 N 名」",
     "数値カード — 950DT vs H100 比較表・1024 枚超ノードのドット・H200 VRAM バー・字節/騰訊カード・MI355X「ハード/ソフト」カード・B300「演算 1.5 倍」バー・Rubin タイムラインと購入カード",
     "エンディング — 下編「今年前五」表と「明年的第一名，还会是英伟达吗？」の問い、続いて 资料出处 リスト"],
   "p2": "rea-video は上編を 12 ショット（平均 21.8 秒）、下編を 13 ショット（平均 16.6 秒）に分け、多くは固定カメラ＋ディゾルブ。下編は 1080×1920 になる。両方のエンディングに「画面里的显卡是 AI 生成的示意图，不是实拍」と記されている。",
   "strip": [
     ["f08.jpg", "02:00", "上編 9 位 DGX Spark — 273 GB vs 1.8 TB カード"],
     ["f10.jpg", "02:40", "上編 8 位 RTX PRO 6000 — $8,000 → $16,000 カード"],
     ["f14.jpg", "03:58", "上編 前五名の予告 — 5→1 クエスチョンマーク"],
     ["f15.jpg", "04:16", "上編エンディング — 出典リストと AI 模式図の注記"]],
   "strip2": [
     ["p01.jpg", "00:28", "下編 5 位 昇腾 950DT — 金色の分解図"],
     ["p04.jpg", "01:24", "下編 4 位 H200 — $30k–40k カード"],
     ["p07.jpg", "02:22", "下編 2 位 B300 — 显存 288 GB · 每秒 8 TB"],
     ["p09.jpg", "02:54", "下編 1 位 Rubin — 每秒 22 TB（5090 の 12 倍）"],
     ["p12.jpg", "03:32", "下編エンディング — 显卡 TOP 10 · 下集（5〜1 位）"]]},
 "s6": {"h": "限界",
   "p": "機関のベンチマークではなく、個人チャンネル独自の順位です。2 本とも動画自身がそう明記し、グラフィックも AI 生成の模式図だと書いています。",
   "ul": [
     "独自の順位 — エンディングに「排名是我自己的排法，不是机构榜单」",
     "AI の模式図 — 「画面里的显卡是 AI 生成的示意图，不是实拍」",
     "価格の条件が混在 — 国内非公式ルート、公式価格、第三者見積り、クラウド時間課金が並び、日付もさまざま",
     "公開資料に依拠 — 昇腾 950DT は「按华为公布的数字」で今年第 4 四半期発売、昇腾 910C は 华为未公开",
     "下編の条件付き数値 — B300 演算 1.5 倍は「按英伟达公布的数字」、Rubin 22 TB/s は「英伟达初步数据」、Rubin のタイムライン（1 月投产→8 月出荷→10 月クラウド）は Thunder Compute 引用",
     "主観・未確認 — MI355X「短板在软件」は「我自己的看法」、H200「美国批了出口 · 字节·腾讯 ≈1万张」は Tom's Hardware 引用",
     "自動分析の限界 — rea-video の制作手法比は画素統計ベース（VLM 未使用、上編 0.761 / 下編 0.724）で、制作者の言う「AI 模式図」とは分類の枠組みが異なる"],
   },
 "s7": {"h": "上編 仕様 · 分解",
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
 "s7b": {"h": "下編 仕様 · 分解",
   "rows": [
     ["長さ", "216.4 秒（3:37）"],
     ["解像度 · fps", "1080×1920（9:16）· 24fps"],
     ["コーデック · ビットレート", "H.264 + AAC ステレオ 48 kHz · 全体 約 350 kbps"],
     ["ファイルサイズ", "9.5 MB（9,476,473 バイト）"],
     ["公開", "2026-12-16 09:20 · WeChat 動画 · 治愈退休君"],
     ["字幕", "画面に焼き込まれた中国語字幕（独立トラックなし）"],
     ["元リンク", "weixin.qq.com/sph/AHCsiZntwd · AzyfG8JwNG（同一動画）"],
     ["リゾルバ表記", "「1080p」— 実ファイル 1080×1920"],
   ],
   "p2": "rea-video decompose（--no-stems --no-asr --no-ocr --no-packaging）：13 ショット（平均 16.6 秒）、混合制作 — コード/テンプレート 82%（10 ショット、177.5 秒）＋3D レンダー 15%（2 ショット、32.3 秒）＋静止画ズーム 3%（1 ショット、6.6 秒）、confidence 0.724。音声 55%（女性寄り約 271 Hz）、音楽あり約 132.5 BPM、未確認の効果音候補 41 件。",
   "chart": "mix2",
   "th2": ["#", "区間", "長さ", "推定"],
   "tr2": [
     ["01", "00:00–00:07", "6.6s", "静止画 + ズーム"],
     ["02", "00:07–00:09", "2.6s", "コード"],
     ["03", "00:09–00:46", "36.5s", "コード"],
     ["04", "00:46–00:46", "0.6s", "コード"],
     ["05", "00:46–00:55", "8.6s", "コード"],
     ["06", "00:55–01:30", "35.3s", "コード"],
     ["07", "01:30–02:07", "37.0s", "コード"],
     ["08", "02:07–02:40", "32.2s", "コード"],
     ["09", "02:40–02:42", "2.0s", "3D レンダー"],
     ["10", "02:42–03:12", "30.3s", "3D レンダー"],
     ["11", "03:12–03:21", "9.2s", "コード"],
     ["12", "03:21–03:30", "8.5s", "コード"],
     ["13", "03:30–03:36", "6.8s", "コード"],
   ]},
 "s8": {"h": "出典",
   "p": "2 本の動画と画面の権利はチャンネル 治愈退休君 に帰属します。本ページは数値と画面を引用した解剖ノートで、元 mp4 はホストしません。権利者の要請があれば削除します。",
   "p2": "分析：WeChat 動画の共有リンク解析（公開 API）· ffprobe · rea-video decompose · 画面カードとエンディングの出典リスト。SVG グラフと製品カードは画面の数値をベクターで描き直したもの。",
   "links": [["上編 — 显卡 TOP 10 · 上集（10〜6 位）", VIDEO], ["下編 — 显卡 TOP 10 · 下集（5〜1 位）", VIDEO2]],
   "ul_title": "2 本のエンディングに記された 资料出处",
   "ul": [
     "英伟达官网 / 公式仕様（RTX 5090、DGX Spark、H100、H200、B300、Rubin）",
     "AMD 官方（MI355X）· Meta 官方博客",
     "快科技 2026-12-07、12-08（新浪科技転載）",
     "腾讯新闻 2026-05-22 · 新浪财经 2026-04-09",
     "Hardware Busters 2026-10-02 · Wccftech 2026-08-12",
     "Tom's Hardware 2026-08-21（H200 進中国）· Tom's Hardware（B300 仕様）",
     "IntuitionLabs 2026-12-03（価格、レンタル料）",
     "Thunder Compute 2026-12（Rubin、昇騰のパラメータ）",
   ]},
 "footer": ["元動画：治愈退休君 · WeChat 動画, 2026-12-15 / 12-16", "分析：ffmpeg · rea-video"],
 "srcnote": "元動画と画面の権利はチャンネル 治愈退休君 にあります。引用目的の解剖ノートで、元 mp4 は配布しません。",
},
}

SECTIONS = ["s1", "s2", "scmp", "s3", "s3b", "s4", "s5", "s6", "s7", "s7b", "s8"]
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



def svg_pair(pre, lang, cid, alt, width, height):
    a = esc(alt)
    return (f'<img class="svg-light" src="{pre}assets/svg_light/{lang}/{cid}.svg" alt="{a}" width="{width}" height="{height}">'
            f'<img class="svg-dark" src="{pre}assets/svg_dark/{lang}/{cid}.svg" alt="{a}" width="{width}" height="{height}">')


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="light">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">')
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
    w.append(f'<p class="hero-cta"><a class="fx-cta" href="#scmp" data-cta>{esc(t["cta"])} <span aria-hidden="true">↓</span></a></p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{esc(AUTHOR)}<br>微信视频号 · 2026-12-15 / 12-16</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>4:21 + 3:37<br>720×1280 · 1080×1920</dd>')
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
            w.append(f'<figure>{svg_pair(pre, lang, "ranking", "ranking", 1600, 1240)}'
                     f'<figcaption><b>{CHART_CAPTION[lang]}</b> {esc(s["h"])}</figcaption></figure>')
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "ul" in s:
            if s.get("ul_title"):
                w.append(f'<h3>{esc(s["ul_title"])}</h3>')
            w.append('<ul>' + "".join(f'<li>{esc(x)}</li>' for x in s["ul"]) + '</ul>')
        if "rows" in s:
            w.append(table(s["rows"], cls="plain"))
        if "pcards" in s:
            w.append('<div class="fx-prices">')
            for name, price, note in s["pcards"]:
                w.append('<article class="fx-price-card"><div class="fx-tilt">'
                         '<div class="fx-sheen" aria-hidden="true"></div>'
                         f'<span class="fx-plan">{esc(name)}</span>'
                         f'<strong class="fx-amount">{esc(price)}</strong>'
                         f'<span class="fx-pnote">{esc(note)}</span>'
                         '</div></article>')
            w.append('</div>')
        if "p2" in s and s["p2"]:
            w.append(f'<p>{esc(s["p2"])}</p>')
        charts = s.get("charts") or ([s["chart"]] if "chart" in s else [])
        for cid in charts:
            w.append(f'<figure>{svg_pair(pre, lang, cid, s["h"], 1600, 900)}'
                     f'<figcaption><b>{CHART_CAPTION[lang]}</b> {esc(s["h"])}</figcaption></figure>')
        if "note" in s and key != "s1":
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "gallery" in s:
            w.append(figures(s["gallery"], pre, "vgrid"))
        if "strip" in s:
            w.append(figures(s["strip"], pre, "vstrip"))
        if "strip2" in s:
            w.append(figures(s["strip2"], pre, "vstrip"))
        if "cmp" in s:
            w.append(figures(s["cmp"], pre, "cmpgrid"))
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
    w.append(f'<script src="{pre}fx.js" defer></script>')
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
