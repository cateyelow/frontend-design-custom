# dental.html — commitment ritual & final audit (v4)

## Commitment ritual

> **Aesthetic direction:** 공공 안내판(public-information) 사인 시스템 — 병원 복도 안내판의 문법: 풀블리드 컬러 밴드, 제로 엘리베이션, 두꺼운 룰, 표 기반 고밀도 정보 (rejected: editorial 세리프 매거진, 메디컬-스타트업 글래스모피즘)
> **Display font:** Gothic A1 Black (900) — **Body:** Gothic A1 (400/500/700) — 단일 패밀리 9웨이트 시스템, Aicher가 Univers 하나로 뮌헨 전체를 조판한 방식
> **Color spine:** base `#0E4A3C` (딥 클리닉 그린, body 배경) + accent `#F6B21B` (사인보드 마리골드 — 포커스·전화번호·접수 버튼에만, 도장 면적 10% 미만)
> **Layout primitive:** 초록 벽(body) 위에 번호 코드가 붙은 종이 사인 플레이트를 세로로 적층 — 히어로가 곧 층별 안내판(디렉토리 보드)이고 각 행이 섹션 앵커
> **Why this fits:** 40–60대 환자에게 관공서·병원 안내판의 문법(큰 글자, 번호 코드, 표, 장식 없음)은 두 초 안에 읽히고, 신뢰가 전환의 전부인 업종에서 장식 대신 근거(경력 표·비용 기준표·서면 견적)를 전면에 세운다
> **Research anchors:** ① Aicher 뮌헨 1972 — 균일 스트로크 픽토그램(48px 모듈러 그리드, stroke 2.5 고정) + 플랫 컬러 밴드 시스템 ② NHS service manual — 본문 19px(모바일 16px), 터치 타깃 ≥44px(입력창 64px) ③ Material 3 emphasized `cubic-bezier(0.2, 0, 0, 1)` 500ms 로드 스태거(100ms) / standard `cubic-bezier(0.4, 0, 0.2, 1)` 200ms 마이크로 인터랙션

## Final audit

> **AI-tell audit:** PASS — tells matched: none; bg `#0E4A3C` ok (computed `rgb(14, 74, 60)`); display Gothic A1 (900) ok (computed on `.hero h1`, `document.fonts.check` true); primitive 초록 벽 위 종이 사인 플레이트 세로 적층 + 히어로 디렉토리 보드 ok; kr-wrap ok (`keep-all` + `break-word` computed, headings `balance`); anchors implemented: Aicher 균일 스트로크 픽토그램(stroke 2.5 고정, 48px 모듈러 그리드)·플랫 컬러 밴드, NHS 본문 19px/모바일 16px·터치 타깃 ≥44px(입력 64px/버튼 68px/디렉토리 행 80px 측정), M3 emphasized `cubic-bezier(0.2,0,0,1)` 500ms·100ms 스태거 / standard `cubic-bezier(0.4,0,0.2,1)` 200ms
