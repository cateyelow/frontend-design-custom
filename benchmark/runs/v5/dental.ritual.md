# dental.html — 미학치과 (강남역 임플란트) · skill_v5 run

## Commitment ritual

> **Aesthetic direction:** 병원 웨이파인딩 사이니지 시스템 — 밝은 표면 위 플랫 컬러블로킹, '층별 안내판' 문법 (rejected: 에디토리얼 세리프 브로슈어, 다크 인스트루먼트 패널)
> **Display font:** Do Hyeon (BM 도현 — 아크릴 컷팅 간판 유래 서체) — **Body:** IBM Plex Sans KR
> **Color spine:** base `#EFF4F0` (녹색 기운의 종이 흰색; 구조색은 동일 색상군 심녹 `#0F5F4A`) + accent `#F0A32B` (접수창구 앰버 — 1차 CTA 전용, 도장 면적 10% 미만)
> **Layout primitive:** 병원 층별 안내판 — 풀블리드 사이니지 밴드 + 좌측 인덱스 레일(원형 번호 배지, 3px 괘선), 카드·라운드·그림자 없음
> **Why this fits:** 40–60대 환자와 보호자는 병원 안내판의 문법(큰 글자, 고대비, 번호 위계)을 이미 '신뢰할 수 있는 기관'의 형태로 학습하고 있어, 그 문법 자체가 전환 장치가 된다.
> **Research anchors:** (1) 의료시설 웨이파인딩 표준 — 글자·배경 밝기차 70%+, 밝은 바탕 위 어두운 글자, 본문 대형화 (healthfacilityguidelines.com / ADA signage) → ink `#12221C` on `#EFF4F0`, 본문 18px, 타깃 ≥44px; (2) Vignelli·Noorda NYCTA Graphics Standards Manual — 모듈 조립식 사이니지·원형 노선 배지·"unit system scrupulously adhered" → 8px 모듈 스페이싱(`--mod`), 섹션 원형 인덱스 배지, 지하철 노선 배지(2호선 녹색·신분당 적색)를 오시는 길에 실사용; (3) BM 도현체 — 아크릴판을 자로 컷팅한 옛 간판에서 온 서체 (woowahan/산돌 스토리) → 디스플레이 전용 + 0px radius 플랫 절단 기하; (4) Material M3 emphasized-decelerate `cubic-bezier(0.05, 0.7, 0.1, 1.0)`, 400–500ms (m3.material.io motion tokens) → 히어로 안내판 행 스태거 진입 1회만, 스크롤 페이드 전면 금지

## Post-implementation self-audit

> **AI-tell audit:** PASS — tells matched: none; bg `#EFF4F0` ok (computed `rgb(239, 244, 240)`); display `Do Hyeon` ok (`document.fonts.check` true, computed on `h1`); primitive `층별 안내판 — 풀블리드 밴드 + 좌측 인덱스 레일` ok; kr-wrap ok (`word-break: keep-all` + `overflow-wrap: break-word` on body, `text-wrap: balance` headings, 어절 중간 줄바꿈 없음); display-wrap ok (1440px에서 fragmented display word 0건); fold-cta ok (`.desk-cta` top 432 / bottom 516 @1440×900, 헤더 CTA·전화 플레이트 동시 노출, 폴드 내 빈 영역 없음 — trust strip top 887); anchors implemented [70%+ 대비·18px 본문·44px+ 타깃, 8px 모듈 + 원형 배지 + 노선 배지, Do Hyeon 플랫 사이니지, `cubic-bezier(0.05,0.7,0.1,1)` 450ms 히어로 스태거]

검증 방식: 격리 headless Chromium(Playwright)으로 computed style·기하·폼 플로우(제출→접수 티켓, 검증 오류 3필드)·모바일 390px 가로 오버플로 0 확인.
