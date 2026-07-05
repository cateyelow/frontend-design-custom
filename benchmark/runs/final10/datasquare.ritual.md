# datasquare.html — commitment ritual & final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** 도시 대중교통 사이니지/웨이파인딩 시스템 — 플랫 컬러보드, 노선 배지 분류, 전광판식 데이터 행 (rejected: monospace dev-tool 터미널, neo-brutalist 포스터)
> **Display font:** Black Han Sans — **Body:** IBM Plex Sans KR (+ IBM Plex Mono 숫자/코드 전용)
> **Color spine:** base `#14418b` (사이니지 코발트) + accent `#ffb400` (안전 옐로) — 카테고리 노선색은 장식이 아닌 데이터 색으로만 사용
> **Layout primitive:** 공유 컨테이너 없이 가장자리까지 맞붙는 풀블리드 사이니지 보드 스택, 각 보드는 역번호형 스테이션 코드로 구분, 데이터셋은 도착안내 전광판 행으로 렌더링
> **Why this fits:** 광역시 시민·기자·개발자 모두가 이미 신뢰하고 한눈에 읽는 유일한 시각 언어가 지하철 웨이파인딩이며, 시각표형 밀도 높은 행은 데이터셋을 훑는 실무 사용자에게 그대로 복무한다.

## Final audit (emitted after implementation; hard checks measured in headless Chromium)

> **AI-tell audit:** PASS — tells matched: none (VOL.19 월호 표기는 브리프가 요구한 '월간 데이터 스토리' 콘텐츠 자체이며 편집디자인 락업이 아님); bg `#14418b` ok (computed `rgb(20, 65, 139)`); display `Black Han Sans` ok (h1 computed font-family + `document.fonts.check` true); primitive `풀블리드 사이니지 보드 스택 + 스테이션 레일` ok (보드 배경 실측: cobalt → white → yellow → deep → white → ink, box-shadow 0건 · backdrop-filter 0건 · 가로 스크롤 없음 1440px/390px)

### 부속 검증 기록
- 차트 팔레트 `#2a5fc4` + `#b87400`: dataviz validate_palette.js 6개 체크 전부 PASS (light surface)
- 기능 실측: 카테고리 필터(교통 → 2건), 검색(심야 → 1건), 빈 상태 표출, API 키 발급(HBD-XXXX-XXXX-XXXX + 티켓 표시), 차트 호버 툴팁(01시 · 평균 7,940 명) 모두 동작
- 표준 모드 `CSS1Compat`, 데이터셋 행 12건, 차트 막대 6개, 콘솔 오류는 favicon 404뿐
