# DSA-II Case Study No. 50: Algorithm Selection Challenge

**Course:** Data Structures and Algorithms II (B.Tech CSE, Semester III)  
**Case Study Topic:** Complexity Analysis & Experimental Design — Build an Evidence-Based Benchmark  
**Student Mode:** Pure Python 3 Terminal Application (No Web UI, No GUI)

---

## 1. Project Overview

This project compares **three pairs of foundational algorithms** using both **theoretical asymptotic analysis** and **real experimental benchmarking** on a MacBook (Apple M4, Python 3.9.6). Instead of guessing which algorithm is faster, we validate correctness with automated unit tests, measure actual execution time (`time.perf_counter_ns()`) and auxiliary memory (`tracemalloc`), store all results in CSV format, and generate clean comparison plots with `matplotlib`.

### Algorithm Selection & Justification

After inspecting the project workspace, no separate syllabus or lecture-notes file was present inside the folder. Therefore, following the Case Study No. 50 specification (*"select three pairs of algorithms from the course... with different growth rates"*), the three standard B.Tech CSE DSA pairs were selected:

| Pair | Algorithm A | Algorithm B | Why Selected (Growth-Rate Contrast) |
| :--- | :--- | :--- | :--- |
| **Pair 1 (Searching)** | Linear Search | Binary Search | Contrasts $O(n)$ sequential scan against $O(\log n)$ divide-and-conquer (and highlights the sorted-input precondition). |
| **Pair 2 (Sorting)** | Bubble Sort | Merge Sort | Contrasts $O(n^2)$ quadratic sorting (with $O(n)$ best-case early exit) against guaranteed $O(n \log n)$ divide-and-conquer. |
| **Pair 3 (Trees)** | Binary Search Tree (BST) | AVL Tree | Contrasts $O(n)$ worst-case skewed tree degradation against $O(\log n)$ guaranteed height via self-balancing rotations. |

---

## 2. Folder Structure

```text
DSA_Case_Study_50/
├── algorithms/
│   ├── __init__.py
│   ├── searching.py         # Linear Search & Binary Search (+ sorted validation)
│   ├── sorting.py           # Bubble Sort (early-exit) & Merge Sort
│   └── trees.py             # Unbalanced BST (iterative) & AVL Tree (LL/RR/LR/RL rotations)
├── tests/
│   ├── __init__.py
│   ├── test_searching.py    # 12 correctness & edge-case tests for Pair 1
│   ├── test_sorting.py      # 12 correctness & edge-case tests for Pair 2
│   ├── test_trees.py        # 12 correctness, rotation & skew tests for Pair 3
│   └── run_all_tests.py     # Combined test suite runner (36 tests total)
├── benchmarks/
│   ├── __init__.py
│   ├── benchmark_runner.py  # Fair timing + separate tracemalloc memory runner
│   └── plot_results.py      # Generates 6 PNG charts from CSV results
├── results/
│   ├── benchmark_results.csv
│   ├── environment_info.json
│   ├── pair1_search_runtime.png
│   ├── pair1_search_memory.png
│   ├── pair2_sort_runtime.png
│   ├── pair2_sort_memory.png
│   ├── pair3_tree_runtime.png
│   └── pair3_tree_memory.png
├── main.py                  # Interactive terminal menu (7 options)
├── README.md                # Project setup and usage guide
├── REPORT.md                # Detailed 5–7 page academic report
├── VIVA_PREPARATION.md      # Complete viva guide, 50+ Q&A, demo script
├── requirements.txt         # Minimal dependencies (matplotlib, python-pptx)
└── presentation.pptx        # Clean 4-slide academic presentation
```

---

## 3. Setup & Running on MacBook Terminal

1. Open **Terminal** and navigate to the project directory:
   ```bash
   cd "/Users/omkarnarvekar/Desktop/DSA - 2 MAJOR PROJECT /DSA_Case_Study_50"
   ```
2. Install dependencies (if not already installed):
   ```bash
   python3 -m pip install -r requirements.txt
   ```
3. Run the interactive terminal program:
   ```bash
   python3 main.py
   ```
4. Inside the menu:
   - Choose `4` to run all **36 correctness tests** (`PASS`/`FAIL`).
   - Choose `5` to run all **benchmarks** and automatically regenerate `results/benchmark_results.csv` and all 6 graphs.
   - Choose `6` to display the saved benchmark summary tables.
   - Choose `1`, `2`, or `3` to inspect a specific pair interactively.
   - Choose `7` to exit.
