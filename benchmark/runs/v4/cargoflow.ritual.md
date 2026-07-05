# CargoFlow — skill_v4 run · commitment ritual & final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** industrial shipping-document utilitarian — a master bill-of-lading ledger crossed with a Solari departure board (rejected: cyberpunk/terminal dark-neon dashboard, editorial magazine)
> **Display font:** Barlow Condensed (700, uppercase) — **Body:** IBM Plex Sans; data in IBM Plex Mono; container stencils in Saira Stencil One
> **Color spine:** base `#EEF1F2` (pale steel paper, hue 200) + accent `#E8500A` (international signal orange); ink `#16232B` — no gradients, no glass, zero elevation
> **Layout primitive:** full-bleed numbered waybill boxes divided by hard 2px ink rules inside one printed-form frame, Unigrid black bands top and bottom
> **Why this fits:** logistics ops managers at mid-size exporters live inside B/L forms, container stencils and port departure boards — the page speaks their paperwork's native language instead of generic SaaS gloss.
> **Research anchors:** (1) Solari di Udine split-flap boards (Gino Valle, Compasso d'Oro 1956) — white-on-black one-glyph-per-flap cells with a horizontal split line; implemented as per-character board tiles with a 50% split rule and staggered character-cycling reveal. (2) Vignelli / NPS Unigrid (1977) — full-width black identification bands top and bottom, rigid modular panels separated by visible rules; implemented as the header/footer bands and the 2px ruled box grid. (3) Overshoot "back" easing `cubic-bezier(0.18, 0.89, 0.32, 1.28)` (~28% overshoot; interactions ≤300ms, reveals 400–500ms) — used for the rubber-stamp certification seals and the quote-form RECEIVED stamp.

Research sources: Split-flap display — Wikipedia; Oat Foundry, "What is a Solari Board?"; Unigrids — Wikipedia; NPS Harpers Ferry Center, "A Brief History of the Unigrid"; CSS-Tricks, "Advanced CSS Animation Using cubic-bezier()".

## Post-implementation self-audit (verified in browser, computed values)

- Computed `body` background: `rgb(238, 241, 242)` = committed `#EEF1F2` — ok
- Computed font on largest heading (`#h-manifest`): `"Barlow Condensed", sans-serif` at 94.4px, `document.fonts.check` true for Barlow Condensed / IBM Plex Mono / IBM Plex Sans / Saira Stencil One — ok
- Section structure: Unigrid band → port strip → Box 01 manifest → Box 02 Solari board → Box 03 document facsimiles → Box 04 waybill quote form → Box 05 stamp seals → Unigrid band — matches committed primitive, not hero→cards→testimonials→CTA
- No Korean copy on page — kr-wrap n/a
- 390px viewport: zero horizontal overflow (offender scan clean after seal-width fix); board scrolls inside its own container
- Form exercised end-to-end: invalid submit focuses first empty field, valid submit fires RECEIVED stamp (overshoot keyframe) and files a reference
- No page-level console errors

> **AI-tell audit:** PASS — tells matched: none; bg `#EEF1F2` ok; display `Barlow Condensed` ok; primitive `full-bleed numbered waybill boxes + Unigrid bands` ok; kr-wrap `n/a`; anchors implemented `Solari split-flap tiles (cycling reveal + 50% split line), Unigrid black bands + 2px ruled panels, overshoot stamp easing cubic-bezier(0.18, 0.89, 0.32, 1.28)`
