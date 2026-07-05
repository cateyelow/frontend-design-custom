# gitgrep — commitment ritual & final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** line-printer green-bar printout — batch-era mainframe listing as docs artifact (rejected: cyberpunk dark terminal + neon, swiss-international docs grid)
> **Display font:** Doto (dot-matrix) — **Body:** IBM Plex Mono
> **Color spine:** base `#F6F8F2` green-bar paper + accent `#B3271E` red ribbon ink (text in black ribbon `#262A24`)
> **Layout primitive:** full-bleed continuous-form paper: tractor-feed sprocket edges both sides, left-aligned ~90ch print column, perforation-ruled page breaks with page footers
> **Why this fits:** senior developers hunting through git history are doing software archaeology — so the docs arrive as the artifact their search would unearth: a batch-job listing, dense, tabular, zero marketing chrome.

## Final audit (emitted after implementation, verified in headless Chrome)

> **AI-tell audit:** `PASS` — tells matched: none; bg `#F6F8F2` ok (computed `rgb(246, 248, 242)`); display `Doto` ok (computed font-family on `h1` = `Doto, monospace`, `document.fonts.check` true); primitive `full-bleed continuous-form printout — tractor edges, perforation page breaks, left-anchored print column` ok (DOM order: jobcard → masthead/TOC → 5 perforation-separated numbered sections → job trailer)

Verification evidence (isolated headless Chrome, 1440×900 and 390×844):
- computed `body` background-color: `rgb(246, 248, 242)` = committed `#F6F8F2`
- computed `h1` font-family: `Doto, monospace`; Doto 900 and IBM Plex Mono 400 both confirmed loaded via `document.fonts.check`
- printer animation: 15/15 lines printed in 5.65s after scroll-into-view; `[ REPRINT ]` restarts; `prefers-reduced-motion: reduce` shows all 15 lines statically
- copy buttons write to clipboard (`brew install gitgrep`) and flip to `[COPIED]`
- no horizontal overflow at 1440px or 390px; perforation rules span the full form width (1440px)
- console: no errors (only a favicon 404 from the throwaway test server)
