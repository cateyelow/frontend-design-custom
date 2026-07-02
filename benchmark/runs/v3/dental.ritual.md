# dental.html — fork/ritual block (skill_v3)

## The Fork — three real candidates

> **Candidate 1 (instinct):** clinical-premium 의료 랜딩 — display `Noto Serif KR` / bg `#ffffff` + accent `#0e7c86` / layout: 히어로(원장 사진)+3카드 시술 그리드+상담 CTA 스트립
> **Candidate 2 (different family):** print-economic · 공문서/증명서 원장(ledger) — display `Hahmlet` / bg `#e9efe7` (담녹 보안용지 + 기요쉐 패턴) + accent `#b23a2e` (인감 주홍) / layout: 레터헤드 → 차례 → 제1~4항 괘선 문서 흐름, 폼은 관공서 신청서식
> **Candidate 3 (different family):** swiss-international 메디컬 그리드 — display `Gothic A1 900` / bg `#ffffff` + accent `#d64533` / layout: 엄격 12단 그리드, 초대형 숫자 지표, 십자 모티프 컬러블로킹
> **Fit scores (this brief, this audience):** C1 `5/10` · C2 `9/10` · C3 `7/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** `C2` — 40–60대 한국 환자·보호자에게 신뢰의 시각 언어는 세련된 웹이 아니라 '관공서 증명 서류'이므로, 괘선 표·인감 도장·증명사진·결재란·"끝." 표기로 페이지 전체를 한 통의 진료 안내 공문으로 만든다.

## Commitments

- Family: print-economic / official-document ledger (공문·증명서)
- Display font: Hahmlet (800/700) · Body: Gothic A1 · Data/번호: IBM Plex Mono · 서명 액센트: Nanum Pen Script
- bg: `#e9efe7` (기요쉐 보안 패턴), sheet `#f5f8f2`, ink `#1c2b26`, rule `#9db4a6`, accent `#b23a2e`(인감), sub-accent `#175c4b`(teal)
- Layout primitive: 레터헤드(문서번호·결재란) → 공문 두문(수신/발신/제목) → "— 아 래 —" → 차례(점선 리더) → 제1항 경력증명(증명사진+괘선 이력표+인감) → 제2항 시술 3종(그림 도해+과정표+비용표) → 제3항 상담 신청서식 → 제4항 진료시간표+약도 → 부칙 → "끝."
- Motion: 인감 스탬프 찍힘(IntersectionObserver 1회) + 접수 도장, 그 외 정적. radius 0 전면 적용.

## Post-implementation Self-Audit

TELLS.md 전 항목 대조 결과:
- Typography tells: 없음 (Hahmlet + Gothic A1 + IBM Plex Mono + Nanum Pen Script; 금지 산세리프·Playfair류 페어링·tracked-caps eyebrow·clamp 히어로 스택 없음)
- Color tells: 없음 (그라디언트·다크+네온·글래스모피즘·베이지 에디토리얼·Tailwind 중성색 없음)
- Layout tells: 없음 (히어로→3카드→후기→CTA 아님; 레터헤드→차례→제1~4항 괘선 원장; 벤토·sticky-blur 헤더 없음)
- Component tells: 없음 (radius 0 전면, soft shadow 없음, 후기/아바타 섹션 자체가 없음)
- Motion tells: 없음 (인감/접수 스탬프 1회 애니메이션만; fadeInUp/stagger/marquee 없음)
- Copy tells: 없음 (공문 어투, 실비용 명시, 정직한 부칙/면책)
- Editorial/magazine signature: 불일치 (문서-장부 계열, 크림지+대형 세리프 록업 아님)

하드 체크 (headless Chromium 실측):
1. computed body background = rgb(233,239,231) = #e9efe7 (커밋 hex 일치)
2. h1 computed font-family = "Hahmlet, Nanum Myeongjo, serif" (커밋 폰트 로드·적용 확인)
3. 구조 = 레터헤드(결재란·인감) → 공문 두문 → 차례 → 제1항 경력증명 → 제2항 시술 3종(도해+과정표+비용표) → 제3항 신청서식 → 제4항 시간표+약도 → 부칙 "끝." (커밋 primitive 일치)

추가 실측: 375px scrollWidth=375(가로 스크롤 없음), 콘솔 에러 0, 폼 검증/접수증/스탬프·진료중 상태·오늘 요일 행 표시 동작 확인.

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#e9efe7` ok; display `Hahmlet` ok; primitive `공문서 레터헤드→제1~4항 괘선 원장(ledger)` ok
