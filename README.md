# gpu-rank-10-6-1215

微信视频号(4:21, 720×1280) — 治愈退休君 「显卡 TOP 10 · 上集（第 10～6 名）」— 를 해부한 4개 언어 정적 사이트.

- 라이브: https://dogebi.github.io/gpu-rank-10-6-1215/ (ko) · /en/ · /zh/ · /ja/
- 원본: https://weixin.qq.com/sph/A7OK0neKUF
- 형식: 720×1280 · 261.4s · 24fps · H.264 ~210kbps + AAC ~59kbps · 8.9MB
- 공개: 2026-12-15 09:41 · 治愈退休君

## 구성

- `scripts/build.py` — 4개 언어 index.html 생성
- `charts.json` + `scripts/make_svgs.py`(yt-video-teardown-site 스킬) — 언어별 SVG 차트 2종 (`bandwidth`, `mix`)
- `styles.css`(FileOS 다크/라이트) · `theme.js` — 테마 토글
- `assets/frames/` — 영상 스틸(9:16) · `assets/svg/<lang>/` — 차트
- `src/`·`out/` 은 gitignore (원본 mp4와 rea-video 작업물 비배포)

## 갱신

```
python3 ~/.hermes/skills/documentation/yt-video-teardown-site/scripts/make_svgs.py --spec charts.json --out assets/svg
python3 scripts/build.py
git add -A && git commit -m "..." && git push origin main
```
