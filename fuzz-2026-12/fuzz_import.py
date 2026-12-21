#!/usr/bin/env python3
"""Mutation fuzzer for OpenSCAD's importers, run against an ASan/UBSan build.

Usage: fuzz_import.py <openscad-asan> <seed-dir> <work-dir> <iterations> [formats...]

Seeds are files named *.stl, *.off, *.obj, *.3mf, *.dxf, *.svg, *.json, *.png in seed-dir.
Each iteration mutates one seed, imports it, and records any sanitizer report, crash
signal or timeout under work-dir/findings/.
"""
import os, random, re, shutil, subprocess, sys, zipfile, io, hashlib

BIN, SEEDS, WORK, ITER = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
FORMATS = sys.argv[5:] or ["stl", "off", "obj", "3mf", "dxf", "svg", "json", "png"]
TEXT = {"stl", "off", "obj", "dxf", "svg", "json"}
os.makedirs(os.path.join(WORK, "findings"), exist_ok=True)
ENV = dict(os.environ, ASAN_OPTIONS="detect_leaks=0:exitcode=99:abort_on_error=0",
           UBSAN_OPTIONS="print_stacktrace=1:halt_on_error=0")
NUMS = [b"0", b"-1", b"1e308", b"-1e308", b"nan", b"inf", b"-inf", b"4294967295", b"2147483648",
        b"-2147483649", b"1e-320", b"999999999999999999999", b"0x7fffffff", b"", b"1.", b"-0"]


def mutate_bytes(d):
    d = bytearray(d)
    for _ in range(random.randint(1, 8)):
        if not d:
            d += os.urandom(4)
        op = random.random()
        i = random.randrange(len(d))
        if op < 0.3:
            d[i] = random.randrange(256)
        elif op < 0.45:
            del d[i:i + random.randint(1, 64)]
        elif op < 0.6:
            j = random.randrange(len(d))
            d[i:i] = d[j:j + random.randint(1, 128)]
        elif op < 0.7:
            d = d[:i]
        elif op < 0.85:
            for k in range(i, min(i + 4, len(d))):
                d[k] = random.choice([0, 0xff, 0x7f, 0x80])
        else:
            d[i:i] = os.urandom(random.randint(1, 16))
    return bytes(d)


def mutate_text(d):
    nums = list(re.finditer(rb"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", d))
    if nums and random.random() < 0.6:
        out = bytearray(d)
        for m in sorted(random.sample(nums, min(len(nums), random.randint(1, 6))), key=lambda m: -m.start()):
            out[m.start():m.end()] = random.choice(NUMS)
        d = bytes(out)
    if random.random() < 0.5:
        lines = d.split(b"\n")
        for _ in range(random.randint(1, 4)):
            if not lines:
                break
            i = random.randrange(len(lines))
            r = random.random()
            if r < 0.4:
                lines.insert(i, lines[random.randrange(len(lines))])
            elif r < 0.7:
                del lines[i]
            else:
                lines[i], lines[-1] = lines[-1], lines[i]
        d = b"\n".join(lines)
    if random.random() < 0.3:
        d = mutate_bytes(d)
    return d


def mutate_3mf(d):
    try:
        zin = zipfile.ZipFile(io.BytesIO(d))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                data = zin.read(info)
                if info.filename.endswith(".model") or random.random() < 0.1:
                    data = mutate_text(data)
                zout.writestr(info, data)
        return buf.getvalue()
    except Exception:
        return mutate_bytes(d)


def run(fmt, data, idx):
    d = os.path.join(WORK, f"w{os.getpid()}")
    os.makedirs(d, exist_ok=True)
    fn = os.path.join(d, "in." + fmt)
    with open(fn, "wb") as f:
        f.write(data)
    if fmt == "json":
        scad, out = 'x = import("in.json"); echo(x);\n', "out.echo"
    elif fmt == "png":
        scad, out = 'surface("in.png");\n', "out.off"
    elif fmt in ("dxf", "svg"):
        scad, out = 'import("in.%s");\n' % fmt, "out.svg"
    else:
        scad, out = 'import("in.%s");\n' % fmt, "out.off"
    with open(os.path.join(d, "t.scad"), "w") as f:
        f.write(scad)
    try:
        p = subprocess.run([BIN, "-o", out, "t.scad"], cwd=d, env=ENV, capture_output=True, timeout=60)
        err = p.stderr.decode(errors="replace")
        rc = p.returncode
    except subprocess.TimeoutExpired:
        err, rc = "TIMEOUT", -999
    bad = None
    if "AddressSanitizer" in err or "runtime error:" in err:
        bad = "sanitizer"
    elif rc < 0 and rc != -999 or rc == 99 or rc > 128:
        bad = f"signal-{rc}"
    elif rc == -999:
        bad = "timeout"
    if bad:
        h = hashlib.sha1(data).hexdigest()[:10]
        base = os.path.join(WORK, "findings", f"{fmt}-{bad}-{h}")
        with open(base + "." + fmt, "wb") as f:
            f.write(data)
        with open(base + ".log", "w") as f:
            f.write(f"rc={rc}\n{scad}\n{err}")
        print(f"[{idx}] {fmt} {bad} -> {base}", flush=True)


def main():
    seeds = {}
    for fn in os.listdir(SEEDS):
        ext = fn.rsplit(".", 1)[-1].lower()
        if ext in FORMATS:
            with open(os.path.join(SEEDS, fn), "rb") as f:
                seeds.setdefault(ext, []).append(f.read())
    print({k: len(v) for k, v in seeds.items()}, flush=True)
    fmts = [f for f in FORMATS if f in seeds]
    for i in range(ITER):
        fmt = fmts[i % len(fmts)]
        data = random.choice(seeds[fmt])
        if fmt == "3mf":
            data = mutate_3mf(data)
        elif fmt in TEXT:
            data = mutate_text(data)
        else:
            data = mutate_bytes(data)
        run(fmt, data, i)
        if i % 500 == 0:
            print(f"progress {i}", flush=True)


if __name__ == "__main__":
    main()
