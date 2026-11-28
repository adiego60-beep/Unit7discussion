# Unit 7 Discussion: Sorting Algorithms

## Overview

For this assignment, I used bubble sort and merge sort in Python to sort different lists of numbers and compare how each method works.

## Implementation

Bubble sort compares numbers next to each other and swaps them when they are out of order. I added an early stopping condition so the program stops when no more swaps are needed.

Merge sort splits the list into smaller sections, sorts them recursively, and merges them back together. Both methods return a sorted list without changing the original list.

## Testing

I created two different datasets and compared the results from both sorting methods. I also included the following edge cases:

- Empty list
- Already sorted list
- Reverse-sorted list
- Duplicate values
- Single-element list

I used a larger dataset of 2,000 numbers to compare execution times.

## Real-World Example

I chose inventory management for my example. Sorting inventory quantities from lowest to highest can help identify which items are running low and need to be restocked.

## Reflection

Bubble sort was easier for me to work with since we had already used it in the Java lab. Merge sort took a little longer to understand because of the recursion and how the smaller lists come back together. Separating the merge function helped me understand that process better.

Bubble sort has an average and worst-case time complexity of O(n²), while merge sort has a time complexity of O(n log n). I would use bubble sort for smaller or nearly sorted lists and merge sort for larger datasets. The main tradeoff is that merge sort requires more memory.

## How to Run

Open `unit7_discussion.py` in Python IDLE and press F5. No user input is required.
