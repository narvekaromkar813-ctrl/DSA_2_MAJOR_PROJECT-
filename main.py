"""
DSA-II Case Study No. 50: Algorithm Selection Challenge
Main Terminal Menu Program

Run from the terminal using:
    python3 main.py
"""

import csv
import json
import os

from benchmarks.benchmark_runner import (
    CSV_PATH,
    ENV_PATH,
    benchmark_pair1_searching,
    benchmark_pair2_sorting,
    benchmark_pair3_trees,
    run_all_benchmarks,
)
from benchmarks.plot_results import generate_all_graphs
from tests.run_all_tests import run_all_tests
from tests.test_searching import run_searching_tests
from tests.test_sorting import run_sorting_tests
from tests.test_trees import run_trees_tests


def print_header():
    """Display the main menu header."""
    print("\n" + "=" * 72)
    print("  DSA-II CASE STUDY NO. 50: ALGORITHM SELECTION CHALLENGE")
    print("  Evidence-Based Benchmarking & Complexity Analysis (Terminal Edition)")
    print("=" * 72)


def print_pair_rows(rows, pair_title):
    """Print benchmark rows for a single pair in a readable terminal table."""
    print("\n" + "-" * 72)
    print(f"BENCHMARK TABLE: {pair_title}")
    print("-" * 72)
    print(f"{'Distribution':<15} {'Size':>7} {'Algorithm':<15} {'Mean (ms)':>11} {'Median (ms)':>12} {'Mem (KiB)':>10}  Notes")
    print("-" * 72)
    for row in rows:
        print(
            f"{row['distribution']:<15} "
            f"{row['size']:>7} "
            f"{row['algorithm']:<15} "
            f"{row['mean_ms']:>11.4f} "
            f"{row['median_ms']:>12.4f} "
            f"{row['peak_memory_kb']:>10.2f}  "
            f"{row['notes']}"
        )


def handle_pair1():
    """Run correctness tests and live comparison for Pair 1."""
    run_searching_tests(verbose=True)
    rows = benchmark_pair1_searching(verbose=True)
    print_pair_rows(rows, "Pair 1 - Linear Search vs Binary Search")


def handle_pair2():
    """Run correctness tests and live comparison for Pair 2."""
    run_sorting_tests(verbose=True)
    rows = benchmark_pair2_sorting(verbose=True)
    print_pair_rows(rows, "Pair 2 - Bubble Sort vs Merge Sort")


def handle_pair3():
    """Run correctness tests and live comparison for Pair 3."""
    run_trees_tests(verbose=True)
    rows = benchmark_pair3_trees(verbose=True)
    print_pair_rows(rows, "Pair 3 - Unbalanced BST vs AVL Tree")


def display_results_summary():
    """Read saved CSV benchmark results and display an overall summary."""
    if not os.path.exists(CSV_PATH):
        print("\n[Info] No saved benchmark results found yet.")
        print("       Please select option 5 ('Run all benchmarks') first.")
        return

    print("\n" + "=" * 72)
    print("SAVED BENCHMARK RESULTS SUMMARY")
    print("=" * 72)

    if os.path.exists(ENV_PATH):
        with open(ENV_PATH, "r", encoding="utf-8") as f:
            env = json.load(f)
        print(f"Machine   : {env.get('processor')} ({env.get('machine')})")
        print(f"OS/Python : {env.get('os')} | Python {env.get('python_version')}")
        print(f"Protocol  : {env.get('repetitions')} repetitions | {env.get('timing_method')}")

    with open(CSV_PATH, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        row["size"] = int(row["size"])
        row["mean_ms"] = float(row["mean_ms"])
        row["median_ms"] = float(row["median_ms"])
        row["peak_memory_kb"] = float(row["peak_memory_kb"])

    pairs = ["Pair 1: Searching", "Pair 2: Sorting", "Pair 3: Trees"]
    for pair_name in pairs:
        pair_rows = [r for r in rows if r["pair"] == pair_name]
        if pair_rows:
            print_pair_rows(pair_rows, pair_name)

    print("\nGraph files expected in results/:")
    expected_graphs = [
        "pair1_search_runtime.png",
        "pair1_search_memory.png",
        "pair2_sort_runtime.png",
        "pair2_sort_memory.png",
        "pair3_tree_runtime.png",
        "pair3_tree_memory.png",
    ]
    results_dir = os.path.dirname(CSV_PATH)
    for graph_name in expected_graphs:
        full_path = os.path.join(results_dir, graph_name)
        status = "OK" if os.path.exists(full_path) else "MISSING"
        print(f"  [{status}] {full_path}")


def main():
    """Interactive terminal menu loop."""
    while True:
        print_header()
        print("1. Run Linear Search vs Binary Search comparison.")
        print("2. Run Bubble Sort vs Merge Sort comparison.")
        print("3. Run BST vs AVL Tree comparison.")
        print("4. Run all correctness tests.")
        print("5. Run all benchmarks (generates CSV and graphs).")
        print("6. Display results summary.")
        print("7. Exit.")
        print("-" * 72)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            handle_pair1()
        elif choice == "2":
            handle_pair2()
        elif choice == "3":
            handle_pair3()
        elif choice == "4":
            run_all_tests(verbose=True)
        elif choice == "5":
            run_all_benchmarks(verbose=True)
            generate_all_graphs(verbose=True)
            print("\nAll benchmarks and graphs generated successfully!")
        elif choice == "6":
            display_results_summary()
        elif choice == "7":
            print("\nExiting DSA-II Case Study No. 50. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
