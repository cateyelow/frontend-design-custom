#!/usr/bin/env python3
"""Render benchmark pages via the box's shared Chrome (CDP :9222) and extract
deterministic style metrics per page.

Usage: python3 render_metrics.py <run>        # run = before | after
Reads  benchmark/runs/<run>/*.html
Writes benchmark/shots/<run>/<id>.png  (1440x900 viewport shot)
       benchmark/metrics/<run>/<id>.json
"""
import sys
import os
import json
import glob
import colorsys
import re
from collections import Counter
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SERIF_FONTS = {
    "playfair", "fraunces", "instrument serif", "lora", "merriweather",
    "cormorant", "eb garamond", "garamond", "libre baskerville", "baskerville",
    "tiempos", "reckless", "georgia", "times", "crimson", "spectral", "bodoni",
    "didot", "prata", "marcellus", "italiana", "cinzel", "noto serif",
    "nanum myeongjo", "song myung", "gowun batang", "source serif", "pt serif",
    "dm serif", "abril", "zilla slab", "roboto slab", "young serif", "unna",
    "vollkorn", "cardo", "alegreya", "bitter", "domine", "newsreader",
}
AI_DEFAULT_SANS = {
    "inter", "geist", "satoshi", "manrope", "plus jakarta sans", "dm sans",
    "outfit", "space grotesk", "roboto", "arial", "system-ui",
}

EXTRACT_JS = r"""
() => {
  const cs = el => getComputedStyle(el);
  const bodyBg = cs(document.body).backgroundColor;
  const htmlBg = cs(document.documentElement).backgroundColor;

  // largest visible text element = display headline candidate
  let best = null, bestSize = 0;
  for (const el of document.querySelectorAll('h1,h2,h3,div,span,p,a')) {
    const r = el.getBoundingClientRect();
    if (r.width < 10 || r.height < 10 || r.top > 1600) continue;
    const txt = (el.innerText || '').trim();
    if (txt.length < 2 || el.children.length > 3) continue;
    const s = parseFloat(cs(el).fontSize) || 0;
    if (s > bestSize) { bestSize = s; best = el; }
  }
  let head = null;
  if (best) {
    const c = cs(best);
    const block = best.closest('section,header,main,div') || best;
    head = {
      text: (best.innerText || '').trim().slice(0, 80),
      fontSize: bestSize,
      fontFamily: c.fontFamily,
      fontStyle: c.fontStyle,
      fontWeight: c.fontWeight,
      letterSpacing: c.letterSpacing,
      textTransform: c.textTransform,
      textAlign: cs(block).textAlign,
      centered: Math.abs((best.getBoundingClientRect().left + best.getBoundingClientRect().right) / 2 - innerWidth / 2) < 60,
    };
  }

  // accent candidates: saturated colors on interactive elements
  const accents = [];
  for (const el of document.querySelectorAll('button,a,[class*="btn"],[class*="cta"],input[type=submit]')) {
    const c = cs(el);
    accents.push({ bg: c.backgroundColor, fg: c.color });
    if (accents.length > 40) break;
  }

  const fonts = [...new Set([...document.fonts].map(f => f.family.replace(/["']/g, '')))];

  let css = '';
  for (const s of document.querySelectorAll('style')) css += s.textContent + '\n';
  for (const el of document.querySelectorAll('[style]')) css += el.getAttribute('style') + '\n';

  const html = document.documentElement.outerHTML;
  const heroEmoji = /[\u{1F300}-\u{1FAFF}✨⚡]/u.test((document.querySelector('h1,h2')||{}).innerText || '');

  return {
    bodyBg, htmlBg, head, accents, fonts,
    bodyFont: cs(document.body).fontFamily,
    cssLen: css.length,
    tells: {
      backdrop_blur: /backdrop-filter\s*:\s*blur/.test(css),
      gradient135: /linear-gradient\(\s*135deg/.test(css),
      purple_gradient: /linear-gradient[^;]{0,120}(#[78][0-9a-f]{2}[0-9a-f]{3}|purple|violet|indigo|#a855f7|#8b5cf6|#6366f1|#7c3aed)/i.test(css),
      radius16_count: (css.match(/border-radius\s*:\s*(16px|1rem)/g) || []).length,
      softshadow: /box-shadow\s*:\s*0\s+10px\s+40px/.test(css),
      hover_scale: /scale\(1\.0[2-5]\)/.test(css),
      eyebrow_caps: /letter-spacing\s*:\s*0?\.(1[5-9]|2[0-9])em/.test(css) && /uppercase/.test(css),
      maxw_1280: /max-width\s*:\s*(1280px|80rem)/.test(css),
      marquee: /marquee|@keyframes\s+scroll/i.test(css),
      trusted_by: /trusted by|10,000\+|99\.9%/i.test(html),
      five_star: /★★★★★/.test(html),
      hero_emoji: heroEmoji,
    },
  };
}
"""


def parse_rgb(s):
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)", s or "")
    if not m:
        return None
    r, g, b = float(m.group(1)), float(m.group(2)), float(m.group(3))
    a = float(m.group(4)) if m.group(4) is not None else 1.0
    return (r, g, b, a)


