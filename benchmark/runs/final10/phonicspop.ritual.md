# PhonicsPop — Commitment Ritual & Final Audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** 캔디 컬러블록 토이 포스터 — 풀블리드 플랫 패널, 필(pill) 지오메트리, 하드 보더, 제로 엘리베이션 (rejected: claymorphism, hand-drawn/sketchy)
> **Display font:** Jua (한글 라운드 디스플레이) + Baloo 2 (라틴 파닉스 글자 타일 전용) — **Body:** Gowun Dodum
> **Color spine:** base `#FFD93B` + accent `#F2547D` (잉크 `#33272A`, 보조 패널 `#7FD1F0` / `#7BDCA0`)
> **Layout primitive:** 풀블리드 컬러블록 패널을 모서리끼리 맞붙인 구조 — 각 섹션이 독립된 포스터, 공유 중앙 컨테이너 없음
> **Why this fits:** 4–7세 아이의 놀이 에너지를 색 블록으로 그대로 보여주면서, 딱 떨어지는 패널 구조와 규칙적인 리듬이 한국 학부모에게 '체계 잡힌 커리큘럼'이라는 신뢰를 준다.

## Final audit (verified in a real browser via Playwright — computed styles, not source)

> **AI-tell audit:** PASS — tells matched: none; bg `#FFD93B` ok (computed `rgb(255, 217, 59)`); display `Jua` ok (computed on `h1`, `document.fonts.check` true); primitive `풀블리드 컬러블록 패널 맞붙임` ok (hero `#FFD93B` → lesson `#7FD1F0` → mascots `#7BDCA0` → dash `#33272A` → trial `#F2547D`, 공유 컨테이너 없음)

Hard-check evidence (headless Chrome, 1440×900 및 390×844):
- computed body background = `rgb(255, 217, 59)` = committed `#FFD93B`
- largest heading computed font-family = `Jua, sans-serif`; Jua/Gowun Dodum/Baloo 2(600–800) 모두 `document.fonts.check` true
- `box-shadow` 사용 요소 0개, `backdrop-filter` 사용 없음, hero CTA 1개, 가로 오버플로 없음(데스크톱·모바일)
- 인터랙션 스모크: 소리 합치기 버튼 → `= pop!` 출력, 무료체험 폼 제출 → 성공 상태 표시
