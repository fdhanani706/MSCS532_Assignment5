# quicksort_analysis.py
import time
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from deterministic_quicksort import deterministic_quicksort
from randomized_quicksort import randomized_quicksort

def measure_time(sort_func, arr):
    start = time.perf_counter()
    sort_func(arr, 0, len(arr) - 1)
    return time.perf_counter() - start

def generate_data(size, data_type):
    if data_type == "random":
        return np.random.randint(0, 10000, size).tolist()
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reverse":
        return list(range(size, 0, -1))
    else:
        raise ValueError("Invalid data type")

def run_analysis():
    sizes = [500, 1000, 5000, 10000]
    data_types = ["random", "sorted", "reverse"]
    results = []

    print("\n🔍 Running Advanced Quicksort Analysis...\n")

    for size in sizes:
        for dtype in data_types:
            arr = generate_data(size, dtype)
            arr_copy = arr.copy()

            t_det = measure_time(deterministic_quicksort, arr)
            t_rand = measure_time(randomized_quicksort, arr_copy)

            print(f"{dtype.capitalize():<10} | n={size:<6} | Deterministic={t_det:.5f}s | Randomized={t_rand:.5f}s")
            results.append((size, dtype, t_det, t_rand))

    df = pd.DataFrame(results, columns=["Size", "Type", "Deterministic", "Randomized"])
    df.to_csv("results.csv", index=False)
    print("\n✅ Results saved to results.csv")

    # Plot comparison
    for dtype in data_types:
        subset = df[df["Type"] == dtype]
        plt.plot(subset["Size"], subset["Deterministic"], label=f"Deterministic ({dtype})", linestyle='--')
        plt.plot(subset["Size"], subset["Randomized"], label=f"Randomized ({dtype})", linestyle='-')
    
    plt.xlabel("Input Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Deterministic vs Randomized Quicksort Performance")
    plt.legend()
    plt.grid(True)
    plt.savefig("quicksort_comparison_graph.png")
    print("📈 Graph saved as quicksort_comparison_graph.png")

if __name__ == "__main__":
    run_analysis()
