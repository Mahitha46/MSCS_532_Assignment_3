import random
import time
import sys
import csv
import matplotlib.pyplot as plt

sys.setrecursionlimit(10**7)

# ------------------ RANDOMIZED QUICKSORT ------------------ #
def randomized_quicksort(arr):
    stack = [(0, len(arr) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        p = random.randint(lo, hi)
        arr[lo], arr[p] = arr[p], arr[lo]
        pivot = arr[lo]

        lt, gt, i = lo, hi, lo + 1
        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1

        stack.append((lo, lt - 1))
        stack.append((gt + 1, hi))

# --------------- DETERMINISTIC QUICKSORT ------------------ #
def deterministic_quicksort(arr):
    stack = [(0, len(arr) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        pivot = arr[lo]
        lt, gt, i = lo, hi, lo + 1

        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1

        stack.append((lo, lt - 1))
        stack.append((gt + 1, hi))

# -------------------- BENCHMARKING -------------------- #
def time_sort(sort_func, array):
    arr_copy = array.copy()
    start = time.perf_counter()
    sort_func(arr_copy)
    return time.perf_counter() - start

def run_benchmarks():
    sizes = [1000, 2000, 5000, 8000]
    tests = {
        "random": lambda n: [random.randint(0, n) for _ in range(n)],
        "sorted": lambda n: list(range(n)),
        "reverse": lambda n: list(range(n, 0, -1)),
        "repeated": lambda n: [5] * n
    }

    results = []
    print("algorithm,type,size,trial,time_sec")  # CSV HEADER

    for size in sizes:
        for name, gen in tests.items():
            base_array = gen(size)
            for trial in range(3):
                t1 = time_sort(randomized_quicksort, base_array)
                t2 = time_sort(deterministic_quicksort, base_array)

                print(f"randomized,{name},{size},{trial},{t1:.6f}")
                print(f"deterministic,{name},{size},{trial},{t2:.6f}")

                results.append(("randomized", name, size, t1))
                results.append(("deterministic", name, size, t2))

    return results

# --------------------- GRAPH PLOTTING --------------------- #
def plot_results(results):
    data = {}
    for algo, test, size, t in results:
        key = (algo, test)
        if key not in data:
            data[key] = {}
        if size not in data[key]:
            data[key][size] = []
        data[key][size].append(t)

    # Compute averages
    averages = {}
    for key in data:
        averages[key] = {size: sum(times)/len(times) for size, times in data[key].items()}

    # Plot
    plt.title("QuickSort Performance Comparison")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Time (seconds)")

    for (algo, test), points in averages.items():
        sizes = sorted(points.keys())
        times = [points[s] for s in sizes]
        plt.plot(sizes, times, label=f"{algo}-{test}")

    plt.legend()
    plt.show()

# --------------------- RUN PROGRAM --------------------- #
if __name__ == "__main__":
    print("\nRunning benchmark and printing CSV...\n")
    results = run_benchmarks()

    print("\nGenerating graph...\n")
    plot_results(results)