def classify_bg(rgb):
    r, g, b = [v / 255 for v in rgb[:3]]
    # HSV, not HLS: HLS saturation blows up near white (cream #f5efe4 -> 0.46),
    # HSV keeps it perceptually sane (0.07) so warm-neutral detection works.
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h *= 360
    return {
        "hex": "#%02x%02x%02x" % tuple(int(c) for c in rgb[:3]),
        "h": round(h, 1), "s": round(s, 3), "v": round(v, 3),
        "warm_neutral": bool(20 <= h <= 75 and s <= 0.25 and v >= 0.78),
        "off_white": bool(s <= 0.05 and v >= 0.93),
        "dark": bool(v <= 0.30),
    }


def is_serif(family_str):
    fams = [f.strip().strip("\"'").lower() for f in (family_str or "").split(",")]
    for f in fams:
        for s in SERIF_FONTS:
            if s in f:
                return True
    return "serif" in fams and "sans-serif" not in fams[:1]


def pixel_metrics(png_path):
    im = Image.open(png_path).convert("RGB").resize((180, 112))
    a = np.asarray(im, dtype=np.float32)
    border = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3),
                             a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    dom = Counter(map(tuple, (border // 16 * 16).astype(int))).most_common(1)[0][0]
    hist, _ = np.histogramdd(a.reshape(-1, 3), bins=(4, 4, 4), range=((0, 256),) * 3)
    hist = (hist / hist.sum()).flatten()
    hsv = np.asarray(Image.open(png_path).convert("RGB").resize((90, 56)).convert("HSV"), dtype=np.float32)
    return {"border_dom_rgb": [int(v) for v in dom],
            "hist": [round(float(x), 5) for x in hist],
            "mean_sat": round(float(hsv[..., 1].mean()) / 255, 3)}


def main(run):
    out_shots = os.path.join(BASE, "shots", run)
    out_metrics = os.path.join(BASE, "metrics", run)
    os.makedirs(out_shots, exist_ok=True)
    os.makedirs(out_metrics, exist_ok=True)
    pages = sorted(glob.glob(os.path.join(BASE, "runs", run, "*.html")))
    if not pages:
        print("no pages in runs/%s" % run)
        sys.exit(1)
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        try:
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        except Exception:
            ctx = browser.contexts[0]
        for path in pages:
            pid = os.path.splitext(os.path.basename(path))[0]
            page = ctx.new_page()
            try:
                page.set_viewport_size({"width": 1440, "height": 900})
                page.goto("file://" + os.path.abspath(path), wait_until="load", timeout=30000)
                page.wait_for_timeout(2500)  # fonts/animations settle
                try:
                    page.evaluate("document.fonts.ready.then(()=>1)")
                    page.wait_for_timeout(500)
                except Exception:
                    pass
                shot = os.path.join(out_shots, pid + ".png")
                page.screenshot(path=shot)
                data = page.evaluate(EXTRACT_JS)
            finally:
                page.close()

            bg = parse_rgb(data["bodyBg"])
            if not bg or bg[3] == 0:
                bg = parse_rgb(data["htmlBg"]) or (255, 255, 255, 1)
            if bg[3] == 0:
                bg = (255, 255, 255, 1)
            bgc = classify_bg(bg)
            head = data.get("head") or {}
            serif_head = is_serif(head.get("fontFamily", ""))
            px = pixel_metrics(shot)
            fonts_l = [f.lower() for f in data["fonts"]]
            m = {
                "id": pid,
                "bg": bgc,
                "headline": {
                    "size": head.get("fontSize"), "family": head.get("fontFamily"),
                    "serif": serif_head, "italic": head.get("fontStyle") == "italic",
                    "centered": bool(head.get("centered")),
                    "align": head.get("textAlign"), "text": head.get("text"),
                },
                "body_font": data.get("bodyFont"),
                "fonts": data["fonts"],
                "ai_default_sans_only": all(any(d in f for d in AI_DEFAULT_SANS) for f in fonts_l) if fonts_l else False,
                "accents": data["accents"][:12],
                "tells": data["tells"],
                "tell_count": sum(1 for k, v in data["tells"].items()
                                  if (v is True) or (isinstance(v, int) and not isinstance(v, bool) and v >= 4)),
                "editorial_signature": bool(serif_head and (bgc["warm_neutral"] or bgc["off_white"])
                                            and (head.get("fontSize") or 0) >= 44),
                "pixel": px,
            }
            with open(os.path.join(out_metrics, pid + ".json"), "w") as f:
                json.dump(m, f, indent=1, ensure_ascii=False)
            print("%-12s bg=%s%s serif_head=%s size=%s tells=%d editorial=%s" % (
                pid, bgc["hex"],
                "(warm)" if bgc["warm_neutral"] else ("(dark)" if bgc["dark"] else ""),
                serif_head, head.get("fontSize"), m["tell_count"], m["editorial_signature"]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "before")
