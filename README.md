<div align="center">

# ⚡ Divide & Conquer Visualizer

**Closest Pair of Points · Karatsuba Multiplication**

*Watch two classic algorithms split, solve and combine, one step at a time.*

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript&logoColor=black)
![Dependencies](https://img.shields.io/badge/dependencies-none-4fd1c5)
![Tests](https://img.shields.io/badge/inputs%20verified-20%2F20-brightgreen)

*Design and Analysis of Algorithms · Course Project*

</div>

---

## 📸 Preview

### Closest pair of points
![Closest pair visualizer](screenshots/closest-pair.png)

### Karatsuba multiplication
![Karatsuba visualizer](screenshots/karatsuba.png)

## ✨ Features

- 🎬 **Step-by-step animation** with Play, Step, Restart and a progress slider
- 📂 **Drag and drop** any input file, and the problem type is detected automatically
- 📊 **Live statistics:** recursion depth, operation counts and run time
- ✅ **Self-checking:** results are compared with brute force or built-in multiplication
- 🌐 **Runs offline** in the browser, with no server or installation

## 🚀 Quick start

**Visualizer:** open `q4_ui.html` in a browser, then choose a file from `q2_data/`.

**Python** (standard library only):

```bash
python q2_generate_inputs.py    # create the 20 input files
python q3_apply_algorithms.py   # run, time and verify all of them
```

## 🧠 How it works

### Closest pair

```mermaid
flowchart TD
    A[Sort points by x] --> B{3 points or fewer?}
    B -- Yes --> C[Check every pair]
    B -- No --> D[Split at the middle]
    D --> E[Solve left half]
    D --> F[Solve right half]
    E --> G[d = smaller of the two]
    F --> G
    G --> H[Check the strip of width d on each side of the line]
```

In the strip, points are sorted by y and each is compared with at most the next 7.

### Karatsuba

Split each number: `x = a·10^m + b` and `y = c·10^m + d`. Then only **three** recursive multiplications are needed instead of four:

```text
ac          = a × c
bd          = b × d
cross term  = (a + b)(c + d) − ac − bd

x × y = ac·10^(2m) + (cross term)·10^m + bd
```

Numbers of 8 digits or fewer are multiplied directly.

## ⏱️ Complexity

| Problem | Brute force | This project |
| --- | --- | --- |
| Closest pair | O(n²) | **O(n log² n)** |
| Integer multiplication | O(n²) | **O(n^1.585)** |

> The closest pair code re-sorts the strip in every call, hence `log² n`. Merging by y during recursion would bring it to O(n log n).

## 📈 Results

**Closest pair** (comparisons counted by the visualizer)

| Points | Comparisons | Brute force pairs |
| ---: | ---: | ---: |
| 120 | 710 | 7,140 |
| 1,000 | 10,357 | 499,500 |
| 10,000 | 178,503 | 49,995,000 |

<details>
<summary><b>All 20 runs from q3_results.csv</b></summary>

| File | Points | Time (ms) | Verified |
| --- | ---: | ---: | :---: |
| closest_pair_01 | 120 | 0.88 | ✅ |
| closest_pair_02 | 200 | 0.55 | ✅ |
| closest_pair_03 | 500 | 2.03 | ✅ |
| closest_pair_04 | 1,000 | 4.18 | ✅ |
| closest_pair_05 | 2,000 | 9.60 | ✅ |
| closest_pair_06 | 3,000 | 14.99 | ✅ |
| closest_pair_07 | 4,000 | 20.48 | ✅ |
| closest_pair_08 | 5,000 | 25.45 | ✅ |
| closest_pair_09 | 7,500 | 41.72 | ✅ |
| closest_pair_10 | 10,000 | 58.26 | ✅ |

| File | Digits per number | Time (ms) | Verified |
| --- | ---: | ---: | :---: |
| int_mult_01 | 120 | 0.09 | ✅ |
| int_mult_02 | 200 | 0.15 | ✅ |
| int_mult_03 | 300 | 0.44 | ✅ |
| int_mult_04 | 500 | 1.96 | ✅ |
| int_mult_05 | 750 | 2.26 | ✅ |
| int_mult_06 | 1,000 | 2.23 | ✅ |
| int_mult_07 | 1,250 | 4.41 | ✅ |
| int_mult_08 | 1,500 | 5.82 | ✅ |
| int_mult_09 | 1,750 | 5.22 | ✅ |
| int_mult_10 | 2,000 | 6.02 | ✅ |

Times depend on the machine.

</details>

## 🗂️ Project structure

```text
.
├── q2_algorithms.py          # closest pair + Karatsuba
├── q2_generate_inputs.py     # input generator (fixed seed: 2026)
├── q2_data/                  # 10 point files + 10 number files
├── q3_apply_algorithms.py    # runs both algorithms on every file
├── q3_results.csv            # results
├── q4_ui.html                # interactive visualizer
└── screenshots/              # images used in this README
```

**Input formats:** a point file holds the count `n`, then `n` lines of `x y`. A multiplication file holds one number on each of two lines.

## 👥 Team

<div align="center">

| Muhammad Zain Khan | Mohammad Atta Hussain | Muhammad Zamin |
| :---: | :---: | :---: |

</div>
