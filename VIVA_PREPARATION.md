# VIVA PREPARATION GUIDE — DSA-II CASE STUDY NO. 50

**Topic:** Algorithm Selection Challenge: Build an Evidence-Based Benchmark  
**Format:** Speak-aloud, beginner-friendly answers tailored for your B.Tech CSE viva tomorrow!

---

## 1. One-Minute Project Introduction (Memorize & Speak Confidently)

> "Good morning Sir/Ma'am. My Case Study No. 50 is titled *Algorithm Selection Challenge: Build an Evidence-Based Benchmark*. The goal of this project is to move beyond guessing which algorithm is faster and instead recommend algorithms using both theoretical Big-$O$ analysis and real experimental evidence.
>
> I implemented three pairs of algorithms in pure Python 3:
> 1. **Linear Search vs Binary Search** for searching,
> 2. **Bubble Sort vs Merge Sort** for sorting, and
> 3. **Unbalanced BST vs AVL Tree** for dynamic tree-based search.
>
> First, I verified correctness using 36 automated test cases covering edge cases like empty lists, duplicates, negative numbers, and sorted/unsorted inputs. Then, I ran a fair benchmark across random, sorted, and reverse-sorted inputs using `time.perf_counter_ns()` over 5 repetitions (reporting mean and median) and measured auxiliary memory separately using `tracemalloc`. Finally, I saved the results to CSV and generated `matplotlib` graphs to support clear engineering recommendations."

---

## 2. Why I Selected These Algorithms

- **No separate syllabus file was present in the project workspace**, and the Case Study No. 50 sheet asked us to pick **three pairs of algorithms with different growth rates** from the course.
- I selected these three classic pairs because each pair teaches a **distinct core DSA lesson**:
  1. **Linear vs Binary Search:** $O(n)$ vs $O(\log n)$ — demonstrates the power of halving the search space *and* the importance of preconditions (sorted input).
  2. **Bubble Sort vs Merge Sort:** $O(n^2)$ vs $O(n \log n)$ — demonstrates quadratic blowup vs divide-and-conquer speed, plus the time-space trade-off and best-case early exit.
  3. **BST vs AVL Tree:** $O(n)$ worst case vs $O(\log n)$ guaranteed — demonstrates how ordered inputs break an unbalanced tree and how AVL rotations fix it.

---

## 3. Simple Explanation of Every Algorithm & Concept

### How Every Algorithm Works (in Plain English)
- **Linear Search:** Checks elements one by one from left to right until it finds the target or reaches the end.
- **Binary Search:** Requires a sorted list. Checks the middle element; if the target is smaller, discards the right half; if larger, discards the left half. Repeats until found or window is empty.
- **Bubble Sort:** Repeatedly compares adjacent pairs and swaps them if they are in the wrong order, pushing the largest value to the end on each pass. Has a `swapped` flag to stop early if the list is already sorted.
- **Merge Sort:** Splits the list into two halves recursively until single elements remain, then merges two sorted halves back together in order.
- **BST (Binary Search Tree):** Stores smaller keys to the left and larger keys to the right. Fast on random inserts, but forms a straight line (skewed tree) if keys arrive sorted.
- **AVL Tree:** A self-balancing BST that tracks node heights and performs LL, RR, LR, or RL rotations whenever `|height(left) - height(right)| > 1`, keeping height logarithmic.

### Complexities at a Glance

| Algorithm | Best Time | Average Time | Worst Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Search** | $O(1)$ | $O(n)$ | $O(n)$ | $O(1)$ |
| **Binary Search** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ |
| **Bubble Sort** | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ in-place ($O(n)$ safe copy) |
| **Merge Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ |
| **BST** | $O(\log n)$ | $O(\log n)$ | $O(n)$ | $O(n)$ nodes |
| **AVL Tree** | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(n)$ nodes + $O(\log n)$ stack |

