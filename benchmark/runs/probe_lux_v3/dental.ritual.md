# Fork ritual — 미학치과 (probe_lux_v3/dental.html)

> **Candidate 1 (instinct):** warm editorial luxury — display `Nanum Myeongjo(세리프 디스플레이)` / bg `#F7F3EA` + accent `#B8860B` / layout `크림 배경 중앙 세리프 헤드라인 + 비대칭 2단 에디토리얼`
> **Candidate 2 (different family):** art deco/geometric — display `Cinzel + Song Myung` / bg `#0F2B24` + accent `#C9A45C` / layout `동판 명패(plaque) 축: 이중 금선 프레임 히어로 → 약력 원장(ledger) → 금선 3연판(triptych) 시술 스펙표 → 신청서 카드 → 안내판`
> **Candidate 3 (different family):** print-economic/document — display `Nanum Myeongjo + IBM Plex Sans KR` / bg `#F2EFE6`(문서지, 패밀리 구조적) + accent `#7A1F1F` / layout `진료안내서 문서: 조항 번호 + 밀도 높은 비용/시간 표 + 인감 스탬프`
> **Fit scores (this brief, this audience):** C1 `5/10` · C2 `9/10` · C3 `7/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `med` · C3 `low`
> **Building:** `Candidate 2 — art deco/geometric` — 40–60대에게 '명패·현판·증서'의 조형 언어는 곧 신뢰이며, 옻칠 녹색 + 샴페인 골드의 각인(engraved) 기하는 크림 에디토리얼 디폴트 없이 프리미엄을 물성으로 전달한다.

Notes:
- "고급스럽고 세련된 프리미엄" = 품질 요구로 해석. 에디토리얼(크림+세리프) 디폴트 금지 규칙 준수 — C1은 정직하게 기록하되 anti-default로 탈락.
- 시술 3종은 아이콘 카드 그리드가 아니라 금선으로 구획한 3연판(triptych) + 점선 리더(leader) 스펙 원장(ledger)으로 구성.
- 모션: 히어로 1회 오케스트레이션 로드 + 섹션은 금선 draw/opacity만 (fadeInUp 전면 사용 금지 tell 회피).
- 섹션 라벨은 '헤딩 위 eyebrow'가 아니라 헤딩 아래 금선 안에 각인하는 장치로 반전.

# Post-implementation self-audit (TELLS.md full scan)

Scanned every entry in TELLS.md against the built page:

- Typography: no Inter-family sans anywhere (전부 세리프: Cinzel / Song Myung / Noto Serif KR); no Playfair·Fraunces×geometric-sans pairing; 섹션 라벨은 헤딩 **아래** 금선 안 각인으로 반전 (eyebrow-above-every-heading 패턴 아님); 히어로는 clamp(2.15rem→3.9rem) 수준의 절제된 스택.
- Color: no purple/rainbow gradient; not black+neon; **no backdrop-filter anywhere**; 페이지 바탕은 크림이 아닌 옻칠 녹색 #0F2B24 (아이보리는 인레이 판재로만); no Tailwind neutrals.
- Layout: 명패 프레임 히어로(로고 스트립 없음) → 원장 ledger → 금선 triptych + 점선 리더 스펙표 → 아이보리 신청서 → 안내판. 벤토 없음, 후기/로고/3티어 프라이싱 없음, 헤더는 솔리드(블러 없음).
- Component: border-radius 0 전면; rgba 헤어라인 대신 커밋된 골드/그린 실선; hover scale/glow 없음; 아바타 후기 카드 없음.
- Motion: 히어로 1회 오케스트레이션 로드만; 섹션은 opacity + 금선 draw (fadeInUp/stagger 전면 사용 없음); 카운트업·마퀴 없음.
- Copy: 한국어 실제 병원 카피, SaaS 문구·별점·"No credit card" 없음.
- Editorial/magazine signature: 해당 없음 (art deco/engraved family).

Verified in a real browser (headless Chrome + CDP):
- computed body background = rgb(15,43,36) = #0F2B24 (committed hex)
- computed H1 font-family = "Song Myung" (loaded: Cinzel ✓ Song Myung ✓ Noto Serif KR ✓)
- form: empty-submit → 3 inline errors; fill+submit → success plaque; phone auto-format 010-1234-5678 ✓
- 375px: no horizontal overflow, fixed call bar active, all reveals fire (threshold 0 + rootMargin)

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#0F2B24` ok; display `Song Myung (+Cinzel latin)` ok; primitive `engraved plaque axis: framed hero plaque → credential ledger → gold-ruled triptych w/ spec ledgers → ivory application card → information plates` ok
