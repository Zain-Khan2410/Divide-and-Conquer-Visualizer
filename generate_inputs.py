"""Q2: Creates 10 closest-pair files and 10 integer-multiplication files in q2_data/."""
import random, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "q2_data")
random.seed(2026)
os.makedirs(DATA, exist_ok=True)

# Closest pair: first line = n, then n lines "x y"
for i, n in enumerate([120, 200, 500, 1000, 2000, 3000, 4000, 5000, 7500, 10000], 1):
    with open(os.path.join(DATA, f"closest_pair_{i:02d}.txt"), "w") as f:
        f.write(f"{n}\n")
        for _ in range(n):
            f.write(f"{random.randint(0, 100000)} {random.randint(0, 100000)}\n")

# Integer multiplication: line 1 = first number, line 2 = second number
def big(d): return str(random.randint(1, 9)) + "".join(random.choice("0123456789") for _ in range(d - 1))
for i, d in enumerate([120, 200, 300, 500, 750, 1000, 1250, 1500, 1750, 2000], 1):
    with open(os.path.join(DATA, f"int_mult_{i:02d}.txt"), "w") as f:
        f.write(big(d) + "\n" + big(d) + "\n")
print("20 files written to q2_data/")
