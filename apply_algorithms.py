"""Applies both algorithms to every file in q2_data/ and writes q3_results.csv."""
import glob, os, csv, time
from q2_algorithms import closest_pair, brute_force, karatsuba, read_points, read_ints

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "q2_data")

rows = []
for path in sorted(glob.glob(os.path.join(DATA, "closest_pair_*.txt"))):
    pts = read_points(path); t = time.perf_counter()
    d, pair = closest_pair(pts); ms = (time.perf_counter() - t) * 1000
    ok = abs(d - brute_force(pts)) < 1e-9
    rows.append(["closest_pair", os.path.basename(path), len(pts), f"dist={d:.4f} pair={pair}", f"{ms:.2f}", ok])
for path in sorted(glob.glob(os.path.join(DATA, "int_mult_*.txt"))):
    x, y = read_ints(path); t = time.perf_counter()
    r = karatsuba(x, y); ms = (time.perf_counter() - t) * 1000
    rows.append(["int_mult", os.path.basename(path), len(str(x)), f"product has {len(str(r))} digits", f"{ms:.2f}", r == x * y])
with open(os.path.join(HERE, "q3_results.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["problem", "file", "size", "result", "time_ms", "verified"]); w.writerows(rows)
for r in rows: print(f"{r[0]:13} {r[1]:22} n={r[2]:<6} {r[4]:>9} ms  verified={r[5]}")