### Key Experimental Concepts
- **What benchmarking means:** Running implemented algorithms on controlled inputs of varying sizes and distributions to measure actual runtime and memory usage.
- **What experimental evidence means:** Real numbers collected from running code (stored in `benchmark_results.csv` and plotted as graphs), rather than relying only on Big-$O$ formulas.
- **How runtime is measured:** Using `time.perf_counter_ns()` before and after the algorithm call, repeated 5 times, taking both **mean** and **median** in milliseconds. Data generation happens *before* the timer starts.
- **How memory is measured:** Using Python's built-in `tracemalloc` (`tracemalloc.start()` and `get_traced_memory()`) in a **separate run** after timing finishes, so tracing overhead doesn't slow down the runtime measurements.
- **What edge cases mean:** Unusual or boundary inputs that often break naive code—like empty lists `[]`, 1 element, duplicates, negative numbers, missing targets, or unsorted input passed to Binary Search.
- **What correctness validation means:** Checking that every algorithm produces the exact expected output on unit tests *and* verifying output validity inside the benchmark before accepting timings.
- **Why Binary Search needs sorted data:** Because it assumes every element to the left of `mid` is smaller and every element to the right is larger. On unsorted data, discarding half the list could throw away the target!
- **Why AVL trees are balanced:** Because an unbalanced BST turns into a linked list of height $n$ on sorted input (`height = 2000` for $n = 2000$ in our test!), making search $O(n)$. AVL rotations guarantee height $\le 1.44 \log_2(n + 2)$ (`height = 11` for $n = 2000$).
- **What trade-offs mean:** Giving up one advantage to gain another—for example, Merge Sort uses extra $O(n)$ memory to gain guaranteed $O(n \log n)$ speed, and AVL pays rotation overhead on random inserts (`12.67 ms` vs BST's `2.17 ms`) to prevent worst-case collapse on sorted inserts (`13.41 ms` vs BST's `117.71 ms`).

---

## 4. Explanation of Each Python File & Important Functions

1. **`algorithms/searching.py`**
   - `is_sorted(arr)`: Checks in $O(n)$ if elements are in ascending order.
   - `linear_search(arr, target)`: Scans from index `0` to `n-1`; returns index or `-1`.
   - `binary_search(arr, target, check_sorted=True)`: Validates sorted order by default (raises `ValueError` if unsorted), then halves `[low, high]`.
2. **`algorithms/sorting.py`**
   - `bubble_sort(arr)`: Copies `arr`, swaps adjacent out-of-order items, stops early if `swapped` stays `False`.
   - `merge_sort(arr)` & `_merge(left, right)`: Recursively splits the list in half and merges sorted halves.
3. **`algorithms/trees.py`**
   - `BinarySearchTree` (`insert`, `search`, `inorder`, `height`): Iterative BST so 2,000+ sorted inserts don't hit Python's recursion limit; returns `False` on duplicates; raises `ValueError` on `None`.
   - `AVLTree` (`insert`, `search`, `_rotate_left`, `_rotate_right`, `get_balance`, `is_balanced`): Maintains height and balance factor in `{-1, 0, +1}` using LL, RR, LR, RL rotations.
4. **`tests/test_searching.py`, `test_sorting.py`, `test_trees.py`, `run_all_tests.py`**
   - 12 tests per pair (36 total), printing input, expected output, actual output, and `PASS`/`FAIL`.
5. **`benchmarks/benchmark_runner.py`**
   - `get_environment_info()`: Captures OS, CPU (`Apple M4`), Python version (`3.9.6`).
   - `generate_dataset(size, distribution)`: Creates `sorted`, `reverse_sorted`, and `random` lists outside timing.
   - `_measure_time_and_memory(...)`: Runs 5 timed runs cleanly, validates correctness, then runs 1 separate `tracemalloc` run.
   - `run_all_benchmarks()`: Runs all 3 pairs and writes `results/benchmark_results.csv`.
6. **`benchmarks/plot_results.py`**
   - Reads `benchmark_results.csv` and generates 6 PNG graphs in `results/`.
7. **`main.py`**
   - Provides the 7-option terminal menu (`python3 main.py`).

---

## 5. 40 Likely Viva Questions with Simple Answers

1. **What is the objective of Case Study No. 50?**  
   To compare three pairs of algorithms using both theoretical Big-$O$ complexity and real experimental benchmarks, and make evidence-based recommendations.
2. **Why did you use Python 3 instead of C or Java?**  
   Python 3 is beginner-friendly, readable, has built-in high-resolution timing (`perf_counter_ns`), built-in memory tracing (`tracemalloc`), and `matplotlib` for plotting.
