# DSA-II CASE STUDY NO. 50: ALGORITHM SELECTION CHALLENGE
## Build an Evidence-Based Benchmark

**Course:** Data Structures and Algorithms II (B.Tech CSE, Semester III : Sprint II)  
**Topic:** Complexity Analysis & Experimental Design  

---

## 1. Introduction

In software engineering, choosing an algorithm based purely on intuition or hearsay often leads to unexpected bottlenecks in production. An algorithm that feels "simple and fast" on 50 items can become unusable on 50,000 items, while an algorithm with optimal worst-case Big-$O$ bounds may carry hidden constant-factor overhead or strict input preconditions that make a simpler alternative preferable on small or partially structured workloads.

This case study builds an **evidence-based benchmarking framework** in Python 3 to evaluate three classic pairs of searching, sorting, and tree data-structure algorithms. Every recommendation in this report is backed by both **asymptotic complexity theory** and **reproducible experimental measurements** collected on actual hardware.

---

## 2. Problem Statement

A software engineering team must recommend algorithms for different data sizes and input distributions using experimental evidence rather than intuition alone. Specifically, the team needs a repeatable benchmark protocol that validates correctness, eliminates measurement bias, records both runtime and auxiliary memory usage, identifies edge-case risks, and justifies clear recommendations for real-world workloads.

---

## 3. Objectives

1. Select three pairs of course-relevant algorithms exhibiting distinct asymptotic growth rates.
2. Implement all six algorithms cleanly in Python 3 with explicit input validation and edge-case handling.
3. Verify correctness across at least 10 boundary, distribution, and invalid-input test cases per pair (36 total tests).
4. Design and run a fair benchmarking harness measuring execution time (`time.perf_counter_ns()`) across multiple sizes and distributions (`random`, `sorted`, `reverse_sorted`) with repeated trials, plus separate auxiliary memory tracking (`tracemalloc`).
5. Visualize benchmark trends using `matplotlib`, interpret every observed curve and anomaly, and formulate concrete engineering recommendations.

---

## 4. Algorithm Selection

Before selecting algorithms, the project workspace (`/Users/omkarnarvekar/Desktop/DSA - 2 MAJOR PROJECT `) was inspected for any local syllabus or lecture-note files. None were present in the directory. Therefore, following the Case Study No. 50 instructions to compare three algorithm pairs with contrasting growth rates from standard B.Tech CSE DSA curricula, the following three pairs were chosen:

1. **Pair 1 — Searching: Linear Search vs Binary Search**  
   Compares an $O(n)$ precondition-free scan against an $O(\log n)$ divide-and-conquer search that requires sorted data.
2. **Pair 2 — Sorting: Bubble Sort vs Merge Sort**  
   Compares a simple $O(n^2)$ comparison sort (with early-exit $O(n)$ best case) against a guaranteed $O(n \log n)$ divide-and-conquer sort requiring $O(n)$ extra memory.
3. **Pair 3 — Search Trees: Unbalanced Binary Search Tree (BST) vs AVL Tree**  
   Compares a simple dynamic search tree whose height degrades to $O(n)$ on ordered inputs against a self-balancing tree that enforces $O(\log n)$ height via rotations.

---

## 5. Algorithm Explanations

### 5.1 Linear Search
Linear Search starts at index `0` and compares each element of the sequence against `target` one by one until a match is found (returning its index) or the end of the sequence is reached (returning `-1`). It makes **no assumptions** about the order of elements.

### 5.2 Binary Search
Binary Search operates only on a **sorted** sequence. It maintains a window `[low, high]` and inspects the middle element `arr[mid]`. If `arr[mid] == target`, it returns `mid`. If `arr[mid] < target`, the left half is discarded (`low = mid + 1`); otherwise the right half is discarded (`high = mid - 1`). Each comparison halves the remaining search space.

### 5.3 Bubble Sort (with Early Exit)
Bubble Sort makes repeated passes over a copied list, comparing adjacent pairs `(result[i], result[i + 1])` and swapping them whenever `result[i] > result[i + 1]`. After each pass, the largest remaining element settles into its final position at the right end. A boolean `swapped` flag detects if a pass completes with zero swaps, allowing immediate termination on already-sorted input.

### 5.4 Merge Sort
Merge Sort follows the divide-and-conquer paradigm. A list of length $\le 1$ is returned immediately. Larger lists are split at `mid = len(arr) // 2` into `left_half` and `right_half`, each sorted recursively, and then combined by `_merge()` which linearly compares the front elements of both sorted halves into a new output list.

