# gitgrep — skill_v3 ritual block

## The Fork

> **Candidate 1 (instinct):** cyberpunk/terminal — display `JetBrains Mono` / bg `#0B0F0C` + accent `#3AF07A` / layout `full-screen fake-terminal hero, docs stacked below`
> **Candidate 2 (different family):** print-utilitarian line-printer / man-page — display `IBM Plex Mono` / bg `#F4F6EA` + accent `#C22B1E` / layout `continuous greenbar fanfold printout of GITGREP(1): tractor-feed hole margins, perforated page breaks, red-ribbon second ink, ballpoint annotations`
> **Candidate 3 (different family):** industrial/utilitarian — display `Archivo Black` / bg `#20242A` + accent `#FF5C00` / layout `full-bleed safety-panel color bands with spec-sheet tables`
> **Fit scores (this brief, this audience):** C1 `7/10` · C2 `9/10` · C3 `6/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** `Candidate 2` — a CLI that greps *history* deserves docs printed as history: a UNIX-era greenbar man-page printout is instantly legible to senior developers and no generic generation lands there.

## Post-implementation Self-Audit

Scanned against every entry in TELLS.md (typography / color / layout / component / motion / copy / editorial-signature). Verified in a real headless Chromium render: computed body background `rgb(244, 246, 234)`, computed font-family on the banner and largest heading `"IBM Plex Mono"` (document.fonts.check true for IBM Plex Mono 700 and Caveat 600), section flow NAME → INSTALL → DEMO → OPTIONS → VS GIT-LOG -S → SOURCE/SEE ALSO with perforated page breaks. 0 console errors, 0 px horizontal overflow at 1440 and 375.

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#F4F6EA` ok; display `IBM Plex Mono` ok; primitive `continuous greenbar fanfold man-page printout (tractor-feed margins, perforated page breaks, two-tone ribbon ink + ballpoint annotations)` ok
