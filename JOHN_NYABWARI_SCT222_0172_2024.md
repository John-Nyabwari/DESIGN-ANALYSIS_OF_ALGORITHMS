# Quick Sort on A = {10, 15, 20, 30, 40}

## 1. Find the pivot

Always the 1st value is the pivot.

| Index | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| A | 10 | 15 | 20 | 30 | 40 |

low = 0, high = 4

## 2. Algorithm

```
Algorithm QuickSort(low, high) {
    if (low < high) {
        mid = partition(low, high)
        QuickSort(low, mid - 1)
        QuickSort(mid + 1, high)
    }
}
```

**Partition rules**

- Check if A[i] is ≤ pivot: if true, **increment i**
- Check if A[j] is > pivot: if true, **decrement j**
- If i < j, swap A[i] and A[j]
- If i ≥ j, swap the pivot with A[j]. The pivot is now in its final position (mid = j).

## 3. Solution (trace)

**Call 1: QuickSort(0, 4), pivot = 10**

- i: 10 ≤ 10 → i = 1; 15 ≤ 10 is false, so i stops at 1
- j: 40, 30, 20, 15 are all > 10, so j decrements to 0; 10 > 10 is false, so j stops at 0
- i ≥ j, so swap the pivot with A[0] (no change). **mid = 0**
- Left: QuickSort(0, −1) does nothing. Right: QuickSort(1, 4)

**Call 2: QuickSort(1, 4), pivot = 15** → i = 2, j = 1, mid = 1

- Left: nothing. Right: QuickSort(2, 4)

**Call 3: QuickSort(2, 4), pivot = 20** → i = 3, j = 2, mid = 2

- Left: nothing. Right: QuickSort(3, 4)

**Call 4: QuickSort(3, 4), pivot = 30** → i = 4, j = 3, mid = 3

- Left: nothing. Right: QuickSort(4, 4), where low < high is false, so it stops.

**Sorted array:** 10 15 20 30 40

## 4. Time complexity

### (a) Worst case, which is what this array gives with the 1st value as pivot

**Recurrence relation:** T(n) = T(n−1) + T(0) + (n−1)
≈ T(n−1) + n

Substitution:

T(n) = T(n−1) + n
= T(n−2) + (n−1) + n
= T(n−3) + (n−2) + (n−1) + n
⋮
= 1 + 2 + 3 + … + n
= n(n+1)/2

**T(n) = O(n²)**

## 5. Space complexity

Partitioning is done in place, so the space used is the recursion stack, which equals the **height of the tree**.

- **Worst case (this array):** QS(5) → QS(4) → QS(3) → QS(2) → QS(1), so the height = n and **S(n) = O(n)**

## 6. Summary

| Case | Recurrence | Time | Space |
|---|---|---|---|
| Worst (this array, 1st value as pivot) | T(n) = T(n−1) + n | O(n²) | O(n) |
| Best / average (balanced) | T(n) = 2T(n/2) + n | O(n log n) | O(log n) |

**Conclusion:** because the array is already sorted and the 1st value is always the pivot, Quick Sort on {10, 15, 20, 30, 40} runs in its worst case: **O(n²) time and O(n) space**. With balanced splits (for example, choosing the middle element 20 as pivot), it improves to **O(n log n) time and O(log n) space**.
