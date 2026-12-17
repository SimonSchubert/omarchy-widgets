import json, os, sys
from statistics import median

out, runs = sys.argv[1], int(sys.argv[2])


def rows(d, r):
    return [json.loads(line) for line in open(f"{out}/{d}-{r}/rows")]


base, new = ([rows(d, r) for r in range(runs)] for d in ("base", "new"))
count = len(os.environ["BENCH_FILES"].split())
failed = False
for d, got in (("base", base), ("new", new)):
    for r, g in enumerate(got):
        if len(g) != count:
            print(f"not ok - {d} run {r} gave {len(g)} of {count} files")
            sys.exit(1)

name = lambda i: os.path.basename(new[0][i]["file"]).rsplit(".", 1)[0]
for key in ("compile", "create", "draw", "frame"):
    pairs = []
    for i in range(count):
        a, b = [g[i][key] for g in base if key in g[i]], [g[i][key] for g in new if key in g[i]]
        if a and b:
            pairs.append((median(a), median(b), name(i), min(a), max(a), min(b), max(b)))
    if not pairs:
        continue
    print(f"\n{key}: {len(pairs)} files, {sum(p[0] for p in pairs):.0f} -> {sum(p[1] for p in pairs):.0f} ms in all")
    for p in sorted(pairs, key=lambda p: p[1] - p[0])[:12]:
        if p[0] - p[1] > 0.5:
            print(f"  {p[0]:8.1f} -> {p[1]:7.1f}  {p[2]}")
    # Slower by more than 5 % and what a clock of whole milliseconds leaves open, with no run of one as fast as any of the other.
    least = 3 if key in ("compile", "create") else 0.5
    slower = [p for p in pairs if p[1] > p[0] * 1.05 + least and p[5] > p[4]]
    for p in sorted(slower, key=lambda p: p[0] - p[1]):
        print(f"  SLOWER {p[0]:.1f} -> {p[1]:.1f}  {p[2]}")

for d, g in (("base", base[0]), ("new", new[0])):
    print(f"\n{d}: {sum(bool(x.get('miscounted')) for x in g)} miscounted, frozen:",
          " ".join(name(i) for i, x in enumerate(g) if x.get("frozen")) or "none",
          "| drawn more than once a frame:", sum(x.get("draws", 0) > x.get("canvases", 0) + 0.01 for x in g))
    if d == "new" and any(x.get("miscounted") or x.get("frozen") for x in g):
        failed = True

try:
    from PIL import Image, ImageChops
except ImportError:
    print("\nno Pillow: the pictures weren't compared")
    sys.exit(failed)


def differ(a, b):
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if x.size != y.size:
        return True
    # A few steps of color are rounding; more is a change.
    # Up to ten pixels of that is a text a fraction of a pixel over.
    r, g, b = ImageChops.difference(x, y).split()
    most = ImageChops.lighter(ImageChops.lighter(r, g), b)
    return sum(most.histogram()[9:]) > 10


compared = changed = shaky = blank = 0
for i in range(count):
    pic = lambda d, r: f"{out}/{d}-{r}/{i}.png"
    if not all(os.path.exists(pic(d, r)) for d in ("base", "new") for r in range(runs)):
        continue
    compared += 1
    blank += len(Image.open(pic("new", 0)).convert("RGB").getcolors(1 << 20) or [0, 0]) == 1
    if not any(differ(pic("base", a), pic("new", b)) for a in range(runs) for b in range(runs)):
        continue
    # One that isn't the same from run to run at the base says nothing about the change, unless none match.
    if any(not differ(pic("base", a), pic("new", b)) for a in range(runs) for b in range(runs)):
        shaky += 1
    else:
        changed += 1
        failed = True
        print("  CHANGED", name(i))
print(f"\npictures: {compared} compared, {changed} changed, {shaky} not the same from run to run, {blank} of one color")
sys.exit(failed)
