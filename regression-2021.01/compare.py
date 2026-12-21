#!/usr/bin/env python3
"""Compare 2021.01 (out/old) and master (out/new) results for each model.

Prints one line per model with a difference, grouped by kind:
  FAIL      old produced geometry, new did not (or new errored where old didn't)
  GEOM      volume/area or bounding box differ beyond tolerance
  ECHO      ECHO lines differ
  NEWWARN   warnings/errors only in new (informational, many are intended)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(ROOT, "out", "old")
NEW = os.path.join(ROOT, "out", "new")


def read(p):
    try:
        with open(p, errors="replace") as f:
            return f.read()
    except OSError:
        return None


def stl_stats(p):
    txt = read(p)
    if not txt:
        return None
    vs = re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", txt)
    if not vs:
        return None
    pts = [tuple(float(c) for c in v) for v in vs]
    vol = 0.0
    for i in range(0, len(pts) - 2, 3):
        a, b, c = pts[i], pts[i + 1], pts[i + 2]
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0
    mn = [min(p[k] for p in pts) for k in range(3)]
    mx = [max(p[k] for p in pts) for k in range(3)]
    return abs(vol), mn, mx


def svg_stats(p):
    txt = read(p)
    if not txt:
        return None
    total = 0.0
    xs, ys = [], []
    for d in re.findall(r'\bd="([^"]*)"', txt):
        for sub in re.split(r"[Zz]", d):
            nums = re.findall(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", sub)
            pts = [(float(nums[i]), float(nums[i + 1])) for i in range(0, len(nums) - 1, 2)]
            if len(pts) < 3:
                continue
            a = 0.0
            for i in range(len(pts)):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % len(pts)]
                a += x1 * y2 - x2 * y1
            total += a / 2.0
            xs += [q[0] for q in pts]
            ys += [q[1] for q in pts]
    if not xs:
        return None
    return abs(total), [min(xs), min(ys)], [max(xs), max(ys)]


LOGLINE = re.compile(r"^(ECHO|WARNING|ERROR|DEPRECATED|TRACE):")


def log_lines(base):
    out = []
    for ext in (".log", ".log2"):
        t = read(base + ext)
        if t is None:
            continue
        for line in t.splitlines():
            if LOGLINE.match(line):
                line = re.sub(r",? in file [^,]*, line \d+", "", line)
                line = re.sub(r"/\S+/", "", line)
                out.append(line.strip())
        if ext == ".log" and os.path.exists(base + ".log2"):
            out = []  # the 2D rerun's log replaces the 3D attempt's log
    return out


def close(a, b, rel=2e-3, absol=1e-3):
    return abs(a - b) <= max(absol, rel * max(abs(a), abs(b)))


def main():
    rows = []
    for dirpath, _, files in os.walk(OLD):
        for fn in files:
            if not fn.endswith(".rc"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), OLD)[:-3]
            ob, nb = os.path.join(OLD, rel), os.path.join(NEW, rel)
            orc, nrc = read(ob + ".rc"), read(nb + ".rc")
            if nrc is None:
                rows.append(("MISSING", rel, "no master result"))
                continue
            kind_o, kind_n = orc.split()[0], nrc.split()[0]
            so = stl_stats(ob + ".stl") if kind_o == "3d" else svg_stats(ob + ".svg")
            sn = stl_stats(nb + ".stl") if kind_n == "3d" else svg_stats(nb + ".svg")
            lo, ln = log_lines(ob), log_lines(nb)
            eo = [l for l in lo if l.startswith("ECHO")]
            en = [l for l in ln if l.startswith("ECHO")]
            if so and not sn:
                err = [l for l in ln if l.startswith(("ERROR", "WARNING"))][:2]
                rows.append(("FAIL", rel, f"2021.01 gave {kind_o} geometry, master none; {err}"))
            elif so and sn:
                if kind_o != kind_n:
                    rows.append(("GEOM", rel, f"dimension {kind_o} -> {kind_n}"))
                else:
                    msgs = []
                    if not close(so[0], sn[0]):
                        msgs.append(f"{'vol' if kind_o == '3d' else 'area'} {so[0]:.6g} -> {sn[0]:.6g}")
                    if not all(close(x, y, 1e-3, 1e-2) for x, y in zip(so[1] + so[2], sn[1] + sn[2])):
                        msgs.append(f"bbox {[round(v, 3) for v in so[1] + so[2]]} -> {[round(v, 3) for v in sn[1] + sn[2]]}")
                    if msgs:
                        rows.append(("GEOM", rel, "; ".join(msgs)))
            if eo != en:
                diff_o = [l for l in eo if l not in en][:3]
                diff_n = [l for l in en if l not in eo][:3]
                rows.append(("ECHO", rel, f"only 2021.01: {diff_o} | only master: {diff_n}"))
            newwarn = sorted(set(l for l in ln if not l.startswith("ECHO")) - set(lo))
            if newwarn:
                rows.append(("NEWWARN", rel, "; ".join(newwarn[:3])))
    order = {"MISSING": 0, "FAIL": 1, "GEOM": 2, "ECHO": 3, "NEWWARN": 4}
    rows.sort(key=lambda r: (order[r[0]], r[1]))
    for k, rel, msg in rows:
        print(f"{k}\t{rel}\t{msg}")
    from collections import Counter
    print(Counter(r[0] for r in rows), file=sys.stderr)


if __name__ == "__main__":
    main()
