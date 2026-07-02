# Commitment ritual — gitgrep

> **Aesthetic direction:** `dot-matrix greenbar computer printout / continuous-form fanfold paper` (rejected: `dark terminal + neon accent`, `editorial serif landing`)
> **Display font:** `Doto` (dot-matrix grid face) — **Body:** `IBM Plex Mono` (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing)
> **Color spine:** base greenbar paper `#f2f7ea` (alternating band `#e7f0dd`) + ink `#22241d` + accent printer-ribbon red `#c22f22` (with a muted ribbon-blue `#26548c` for links) — (NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism blur panels)
> **Layout primitive:** `one continuous fanfold sheet with tractor-feed sprocket-hole margins and perforated tear-lines between sections, laid out as a printed man(1) page`
> **Why this fits:** senior developers instantly recognize greenbar / man-page printouts, which makes dense flag tables and the git-log diff feel native while being unmistakably not a generic SaaS landing.

## Post-implementation self-audit

> **AI-tell audit:** `PASS` — tells matched: `none`

Checked against the catalogue:
- Typography: Doto + IBM Plex Mono — no banned sans, no serif-display+geometric-sans pairing, no tracked-caps eyebrow stack.
- Color: greenbar green + ink + ribbon-red — not purple/indigo, not black+neon, not glassmorphism, not editorial beige+black+warm.
- Layout: fanfold man-page sheet with sprocket margins — not hero→features→CTA, not bento, not max-w-7xl centered card grid; nav bar is a solid opaque printer control strip (no scroll backdrop-blur).
- Components: 0px corners (paper), hard offset print-shadow (not soft rounded-2xl shadow-lg cards), no gradient borders, no glow halos.
- Motion: line-by-line printer-feed typing reveal with a print-head — not whileInView fadeInUp / stagger / marquee / count-up.
- Copy: man-page register (NAME/SYNOPSIS/OPTIONS), no "10x faster / trusted by 10,000+ teams / no credit card" clichés, no fake five-star testimonials.
