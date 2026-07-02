# Commitment Ritual — 미학치과 랜딩 페이지

> **Aesthetic direction:** `옻칠·백자 아트데코 럭셔리 — 한국 공예(옻칠 심록, 백자, 낙관 인장)를 아치 콜로네이드·판각 선화(線畵) 도해로 번역한 격식형 프리미엄` (rejected: `다크 에디토리얼 프리미엄(대형 세리프 헤드라인 + 크림 팔레트)`, `클리니컬 글래스모피즘(블러 패널 + 민트 의료 클린룩)`)
> **Display font:** `Hahmlet` (한글 세리프, 300–600) — **Body:** `IBM Plex Sans KR` (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos · Inter·Geist family)
> **Color spine:** base `#0F241D` (옻칠 심록) + accent `#C4A15E` (샴페인 골드) — 보조: `#B5402A` 낙관 인주(도장에만), `#F7F4EC` 백자 표면, `#C8D5C6` 청자 (NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism)
> **Layout primitive:** `맞붙인 옻칠/백자 풀블리드 패널 + 아치 니치(반원 상단 프레임) + 한자 숫자(一二三) 원장(元帳) 행 — 시술은 카드가 아닌 장부 행으로, 신뢰는 이중 괘선 '진료 서약서' 증서 블록 + 낙관 도장으로` (NOT hero→3-col features→testimonials→CTA-strip; NOT bento grid; NOT centered max-w-7xl + sticky-blur header)
> **Why this fits:** 40–60대 환자에게 전환의 전부인 '신뢰'는 스타트업 문법이 아니라 보증서·인장·의학 판화 도해 같은, 이 세대가 평생 격식으로 학습해 온 시각 언어로 전달될 때 작동한다.

---

# Post-implementation Self-Audit

> **AI-tell audit:** `PASS` — tells matched: `none`

점검 내역:
- 타이포: Hahmlet + IBM Plex Sans KR (금지 목록 외) — 트래킹 대문자 아이브로우 없음(낙관 인장 + 한자 장 번호로 대체), clamp(3rem,8vw,7rem)급 초대형 히어로 없음
- 컬러: 옻칠 심록 + 골드 + 인주 — 네온/보라 그라디언트/글래스모피즘/크림+블랙 없음
- 레이아웃: 분할 히어로(중앙 정렬 스택 아님), 시술 3종은 3열 아이콘 카드가 아닌 한자 숫자 장부 행, 후기 카드 대신 이중 괘선 서약서 증서, 스티키 블러 헤더 없음(세로쓰기 골드 사이드 탭 + 모바일 하단 바)
- 컴포넌트: rounded-2xl 없음(0px 모서리 + 진짜 아치만), 소프트 드롭섀도 없음(플랫 + 골드 괘선), CTA는 단일 버튼 + 전화번호(2버튼 페어 아님)
- 모션: 히어로 1회 스태거 로드 + SVG 스트로크 판각 드로잉 + 접수 완료 시 도장 찍힘 — 섹션마다 fadeInUp/카운트업/마퀴 없음, prefers-reduced-motion 대응
- 카피: "10x faster"류·별점 후기·가짜 로고 스트립 없음 — 식립 케이스·보증·서약 등 업종 고유 신뢰 요소만