### 5.5 Binary Search Tree (BST)
A Binary Search Tree stores keys in linked nodes where every key in a node's left subtree is strictly smaller than the node's key, and every key in its right subtree is strictly larger (duplicate keys are rejected cleanly by returning `False`). In our implementation, `insert()` and `search()` use iterative loops rather than recursion so that inserting 2,000 sorted keys—which produces a skewed chain of depth 2,000—never triggers Python's `RecursionError`.

### 5.6 AVL Tree
An AVL Tree is a self-balancing BST where every node tracks its subtree `height`. After every insertion, ancestors check their **balance factor** (`height(left) - height(right)`). If the balance factor leaves `{-1, 0, +1}`, one of four standard rotations restores balance:
- **Left-Left (LL):** Single right rotation.
- **Right-Right (RR):** Single left rotation.
- **Left-Right (LR):** Left rotation on left child, then right rotation on node.
- **Right-Left (RL):** Right rotation on right child, then left rotation on node.

Because height is always bounded by $\lfloor 1.44 \log_2(n + 2) \rfloor$, search and insertion always run in $O(\log n)$.

---

## 6. Pseudocode

### 6.1 Linear Search
```text
FUNCTION LinearSearch(arr, target):
    FOR i FROM 0 TO length(arr) - 1:
        IF arr[i] == target THEN
            RETURN i
    RETURN -1
```

### 6.2 Binary Search
```text
FUNCTION BinarySearch(arr, target):
    IF arr is not sorted in ascending order THEN
        RAISE ValueError
    low <- 0
    high <- length(arr) - 1
    WHILE low <= high:
        mid <- (low + high) // 2
        IF arr[mid] == target THEN
            RETURN mid
        ELSE IF arr[mid] < target THEN
            low <- mid + 1
        ELSE
            high <- mid - 1
    RETURN -1
```

### 6.3 Bubble Sort (with Early Exit)
```text
FUNCTION BubbleSort(arr):
    result <- copy of arr
    n <- length(result)
    FOR pass FROM 0 TO n - 1:
        swapped <- FALSE
        FOR i FROM 0 TO n - pass - 2:
            IF result[i] > result[i + 1] THEN
                SWAP result[i] AND result[i + 1]
                swapped <- TRUE
        IF NOT swapped THEN
            BREAK
    RETURN result
```

### 6.4 Merge Sort
```text
FUNCTION MergeSort(arr):
    IF length(arr) <= 1 THEN
        RETURN copy of arr
    mid <- length(arr) // 2
    left <- MergeSort(arr[0 .. mid - 1])
    right <- MergeSort(arr[mid .. end])
    RETURN Merge(left, right)
```

### 6.5 Unbalanced BST (Iterative Insert & Search)
```text
FUNCTION BST_Insert(root, key):
    IF root == NULL THEN RETURN new Node(key)
    curr <- root
    WHILE TRUE:
        IF key < curr.key:
            IF curr.left == NULL: curr.left <- new Node(key); RETURN TRUE
            curr <- curr.left
        ELSE IF key > curr.key:
            IF curr.right == NULL: curr.right <- new Node(key); RETURN TRUE
            curr <- curr.right
        ELSE:
            RETURN FALSE  // duplicate

FUNCTION BST_Search(root, key):
    curr <- root
    WHILE curr != NULL:
        IF key == curr.key THEN RETURN TRUE
        ELSE IF key < curr.key THEN curr <- curr.left
        ELSE curr <- curr.right
    RETURN FALSE
```

### 6.6 AVL Tree Insertion
```text
FUNCTION AVL_Insert(node, key):
    IF node == NULL THEN RETURN new AVLNode(key)
    IF key < node.key THEN node.left <- AVL_Insert(node.left, key)
    ELSE IF key > node.key THEN node.right <- AVL_Insert(node.right, key)
    ELSE RETURN node  // duplicate

    UpdateHeight(node)
    balance <- Height(node.left) - Height(node.right)

    IF balance > 1 AND key < node.left.key:   RETURN RotateRight(node)          // LL
    IF balance < -1 AND key > node.right.key: RETURN RotateLeft(node)           // RR
    IF balance > 1 AND key > node.left.key:                                     // LR
        node.left <- RotateLeft(node.left)
        RETURN RotateRight(node)
    IF balance < -1 AND key < node.right.key:                                   // RL
        node.right <- RotateRight(node.right)
        RETURN RotateLeft(node)
    RETURN node
```

---

## 7. Theoretical Time and Space Complexity

