#!/usr/bin/env python3
"""Aggregate per-page metrics into set-level scores. Usage: aggregate.py <run> [<run2>]"""
import sys
import os
import json
import glob
import itertools
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(run):
    ms = []
    for p in sorted(glob.glob(os.path.join(BASE, "metrics", run, "*.json"))):
        ms.append(json.load(open(p)))
    return ms


def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


def first_family(m):
    fam = (m["headline"].get("family") or "?").split(",")[0].strip().strip("\"'")
    return fam


def summarize(run):
    ms = load(run)
    n = len(ms)
    if not n:
        return None
    editorial = sum(m["editorial_signature"] for m in ms)
    serif = sum(m["headline"]["serif"] for m in ms)
    warm = sum(m["bg"]["warm_neutral"] for m in ms)
    dark = sum(m["bg"]["dark"] for m in ms)
    tells = [m["tell_count"] for m in ms]
    disp_fonts = [first_family(m) for m in ms]
    uniq_fonts = len(set(f.lower() for f in disp_fonts))
    dists = [1 - cosine(a["pixel"]["hist"], b["pixel"]["hist"])
             for a, b in itertools.combinations(ms, 2)]
    return {
        "run": run, "n": n,
        "editorial_signature": editorial,
        "serif_headline": serif,
        "warm_neutral_bg": warm,
        "dark_bg": dark,
        "mean_tells": round(sum(tells) / n, 2),
        "max_tells": max(tells),
        "unique_display_fonts": uniq_fonts,
        "mean_pairwise_visual_dist": round(float(np.mean(dists)), 4),
        "per_page": {m["id"]: {"bg": m["bg"]["hex"], "warm": m["bg"]["warm_neutral"],
                               "dark": m["bg"]["dark"], "font": first_family(m),
                               "serif": m["headline"]["serif"], "tells": m["tell_count"],
                               "editorial": m["editorial_signature"]} for m in ms},
    }


if __name__ == "__main__":
    runs = sys.argv[1:] or ["before"]
    for r in runs:
        s = summarize(r)
        if not s:
            print(r, ": no metrics")
            continue
        print(json.dumps(s, indent=1, ensure_ascii=False))
