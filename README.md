# gpu-rank-10-6-1215

스타일: https://dogebi.github.io/ai-2027-clone/ 참조 — paper #ebf0ed · ink #13212a · teal accent #0c746f · head #8b2045, Georgia/Batang 세리프 제목 + system-ui 본문 + ui-monospace 라벨, 라이트 기본/다크 #111b22. 차트 SVG 6종×4언어×2테마(48장)는 `scripts/make_editorial_svgs.py`가 에디토리얼 디자인(세리프 제목·모노 라벨·teal 막대·카드 배경)으로 직접 생성(`assets/svg_light/`, `assets/svg_dark/`), 테마 토글 시 교체. (구 `make_light_svgs.py`는 초기 hex-recolor 버전)

微信视频号 2부작(4:21 + 3:37) — 治愈退休君 「显卡 TOP 10」上集(10~6위) + 下集(5~1위) — 를 해부한 4개 언어 정적 사이트.

- 라이브: https://dogebi.github.io/gpu-rank-10-6-1215/ (ko) · /en/ · /zh/ · /ja/
- 원본 1편: https://weixin.qq.com/sph/A7OK0neKUF (2026-12-15, 720×1280, 24fps, 8.9MB)
- 원본 2편: https://weixin.qq.com/sph/AHCsiZntwd · https://weixin.qq.com/sph/AzyfG8JwNG (동일 영상, sha256 일치) (2026-12-16, 1080×1920, 24fps, 9.5MB)

## 구성

- `scripts/build.py` — 4개 언어 index.html 생성 (10섹션: 1편/2편·차트·스펙)
- `scripts/make_gpu_svgs.py` — 고품질 SVG: `ranking`(1~10위 보드) · `speed`(대역폭 사다리) · `memory`(VRAM 사다리)
- 1~5위 제품 이미지 = 영상(AHCsiZntwd) 원본 해상도(1080×1920) 스틸 `assets/frames/p01..p12.jpg`
- 1→10위 비교 섹션(`scmp`): 대형 그리드(기존 `p09/p07/p05/p03/p01/f13/f11/f09/f07/f05.jpg` 재사용 — 중복 파일 없음) + 10행 비교표(강점·약점)
- `charts.json` + 스킬 `make_svgs.py` — `mix`(1편) · `mix2`(2편) 제작 혼합 차트
- `styles.css`(FileOS 다크/라이트) · `theme.js` — 테마 토글
- `fx.js` — 인터랙션 레이어: 페이지 페이드/슬라이드 전환(0.3s)·GPU 카드 쉐어드 엘리먼트 상세 오버레이·#s2 기준 3단계 핀 스크롤텔링·#scmp 카드 데스크톱 핀 가로 스크롤(모바일 세로 목록)·마그네틱 CTA(최대 10px)·데스크톱 원형 커서·요금 카드 3D 틸트(±10°)와 반사광·10개 카드 모두 열람 시 상단 컨페티 2초(모션 감소 시 생략)
- `assets/frames/` — 영상 스틸 · `assets/svg/<lang>/` — SVG
- `src/`·`out/`·`out2/` 은 gitignore (원본 mp4와 rea-video 작업물 비배포)

## 갱신

```
python3 scripts/make_gpu_svgs.py
python3 ~/.hermes/skills/documentation/yt-video-teardown-site/scripts/make_svgs.py --spec charts.json --out assets/svg
python3 scripts/build.py
git add -A && git commit -m "..." && git push origin main
```