| Algorithm | Best Time | Average Time | Worst Time | Theoretical Auxiliary Space | Precondition / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear Search** | $O(1)$ | $O(n)$ | $O(n)$ | $O(1)$ | Works on any order |
| **Binary Search** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ (iterative) | Input must be sorted |
| **Bubble Sort** | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ in-place ($O(n)$ copy if non-mutating) | Early exit gives $O(n)$ on sorted data |
| **Merge Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Stable; requires merge buffers |
| **BST (Insert / Search)** | $O(\log n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ per iterative op ($O(n)$ tree storage) | Skews on sorted/reverse input |
| **AVL (Insert / Search)** | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ recursion stack ($O(n)$ tree storage) | Guaranteed balance via rotations |

---

## 8. Experimental Methodology

All experiments were executed locally using the following exact environment (automatically recorded in `results/environment_info.json`):

- **Hardware:** Apple M4 (10 CPU cores, `arm64` architecture)
- **Operating System:** macOS (`Darwin 25.6.0`)
- **Python Runtime:** `Python 3.9.6` (`CPython`)
- **Timing Method:** `time.perf_counter_ns()` converted to milliseconds (`ns / 1,000,000`)
- **Memory Method:** `tracemalloc.get_traced_memory()` peak bytes converted to KiB (`bytes / 1024`)
- **Repetitions:** 5 repetitions per `(algorithm, distribution, size)` configuration, reporting both **mean** and **median** runtime.
- **Seed:** Deterministic `random.Random(50 + size)` for reproducible random datasets.

### Fairness Controls
1. **Data generation outside timed blocks:** Arrays and query lists are built before `perf_counter_ns()` starts.
2. **Independent copies for sorting:** Both `bubble_sort` and `merge_sort` receive separate `data.copy()` lists so neither benefits from an already-sorted mutation.
3. **Timing and memory separation:** `tracemalloc` adds significant allocation-tracking overhead; therefore, all 5 timed runs execute with `tracemalloc` disabled, followed by 1 separate clean run with `tracemalloc` enabled.
4. **Correctness validation:** Every timed output is verified against expected results (search match, `sorted(data)` equality, tree size/search checks, and `AVLTree.is_balanced()`) before any measurement is accepted.
5. **Binary Search sorted precondition handling:** In the `random` and `reverse_sorted` search benchmarks, `sorted(raw_data)` is prepared once outside the timer and `check_sorted=False` is passed during timing so the $O(n)$ validator does not turn an $O(\log n)$ search into $O(n)$.

---

## 9. Test Cases and Correctness Validation

Thirty-six deterministic unit tests (12 per pair) were executed via `python3 -m tests.run_all_tests` (or Menu Option 4):

- **Pair 1 (`test_searching.py` — 12/12 PASS):** Empty list, single element, two elements, already sorted, reverse-sorted rejection by `binary_search` (`ValueError`), random input, duplicate elements, negative numbers, missing element, large list (`n = 10,000`), unsorted validation, and `None` input (`TypeError`).
- **Pair 2 (`test_sorting.py` — 12/12 PASS):** Empty list, single element, two elements, already sorted, reverse-sorted, random list, duplicate elements, negative numbers, non-mutation of caller's list, large random list (`n = 1,000`), `None` input (`TypeError`), and tuple support.
- **Pair 3 (`test_trees.py` — 12/12 PASS):** Empty tree, single element, two elements, sorted skew check (`n = 15`, BST height = `15` vs AVL height = `4`), reverse-sorted skew (`BST height = 15` vs `AVL height = 4`), random keys, duplicate rejection (`False`), negative numbers, missing search key, large sorted tree (`n = 1,200`: BST height = `1200` vs AVL height = `11`), all four AVL rotations (`LL`, `RR`, `LR`, `RL`), and `None` key rejection (`ValueError`).

---

## 10. Benchmark Results

All 108 benchmark rows are stored in `results/benchmark_results.csv`. Below are the key experimental observations from actual runs.

### 10.1 Pair 1: Linear Search vs Binary Search

| Distribution | Size ($n$) | Linear Median (ms) | Binary Median (ms) | Linear Peak Mem (KiB) | Binary Peak Mem (KiB) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `random` | 100 | 0.001500 | 0.000708 | 0.094 | 0.000 |
| `random` | 1,000 | 0.014875 | 0.000958 | 0.148 | 0.137 |
| `random` | 10,000 | 0.148625 | 0.001334 | 0.148 | 0.137 |
| `random` | 50,000 | 0.790500 | 0.001417 | 0.148 | 0.137 |
| `random` | 100,000 | 1.545583 | 0.001584 | 0.148 | 0.137 |
| `sorted` | 100,000 | 1.531667 | 0.001500 | 0.148 | 0.137 |
| `reverse_sorted` | 100,000 | 1.399167 | 0.000417 | 0.148 | 0.109 |

At $n = 100{,}000$ on `sorted` input, Binary Search (`0.001500 ms`) is **over 1,000 times faster** than Linear Search (`1.531667 ms`), while both use constant `< 0.15 KiB` auxiliary memory.

### 10.2 Pair 2: Bubble Sort vs Merge Sort

| Distribution | Size ($n$) | Bubble Median (ms) | Merge Median (ms) | Bubble Peak Mem (KiB) | Merge Peak Mem (KiB) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `random` | 100 | 0.312625 | 0.114917 | 0.977 | 2.891 |
| `random` | 600 | 10.424584 | 0.796708 | 5.020 | 11.379 |
| `random` | 1,000 | 30.328125 | 1.403416 | 8.145 | 17.684 |
| `random` | 2,000 | 124.318417 | 2.980583 | 15.957 | 34.281 |
| `random` | 3,000 | 288.903458 | 5.659625 | 23.770 | 51.000 |
| `sorted` | 3,000 | **0.106541** | 3.975917 | 23.715 | 51.000 |
| `reverse_sorted` | 3,000 | 395.442542 | **4.069041** | 23.770 | 51.000 |

On `reverse_sorted` ($n = 3{,}000$), Merge Sort (`4.069 ms`) is **97.2x faster** than Bubble Sort (`395.443 ms`), and on `random` (`5.660 ms` vs `288.903 ms`) it is **51.0x faster**. However, on `sorted` ($n = 3{,}000$), early-exit Bubble Sort finishes in a single $O(n)$ pass (`0.107 ms`), outperforming Merge Sort (`3.976 ms`) by **37.3x**.

### 10.3 Pair 3: Unbalanced BST vs AVL Tree (Insert $n$ Keys + 200 Searches)

| Distribution | Size ($n$) | BST Median (ms) | AVL Median (ms) | BST Height | AVL Height | Peak Mem BST / AVL (KiB) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `random` | 100 | **0.167917** | 0.459958 | 12 | 8 | 10.039 / 10.086 |
| `random` | 1,000 | **1.012584** | 5.746708 | 19 | 12 | 143.688 / 143.707 |
| `random` | 2,000 | **2.173792** | 12.674667 | 24 | 13 | 292.125 / 292.145 |
| `sorted` | 1,000 | 31.276917 | **6.089459** | 1000 | 10 | 143.688 / 143.707 |
| `sorted` | 2,000 | 117.711167 | **13.411833** | 2000 | 11 | 292.125 / 292.145 |
| `reverse_sorted` | 2,000 | 96.847958 | **12.838708** | 2000 | 11 | 292.125 / 292.145 |

---

## 11. Tables, Graphs, and Interpretation

Six charts were generated in `results/`:

1. **`results/pair1_search_runtime.png`:** Shows Linear Search growing as a straight diagonal line from `~0.0015 ms` ($n=100$) to `~1.55 ms` ($n=100{,}000$), while Binary Search stays visually flat along the bottom axis (`0.0004–0.0016 ms`) across all three distributions.
2. **`results/pair1_search_memory.png`:** Both curves remain flat below `0.15 KiB`, confirming $O(1)$ auxiliary space regardless of $n$.
3. **`results/pair2_sort_runtime.png`:** On Random and Reverse-Sorted inputs, Bubble Sort bends sharply upward in a quadratic ($n^2$) parabola up to `288.9 ms` and `395.4 ms`, while Merge Sort grows nearly linearly ($n \log n$) to `~4–6 ms`. In the middle Sorted subplot, Bubble Sort drops to `0.107 ms` ($O(n)$) below Merge Sort (`3.98 ms`).
4. **`results/pair2_sort_memory.png`:** Both lines grow linearly, with Merge Sort (`51.0 KiB` at $n=3{,}000$) using slightly over 2x the peak memory of our non-mutating Bubble Sort (`23.8 KiB` for the defensive output list copy).
5. **`results/pair3_tree_runtime.png`:** On Random input, BST (`2.17 ms`) outperforms AVL (`12.67 ms`) because random keys naturally produce shallow trees (height `24`) without paying rotation and height-maintenance overhead. On Sorted and Reverse-Sorted inputs, BST degenerates into a linked list of height `2000` (`117.7 ms` and `96.8 ms`), while AVL stays nearly constant in scaling (`13.4 ms` and `12.8 ms`, height `11`).
6. **`results/pair3_tree_memory.png`:** BST and AVL peak memory curves overlap almost identically (`292.125 KiB` vs `292.145 KiB` at $n=2{,}000$), growing linearly $O(n)$ with node count.

---

## 12. Observations, Trade-Offs, and Space Complexity vs Measured Memory

1. **Precondition Cost Trade-Off (Pair 1):** Binary Search dominates repeated queries on sorted data, but if data arrives unsorted and is searched only once, sorting first takes $O(n \log n)$ — slower than a single $O(n)$ Linear Search.
2. **Adaptive vs Predictable Sorting (Pair 2):** Bubble Sort's early-exit flag makes it faster than Merge Sort on *already sorted* data (`0.107 ms` vs `3.976 ms`), but catastrophic on reverse-sorted data (`395.4 ms` vs `4.07 ms`). Merge Sort trades extra $O(n)$ memory for rock-solid $O(n \log n)$ predictability.
3. **Average-Case Speed vs Worst-Case Guarantee (Pair 3):** Unbalanced BST is ~5.8x faster than AVL on uniformly random data (`2.17 ms` vs `12.67 ms`) because it avoids recursive balance checks and rotations. However, ordered or time-series keys destroy BST performance (`117.7 ms`, height `2000`).
4. **Theoretical Space Complexity vs Measured `tracemalloc` Memory:**
   - Textbooks say in-place Bubble Sort uses $O(1)$ space. Because our safe implementation copies the input list (`list(arr)`) to avoid mutating caller data, `tracemalloc` records $O(n)$ (`23.77 KiB` at $n=3{,}000$). Merge Sort allocates recursive slices and merge lists, peaking at `51.0 KiB`.
   - For BST vs AVL, even though `AVLNode` adds a `height` attribute, CPython 3.9 pre-allocates the same minimum per-instance `__dict__` capacity for 3 vs 4 attributes, so both trees measure `~292.1 KiB` at $n=2{,}000$ (differing by only `~20 bytes` from the small AVL recursion stack).

---

## 13. Limitations

1. **Python Interpreter Overhead:** Measurements reflect CPython 3.9 bytecode execution, so constant factors (especially Python list slicing in Merge Sort and recursive calls in AVL) are larger than in C/C++.
2. **Moderate Upper Sizes:** Sorting and tree benchmarks stop at $n = 3{,}000$ and $n = 2{,}000$ so the complete suite executes interactively within ~25 seconds during a live terminal demonstration; quadratic degradation would be even more extreme at $n = 50{,}000$.
3. **Single-Threaded Local Machine:** Benchmarks ran on one Apple M4 MacBook; absolute millisecond values vary across CPUs, though asymptotic shapes remain identical.
4. **AVL Implementation Scope:** Focuses on insertion and search (deletion was outside the benchmark scope, though the same rotation mechanics extend to deletion).

---

## 14. Final Recommendations

| Scenario / Workload | Recommended Algorithm | Evidence-Backed Reason |
| :--- | :--- | :--- |
| Small ($n \le 50$), unsorted, or single-query array | **Linear Search** | $O(1)$ setup cost, no sorting required, `< 0.002 ms`. |
| Repeated searches on sorted/indexed data ($n \ge 500$) | **Binary Search** | `~0.0015 ms` even at $n = 100{,}000$ (>1,000x faster than Linear). |
| Tiny or already-sorted arrays where minimal code matters | **Bubble Sort** (early-exit) | Finishes sorted $n=3{,}000$ in `0.107 ms` ($O(n)$ best case). |
| General-purpose sorting ($n > 100$) or worst-case safety | **Merge Sort** | Guaranteed $O(n \log n)$ (`~4–6 ms` at $n=3{,}000$ regardless of order). |
| Strictly random dynamic keys with no ordered inserts | **Unbalanced BST** | 5.8x faster than AVL on random data (`2.17 ms` vs `12.67 ms`) with simpler code. |
| Production dynamic dictionaries / ordered or adversarial keys | **AVL Tree** | Guarantees height $\le 11$ at $n=2{,}000$ (`13.4 ms`) vs BST collapse (`117.7 ms`). |

---

## 15. Conclusion

Experimental evidence confirms that theoretical Big-$O$ bounds strongly predict large-scale behaviour, while real-world constant factors, input distributions, and preconditions govern crossover points. Binary Search, Merge Sort, and AVL Trees provide vital worst-case guarantees as datasets grow or become adversarial, whereas Linear Search, early-exit Bubble Sort, and simple BSTs remain competitive only in narrow, well-understood regimes. Using repeatable testing and `perf_counter_ns()`/`tracemalloc` benchmarking transforms algorithm selection from guesswork into engineering evidence.
