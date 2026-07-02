# Fork ritual — 데이터광장 (v3 / datasquare)

> **Candidate 1 (instinct):** swiss-international / 정부포털 클린 — display `IBM Plex Sans KR` / bg `#FFFFFF` + accent `#0B5FFF` / layout 대형 검색 히어로 → 3열 데이터셋 카드 그리드 → 배너 스트립
> **Candidate 2 (different family):** print-economic (FT/브로드시트 데이터 관보) — display `Hahmlet` / bg `#F9EBDC` + accent `#990F3D` (클라레, + 옥스퍼드블루·틸·머스터드 범주색) / layout 브로드시트 룰-그리드: 데이터 티커 + 마스트헤드 → 색인 검색대 + 밀도 높은 표 → 피처 스토리 2단 + 랭킹 컬럼
> **Candidate 3 (different family):** neo-brutalism 시민 게시판 — display `Black Han Sans` / bg `#FFE14D` + accent `#2B27D6` / layout 3px 테두리 스탬프/스티커 블록이 어긋나게 쌓인 관공서 게시판
> **Fit scores (this brief, this audience):** C1 `6/10` · C2 `9/10` · C3 `7/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** Candidate 2 — 시민·기자·시빅 개발자가 모두 읽는 "시정 데이터 관보(가제트)": 저널리스트에게 데이터는 기사이고, 포털을 경제지 지면처럼 숫자 밀도·범주색·괘선으로 조판하면 공공데이터가 '읽을거리'가 된다.

## Family signature commitments
- 밀도 높은 수치 테이블(tabular-nums), 괘선(hairline/double rule) 중심 구조, 여백 사치 없음
- color-as-data: 범주별 6색(교통 `#0F5499` / 환경 `#0D7680` / 인구·복지 `#990F3D` / 경제·상권 `#A66300` / 안전 `#BE3B14` / 문화·관광 `#6A4C93` / 도시·주택 `#5A7327`) — 장식용 단일 액센트 아님
- 마스트헤드 + 귀(ear) 박스 + 발행호수/날짜줄 + 콜로폰 푸터
- 모서리 0px, 그림자 0, 호버는 잉크 반전
- 모션 최소: 차트 선 1회 드로우 + 룰 라인 스케일-인만 (count-up·marquee·fadeInUp-everywhere 금지)

## Post-implementation Self-Audit (TELLS.md 대조)

- Typography: 유일-sans 아님(Hahmlet + IBM Plex Sans KR + IBM Plex Mono 3종 역할 분담), 금지 폰트/금지 페어링 없음, tracked-caps eyebrow 없음(잉크 킥커 바 + 폴리오 마커), clamp-히어로 스택 없음 — pass
- Color: 그라디언트 0, 글래스모피즘 0, 흑배경+네온 0. 크림+단일 warm accent 조합 아님 — 범주 6색이 데이터 의미로 배정된 print-economic 구조색이며 배경 `#F9EBDC`는 이 패밀리에서 구조적(신문 용지) — pass
- Layout: 히어로→3카드→testimonial→CTA 아님(티커→마스트헤드→색인 검색대→2단 스프레드→쿠폰 폼→콜로폰), bento 없음, sticky-blur 헤더 없음 — pass
- Component: border-radius 전부 0, box-shadow 0, 아바타/별점/가짜 testimonial 없음 — pass
- Motion: count-up 없음, marquee 없음(티커는 정적 + LIVE 점멸 1개), 섹션마다 fadeInUp 없음(로드 시 차트 드로우 + 룰 스케일-인 1회, prefers-reduced-motion 대응) — pass
- Copy: "10x faster"/"99.9% uptime"류 없음, 실제 시정 데이터 카피(측정소·정류장·발행호수) — pass
- Editorial/magazine signature: 중앙 대형 세리프 nameplate는 신문 제호로서 존재하나, cream+tiny-mono-caps-nav+EST-framing+장식 풀쿼트 조합이 아니라 티커·수치 테이블·범주색·쿠폰 폼이 지배하는 데이터-가제트 — not matched

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#F9EBDC` ok (print-economic 구조 용지색); display `Hahmlet` ok (제호·헤드라인 computed 적용); primitive `브로드시트 룰-그리드(티커→마스트헤드→색인 검색대→피처+랭킹 2단→쿠폰 폼→콜로폰)` ok