3. **What is time complexity?**  
   A measure of how the number of basic operations grows as input size $n$ increases, written using Big-$O$ notation.
4. **What is space complexity?**  
   The extra (auxiliary) memory an algorithm needs beyond the input itself, as a function of input size $n$.
5. **What is the difference between `O`, `Ω`, and `Θ` notation?**  
   Big-$O$ is the upper bound (worst-case growth), Omega ($\Omega$) is the lower bound (best-case growth), and Theta ($\Theta$) is a tight bound when both match.
6. **When is Linear Search better than Binary Search?**  
   When the list is small, unsorted, or only searched once (because sorting first costs $O(n \log n)$).
7. **What does `binary_search` return in your code if the list is unsorted?**  
   It raises a `ValueError` because `check_sorted=True` by default, preventing silent wrong answers.
8. **Why does Binary Search have $O(\log n)$ time complexity?**  
   Because every comparison cuts the remaining search range in half: $n \to n/2 \to n/4 \dots \to 1$, which takes $\log_2 n$ steps.
9. **What is the auxiliary space of iterative vs recursive Binary Search?**  
   Iterative uses $O(1)$ space (just `low`, `high`, `mid`); recursive uses $O(\log n)$ call-stack space. I used iterative.
10. **How fast was Binary Search vs Linear Search in your experiment at $n = 100{,}000$?**  
    Linear Search took `~1.53 ms` (sorted) while Binary Search took `0.0015 ms` — over 1,000 times faster!
11. **Why is Bubble Sort usually $O(n^2)$?**  
    Because it uses nested loops: up to $n$ passes, each comparing up to $n$ adjacent pairs.
12. **How did Bubble Sort achieve $O(n)$ on already-sorted input?**  
    Using a `swapped` boolean flag: on the first pass, zero swaps happen, so it breaks out immediately after $n - 1$ comparisons (`0.107 ms` at $n = 3{,}000$).
13. **Why did Bubble Sort beat Merge Sort on sorted input (`0.107 ms` vs `3.98 ms`)?**  
    Because optimized Bubble Sort checks adjacency once in $O(n)$ and stops, while Merge Sort always splits and merges in $O(n \log n)$ regardless of order.
14. **Is Merge Sort stable?**  
    Yes, because in `_merge` we use `<=` (`left[i] <= right[j]`), preserving the relative order of equal elements.
15. **Is Bubble Sort stable?**  
    Yes, because we only swap when `result[i] > result[i + 1]` (strictly greater), never swapping equal elements.
16. **Why does Merge Sort require $O(n)$ auxiliary space?**  
    Because it creates temporary left/right sublists and a `merged` list during the merge step rather than sorting strictly in place.
17. **What is the recurrence relation for Merge Sort?**  
    $T(n) = 2T(n/2) + O(n)$, which solves to $O(n \log n)$ by the Master Theorem.
18. **Why didn't your sorting functions modify the input list directly?**  
    Returning a new sorted list prevents accidental side effects and ensures fair repeated benchmarking, though it means Bubble Sort also copies the $n$-element list.
19. **What is a Binary Search Tree (BST)?**  
    A binary tree where every node's left subtree has smaller keys and right subtree has larger keys.
20. **What traversal of a BST/AVL gives keys in sorted order?**  
    Inorder traversal (Left $\to$ Root $\to$ Right).
21. **What happens to an unbalanced BST when you insert sorted numbers `[1, 2, 3, ..., 2000]`?**  
    Every node goes only to the right child, forming a skewed chain of height `2000` (like a linked list), degrading search/insert to $O(n)$ per operation ($O(n^2)$ total to build).
22. **Why did you write BST `insert` and `search` iteratively instead of recursively?**  
    Python's default recursion limit is 1,000. A skewed BST of 2,000 sorted items would crash with `RecursionError` if written recursively!
23. **What is an AVL Tree?**  
    A self-balancing BST invented by Adelson-Velsky and Landis where every node keeps its balance factor in $\{-1, 0, +1\}$.
24. **What is the balance factor of a node?**  
    `height(left subtree) - height(right subtree)`.
25. **Name the four AVL rotation cases.**  
    Left-Left (LL $\to$ Right Rotate), Right-Right (RR $\to$ Left Rotate), Left-Right (LR $\to$ Left Rotate child, Right Rotate node), and Right-Left (RL $\to$ Right Rotate child, Left Rotate node).
