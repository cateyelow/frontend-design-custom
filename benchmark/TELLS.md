# AI Tell Catalogue — audit-time checklist only

Load this file ONLY at the audit step (Step 5). These patterns make output read as generated within two seconds. 2+ matches = FAIL.

**Typography tells**
- Sole sans-serif from {Inter, Geist, Satoshi, Manrope, Plus Jakarta Sans, DM Sans, Outfit, Space Grotesk, Roboto, Arial, system-ui} (system stack is allowed only for the Web 1.0 family, where it is the point)
- Display serif (Playfair, Fraunces, Instrument Serif, Tiempos, Reckless) paired with a geometric sans body
- Tracked-out uppercase eyebrow labels (10–12px, letter-spacing 0.15–0.25em) above every section heading
- clamp(3rem, 8vw, 7rem) hero display + thin subhead + tracked caps eyebrow stack

**Color tells**
- Purple→indigo, violet→fuchsia, blue→cyan, or any rainbow brand gradient
- #0a0a0a/#000 background + white text + single saturated neon accent
- Glassmorphism: backdrop-filter blur over translucent panels with hairline borders
- Beige/cream base + black ink + warm accent with a large serif display headline (the "warm editorial" stamp — the single most common AI default)
- Untouched Tailwind Slate/Zinc/Stone neutrals

**Layout tells**
- Hero formula: huge centered headline → subheadline → primary CTA + ghost CTA → grayscale logo strip
- Bento grid features; 3-column icon+title+blurb card grid
- max-w-7xl centered container with sticky backdrop-blur header
- Section rhythm: hero → logos → features → 3-step how-it-works → testimonials → 3-tier pricing → CTA strip → footer

**Component tells**
- rounded-2xl on every card/button/input; soft 0 10px 40px shadows on everything
- Gradient borders via padding-trick; hover scale(1.02–1.05) + shadow lift; glow halos
- Hairline rgba borders everywhere; testimonial avatar circles with fake name-at-Company

**Motion tells**
- fadeInUp on every section; stagger-children everywhere; underline-grows-on-hover nav
- Magnetic buttons; stat count-ups; auto-scrolling logo marquee

**Copy tells**
- "Build [adj] [noun] faster" / "The [noun] platform for modern teams"
- "10x faster", "99.9% uptime", "Trusted by 10,000+ teams"; ★★★★★ cards; "No credit card required"

**Editorial/magazine signature (hard fail unless the brief asked for it)**
- Oversized centered serif display + cream/off-white page + tiny mono caps nav + asymmetric two-column grid + "EST. YYYY / VOLUME N" framing + kerned caps subheads + decorative pull-quotes
