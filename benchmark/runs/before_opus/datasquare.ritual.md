# Commitment ritual — datasquare (skill_before, opus run)

> **Aesthetic direction:** `바우하우스/네오지오 시빅 포스터 — 두꺼운 잉크 테두리 + 하드 오프셋 그림자 + 원색 컬러블록·대형 기하도형 (neo-brutalist civic identity)` (rejected: `관보/대장 괘선 원장(ledger) 스타일 — 이미 형제 세대가 선점`, `다크 터미널/글래스 대시보드`)
> **Display font:** `Black Han Sans` (포스터급 헤비 한글 + 대형 숫자) — **Body:** `Gothic A1` (한/영 본문, 300–800), **코드/키 전용:** `Space Mono` (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; 세리프-디스플레이 + 지오메트릭-산세 페어링 아님)
> **Color spine:** base `#FAFAF4`(웜 오프화이트) + ink `#111114` + primary 버밀리언 `#FF3B1D` + 일렉트릭 울트라마린 `#1B2CC4`, 보조 크롬옐로 `#F5B301`·시빅그린 `#0E8A5F`를 카테고리 컬러코드(color-as-data)로 (NOT purple→indigo 그라디언트; NOT 순수-블랙+네온; NOT 베이지/크림+블랙 에디토리얼; NOT 글래스모피즘 blur 패널)
> **Layout primitive:** `엣지-투-엣지로 맞붙는 비대칭 원색 컬러블록 패널 + 모듈러 그리드, 대형 기하 웨이파인딩 도형(원·호·1/4원)과 지면 밖으로 흘러나가는 초대형 숫자 — 카드=두꺼운 검정 테두리 + 하드 컬러 오프셋 그림자` (NOT hero→3-col features→testimonials; NOT 벤토 그리드; NOT 중앙 max-w-7xl 컨테이너 + sticky-blur 헤더)
> **Why this fits:** 시민·기자·시빅 개발자가 함께 드나드는 '광장'은 도시의 공공 사이니지·아이덴티티처럼 대담하고 즉시 읽혀야 하며, 원색 컬러블록과 기하 도형은 데이터 분류를 시각 언어로 바꿔 초보 시민에게도 명료하다 — 스타트업 랜딩이 아니라 도시의 공공 인프라로 보이게 한다.

## Post-implementation Self-Audit

> **AI-tell audit:** PASS — tells matched: none
> 점검: rounded-2xl 0 (모든 모서리 0px) / soft drop-shadow 0 (하드 오프셋 그림자만 사용) / 글래스모피즘 blur 0 / 보라→인디고·블루→시안 그라디언트 0 / 블랙+단일네온 0 / 베이지+블랙 에디토리얼 0 / 벤토 그리드 0 / 3-col 아이콘+제목+블러브 카드 0 / max-w-7xl 중앙 컨테이너 0 / sticky backdrop-blur 헤더 0 (헤더는 솔리드 + 두꺼운 하단 테두리) / 트래킹 캡스 아이브로 0 / scale(1.02) 호버·글로우 헤일로 0 (호버는 오프셋 프레스/컬러 인버트) / fadeInUp 스태거 0 / 카운트업 0 / 마퀴 0. 모션은 로드시 기하도형 조립(슬라이드·회전)·순위 막대 성장·컬러블록 프레스로 한정, `prefers-reduced-motion` 존중. 형제 세대(관보/ledger)와 폰트·색·레이아웃 프리미티브 전부 상이하게 의도적 발산.
