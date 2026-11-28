"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

This program compares Bubble Sort and Merge Sort using
different datasets and edge cases.
"""

from time import perf_counter


def bubble_sort(lst):
    # Make a copy so the original list does not change.
    result = lst.copy()
    n = len(result)

    for i in range(n - 1):
        swapped = False

        # Compare neighboring values in the unsorted portion.
        for j in range(n - i - 1):

            # Swap values if they are out of order.
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # Stop early if no swaps were needed.
        if not swapped:
            break

    return result


def merge_sort(lst):
    # Empty lists and single values are already sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list into two smaller halves.
    midpoint = len(lst) // 2

    # Recursively sort both halves.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    # Combine the sorted halves.
    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    # Compare values from both halves.
    while i < len(left) and j < len(right):

        # Add the smaller value to the result.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any values remaining in either half.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # DATASET #1
    # ===============================

    print("\n=== DATASET #1 ===")

    dataset1 = [42, 15, 78, 9, 31, 64, 23, 50]

    print("Original list:", dataset1)
    print("Bubble Sort:", bubble_sort(dataset1))
    print("Merge Sort:", merge_sort(dataset1))
    print("Results match:",
          bubble_sort(dataset1) == merge_sort(dataset1))

    # ===============================
    # DATASET #2
    # ===============================

    print("\n=== DATASET #2 ===")

    dataset2 = [95, 12, 47, 83, 26, 71, 38, 5, 60, 19]

    print("Original list:", dataset2)
    print("Bubble Sort:", bubble_sort(dataset2))
    print("Merge Sort:", merge_sort(dataset2))
    print("Results match:",
          bubble_sort(dataset2) == merge_sort(dataset2))

    # ===============================
    # EDGE CASE TESTS
    # ===============================

    print("\n=== EDGE CASE TESTS ===")

    edge_cases = [
        ("Empty list", [],
         "There are no values to compare."),

        ("Already sorted list", [10, 20, 30, 40],
         "Bubble Sort stops early because no swaps are needed."),

        ("Reverse-sorted list", [50, 40, 30, 20, 10],
         "The values must be rearranged into ascending order."),

        ("Duplicate values", [7, 3, 7, 2, 3],
         "Duplicate values are preserved during sorting."),

        ("Single-element list", [25],
         "One value is already sorted.")
    ]

    for name, values, explanation in edge_cases:
        print("\nTest:", name)
        print("Original:", values)
        print("Bubble Sort:", bubble_sort(values))
        print("Merge Sort:", merge_sort(values))
        print("Explanation:", explanation)

        # Verify that both algorithms return the correct result.
        assert bubble_sort(values) == sorted(values)
        assert merge_sort(values) == sorted(values)

    print("\nAll edge case tests passed.")

    # ===============================
    # PERFORMANCE COMPARISON
    # ===============================

    print("\n=== PERFORMANCE COMPARISON ===")

    # Use the same larger dataset for a fair comparison.
    large_dataset = list(range(2000, 0, -1))

    start = perf_counter()
    bubble_result = bubble_sort(large_dataset)
    bubble_time = perf_counter() - start

    start = perf_counter()
    merge_result = merge_sort(large_dataset)
    merge_time = perf_counter() - start

    print("Dataset size:", len(large_dataset))
    print(f"Bubble Sort time: {bubble_time:.6f} seconds")
    print(f"Merge Sort time: {merge_time:.6f} seconds")
    print("Results match:", bubble_result == merge_result)

    # ===============================
    # REAL-WORLD APPLICATION
    # ===============================

    print("\n=== REAL-WORLD APPLICATION ===")

    # Example of sorting equipment inventory quantities.
    quantities = [120, 35, 8, 64, 15, 92, 4, 50]

    print("Original inventory quantities:", quantities)
    print("Bubble Sort:", bubble_sort(quantities))
    print("Merge Sort:", merge_sort(quantities))

    print("Sorting inventory quantities helps identify")
    print("items with low stock that may need replenishment.")


if __name__ == "__main__":
    main()
