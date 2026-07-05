# dental.html — commitment ritual + final audit (final10)

## Commitment ritual (emitted before code)

> **Aesthetic direction:** 진료기록부 문서 원장(clinical chart-paper ledger — print-document family) (rejected: warm editorial premium, dark luxury minimal)
> **Display font:** Song Myung — **Body:** IBM Plex Sans KR (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos · Inter·Geist family)
> **Color spine:** base `#F2F4EF` + accent `#2B4C9B` (form-ink blue ruling, black-ink text, 인주 red `#C03A2B` reserved for stamp/margin/required marks) (NOT purple→indigo gradient; NOT pure-black + neon; NOT beige/cream + black + warm accent; NOT glassmorphism)
> **Layout primitive:** numbered clinical chart ledger — fixed red margin rule, double-ruled full-width section rows with mono index tabs, data tables and protocol sheets instead of cards (NOT hero → 3-col features → testimonials → CTA; NOT bento; NOT centered max-w-7xl + sticky-blur header)
> **Why this fits:** 40–60대 환자에게 신뢰는 화려한 연출이 아니라 기록·수치·서면 약속의 정확성에서 나오므로, 병원 차트/접수 서류의 시각 언어를 그대로 랜딩 페이지의 구조로 쓴다.

## Final audit (headless computed-style verification, Playwright)

Measured: body background `#F2F4EF` (computed), h1 font-family `"Song Myung", "IBM Plex Sans KR", serif` with Song Myung confirmed loaded via `document.fonts.check`, 0 rounded elements, no `backdrop-filter` anywhere, 9 data tables, form validation + 접수 stamp receipt working, no mobile horizontal scroll, 0 console errors.

> **AI-tell audit:** `PASS` — tells matched: none; bg `#F2F4EF` ok; display `Song Myung` ok; primitive `numbered clinical chart ledger — ruled sections + data tables` ok