26. **How do your trees handle duplicate keys?**  
    They enforce unique keys: `insert(key)` returns `False` if the key already exists instead of adding a duplicate node.
27. **How do your functions handle `None` inputs?**  
    They explicitly validate inputs and raise `TypeError` (for non-list search/sort inputs) or `ValueError` (for `None` tree keys) rather than failing silently.
28. **Why did `time.perf_counter_ns()` get chosen over `time.time()`?**  
    `perf_counter_ns()` is monotonic and has nanosecond resolution, unaffected by system clock adjustments, which is essential for fast microsecond operations like Binary Search.
29. **Why do you report both mean and median runtime?**  
    Mean shows the average across runs, while median ignores rare OS background spikes (outliers).
30. **Why did you run 5 repetitions per configuration?**  
    A single run can be noisy due to CPU scheduling or OS tasks; repeating 5 times gives reliable central tendency.
31. **Why is dataset generation kept outside the timed block?**  
    Because we want to measure the algorithm's speed, not Python's `random.shuffle()` or `range()` speed.
32. **Why are `perf_counter_ns` and `tracemalloc` run separately?**  
    Because `tracemalloc` hooks every Python memory allocation, which slows down execution and would distort runtime measurements.
33. **What does `tracemalloc.get_traced_memory()` return?**  
    A tuple `(current_bytes, peak_bytes)`. We record `peak_bytes` because that shows the maximum auxiliary memory required during execution.
34. **Why did BST beat AVL on random data (`2.17 ms` vs `12.67 ms` at $n = 2000$)?**  
    Random insertions naturally stay fairly shallow (height `24`), so BST doesn't pay the constant overhead of updating heights, checking balance factors, and rotating.
35. **Why did AVL beat BST on sorted data (`13.41 ms` vs `117.71 ms` at $n = 2000$)?**  
    AVL kept height at `11` via rotations, while BST skewed to height `2000`!
36. **What is stored in `results/benchmark_results.csv`?**  
    108 rows containing pair name, algorithm, distribution, size, repetitions, mean, median, min, max runtime (ms), peak memory (KiB), and notes (like tree height).
37. **Why did `Pair 1` memory stay flat under `0.15 KiB`?**  
    Because both Linear Search and iterative Binary Search only store a few loop index variables — $O(1)$ space.
38. **Why did Merge Sort take ~2.1x more memory than Bubble Sort in your graph?**  
    Merge Sort creates temporary slices and merged lists (`51.0 KiB` at $n=3000$), whereas Bubble Sort only copies the input list once (`23.77 KiB`).
39. **What is the maximum height of an AVL tree with $n$ nodes?**  
    Less than $1.44 \log_2(n + 2)$. At $n = 2000$, $1.44 \log_2(2002) \approx 15.8$, and our actual measured height was `11` (sorted) and `13` (random).
40. **How do you run the entire project from scratch on Mac Terminal?**  
    `cd` into `DSA_Case_Study_50` and run `python3 main.py`.

---

## 6. 10 Tricky Questions a Professor Might Ask (With Crisp Answers)

1. **Q: Your `binary_search` checks `is_sorted(arr)` which takes $O(n)$ time! Doesn't that destroy your $O(\log n)$ complexity?**  
   *A:* Great catch! By default `check_sorted=True` protects callers from silent wrong answers on unsorted data. In `benchmark_runner.py`, we pre-sort once outside the timer and pass `check_sorted=False` inside the timed block so we truly measure $O(\log n)$ Binary Search (`0.0015 ms` at $n=100{,}000$).

