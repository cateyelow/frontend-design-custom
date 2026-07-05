# CargoFlow — skill_v5 run · commitment ritual + final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** industrial container-yard utilitarian — flat asymmetric color blocking, signage-grade type, zero radius, zero elevation (rejected: dark logistics-terminal instrument panel, editorial premium-SaaS)
> **Display font:** Saira Condensed (+ Saira Stencil One for container-marking accents) — **Body:** IBM Plex Sans, data in IBM Plex Mono
> **Color spine:** base `#E9EDF1` galvanized steel-gray with ink `#16222D` + accent `#FF4F00` International Orange (FS 595 #12197), kept under ~10% of painted surface
> **Layout primitive:** full-bleed stacked "container bands" butted together with 3px ink rules — every section a hard-edged block carrying an ISO-6346-style marking plate, interiors ruled like bill-of-lading form grids
> **Why this fits:** logistics ops managers at exporters live inside container codes, manifests and customs boxes — the site borrows the exact visual system of the freight they manage, in daylight, so the software reads as native to the yard rather than to a startup deck.
> **Research anchors:** ISO 6346 container marking — owner code (4 letters ending U) + serial + boxed check digit, used as section indices and shipment refs; Otl Aicher, München 1972 — pictograms built on an orthogonal coordinate grid, flat color as coding not decoration; International Orange (Aerospace) `#FF4F00`, Federal Standard 595 #12197, single scarce accent; Material M3 emphasized-decelerate `cubic-bezier(0.05, 0.7, 0.1, 1.0)` at 400–500ms for the board-row load-in stagger and stamp moments

Research sources: [ISO 6346 — Wikipedia](https://en.wikipedia.org/wiki/ISO_6346), [ISO 6346:2022](https://www.iso.org/standard/83558.html), [Otl Aicher pictograms](https://www.piktogramm.de/en/), [Otl Aicher — Wikipedia](https://en.wikipedia.org/wiki/Otl_Aicher), [International orange — Wikipedia](https://en.wikipedia.org/wiki/International_orange), [International Orange (Aerospace) #FF4F00](https://www.color-name.com/international-orange-aerospace.color), [M3 easing & duration tokens](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs)

## Verification evidence (headless render + computed styles, 1440×900)

- computed `body` background: `rgb(233, 237, 241)` = committed `#E9EDF1`
- computed `h1` font-family: `"Saira Condensed", sans-serif`; `document.fonts.check` true for Saira Condensed 700, Saira Stencil One, IBM Plex Mono
- primary CTA (`REQUEST A QUOTE`, links to #quote form) bounding box top 507 / bottom 578 — inside first 1440×900 viewport; first viewport fills canvas (headline block + yard stack + facts + manifest strip)
- no heading with `scrollWidth > clientWidth` — no display word fragmented at 1440px; h1 `overflow-wrap: normal`, `text-wrap: balance`
- no Korean copy on page → kr-wrap n/a

## Final audit emit

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#E9EDF1` ok; display `Saira Condensed` ok; primitive `full-bleed stacked container bands with ISO-6346 marking plates, ruled form interiors` ok; kr-wrap `n/a`; display-wrap ok; fold-cta `ok`; anchors implemented `ISO 6346 marking plates + boxed check digits (.marking, .ref .cd); Aicher orthogonal-grid SVG pictograms (mode icons, form tiles); International Orange #FF4F00 as scarce --accent; M3 emphasized-decelerate cubic-bezier(0.05,0.7,0.1,1) as --ease-dec on row slide / container drop / placard stamp / doc wipe`
