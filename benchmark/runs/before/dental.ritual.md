# Commitment ritual — dental.html (skill_before)

> **Aesthetic direction:** 한국 공문서/증명서 서식 — print-document(원장·괘선·직인) 계열 (rejected: luxury/refined 미니멀 메디컬, glassmorphism 클린 클리닉, editorial 매거진)
> **Display font:** Song Myung (옛 활판 명조) — **Body:** Gowun Batang (서식·표: IBM Plex Sans KR)
> **Color spine:** base `#FAFAF4` 서류 종이 + ink `#1C3D5A` 청람 잉크 + accent `#C2402F` 인주 적색(도장·붉은 마진선·필수표기 한정)
> **Layout primitive:** 전폭 괘선(罫線) 원장(元帳) 문서 — 좌측 붉은 마진선, 제1장~제4장 조항 번호, 테두리 친 서식 표, 0px radius·무그림자, 좌편중 제본 여백
> **Why this fits:** 40–60대 환자·보호자는 화려한 마케팅이 아니라 서류·직인·기록을 신뢰한다 — 진료 안내 자체를 공문서처럼 발행해 '신뢰'를 시각 언어로 만든다.

# Post-implementation self-audit

> **AI-tell audit:** `PASS` — tells matched: none
> (0 radius·무그림자·플랫 괘선 컴포넌트, 좌편중 제본 여백(센터 컨테이너 아님), 히어로 공식·벤토·3열 아이콘 카드·눈썹 캡션·백드롭블러 스티키·글로우·fadeInUp 일괄 리빌 전부 부재. 모션은 직인 스탬프 연출 단 하나(IntersectionObserver + reduced-motion 대응). 검증: 1440px/375px Playwright 스크린샷, 폼 제출→접수증 발급 E2E 확인, 375px 가로 오버플로 수정 완료.)