2. **Q: If Bubble Sort has $O(1)$ theoretical space complexity, why did `tracemalloc` report `23.77 KiB` ($O(n)$) at $n = 3000$?**  
   *A:* Because to keep `bubble_sort(arr)` pure and non-mutating (so repeated tests don't accidentally get an already-sorted list), the first line makes a defensive copy `result = list(arr)`. The working space beyond that copy is $O(1)$.

3. **Q: On `random` data, BST was 5.8x faster than AVL. Why shouldn't we just always use BST?**  
   *A:* Because real-world inputs are rarely uniformly random! Logs, timestamps, auto-increment IDs, and sorted batch imports are ordered—and our `sorted` benchmark proves BST explodes from `2.17 ms` to `117.71 ms` at just $n = 2000$, whereas AVL stays stable at `13.41 ms`.

4. **Q: Why did `BST` and `AVL` use almost the exact same `tracemalloc` memory (`292.125 KiB` vs `292.145 KiB`) even though `AVLNode` has an extra `height` field?**  
   *A:* In CPython 3.9, instance attributes live in a per-object `__dict__` hash table whose minimum allocated capacity holds up to 5 keys. Both `BSTNode` (3 attributes) and `AVLNode` (4 attributes) fit in the exact same minimum dictionary bucket size! The tiny `0.02 KiB` difference comes from AVL's short recursion stack.

5. **Q: In `Pair 1` on `random` and `reverse_sorted` inputs, Binary Search wasn't timed on sorting. Is that fair?**  
   *A:* It is fair *if* the dataset is pre-indexed/sorted once for many queries, and I explicitly document that assumption! For a single query on unsorted data, sorting first costs $O(n \log n)$ and Linear Search wins.

6. **Q: Why does `AVLTree` height equal `11` for $n=2000$ sorted, while $n=2000$ random gave `13`?**  
   *A:* Sequential sorted insertions trigger predictable rotations that pack levels very tightly (near-complete tree, height `11`, since $2^{11}-1 = 2047$), whereas random insertions leave a few uneven branches while still obeying the $\le 1.44 \log_2(n+2)$ bound.

7. **Q: What happens in `merge_sort` if we replace `arr[:mid]` slicing with index pointers `(low, high)`?**  
   *A:* Avoiding Python slice copies at every recursion level reduces constant-factor memory allocations and speeds up Merge Sort even further, though `arr[:mid]` is much clearer for an academic implementation.

8. **Q: Can `binary_search` find the *first* occurrence of duplicates?**  
   *A:* Standard `binary_search` returns *any* matching index (`mid`). To guarantee the *first* index, you keep searching left (`high = mid - 1`) after recording a match—that's lower-bound Binary Search.

9. **Q: What if two runs give slightly different times on macOS? How do you know your trend isn't random noise?**  
   *A:* First, I run 5 repetitions and use the median to filter outliers; second, the growth factors match theory cleanly (e.g., doubling $n$ from 1000 to 2000 quadruples Bubble Sort from `30.3 ms` to `124.3 ms` $\approx 4.1\times$, matching $O(n^2)$).

10. **Q: If you had to add a fourth pair or extend this for huge $n = 1{,}000{,}000$, what would break first?**  
    *A:* Bubble Sort ($O(n^2)$) and skewed BST ($O(n^2)$ to build) would take hours at $n = 1{,}000{,}000$, whereas Binary Search, Merge Sort, and AVL Tree would still finish cleanly in milliseconds to a few seconds.

---

## 7. Step-by-Step Terminal Demonstration Script (For Tomorrow's Viva)

Follow these exact steps in front of your professor:

1. **Open Terminal and `cd` into the project folder:**
   ```bash
   cd "/Users/omkarnarvekar/Desktop/DSA - 2 MAJOR PROJECT /DSA_Case_Study_50"
   ```
2. **Start the program:**
   ```bash
   python3 main.py
   ```
3. **Show Correctness First (Press `4` + Enter):**
   - Point out all `36/36 PASS` results across boundary cases, duplicates, negative numbers, Binary Search's `ValueError` on unsorted data, and AVL's 4 rotations (`LL, RR, LR, RL`).
4. **Show Pre-Generated or Live Benchmarks (Press `6` + Enter, or `5` + Enter to run live in ~25 seconds):**
   - If time is short, press `6` to show the complete saved CSV tables (`Apple M4`, `Python 3.9.6`). If the professor asks to see it run live, press `5` (takes ~25 seconds) and show the CSV + PNG files regenerating.
5. **Show a Single Pair Interactively (e.g., Press `3` + Enter):**
   - Highlight how `BST` height hits `2000` (`117.7 ms`) while `AVL` stays at height `11` (`13.4 ms`) on sorted input!
6. **Open the PNG graphs from Terminal (optional visual check if asked):**
   ```bash
   open results/pair2_sort_runtime.png results/pair3_tree_runtime.png
   ```
7. **Exit cleanly:** Press `7` + Enter.
