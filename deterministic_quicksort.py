# deterministic_quicksort.py
import random

def median_of_three(arr, low, high):
    """Select pivot as median of first, middle, and last element."""
    mid = (low + high) // 2
    pivot_candidates = [(arr[low], low), (arr[mid], mid), (arr[high], high)]
    pivot_candidates.sort(key=lambda x: x[0])
    return pivot_candidates[1][1]

def partition(arr, low, high):
    """Partition array around pivot."""
    pivot_index = median_of_three(arr, low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def deterministic_quicksort(arr, low, high):
    """Recursively apply Quicksort using median-of-three pivot selection."""
    if low < high:
        p = partition(arr, low, high)
        deterministic_quicksort(arr, low, p - 1)
        deterministic_quicksort(arr, p + 1, high)
