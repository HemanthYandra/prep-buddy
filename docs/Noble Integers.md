---
track: Intermediate
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
source: Assignment
pattern: Sort + Index Rank Comparison
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Noble Integers

## Problem Statement
Given an array `A` of $N$ **distinct integers**, find and return the **count of noble integers** in `A`. An element `A[i]` is a **noble integer** if the number of elements **strictly smaller** than `A[i]` equals `A[i]`.

## Examples
**Example 1:**
- **Input:** `A = [1, -5, 3, 5, -10, 4]`
- **Output:** `3`
- **Explanation:** After sorting: `[-10, -5, 1, 3, 4, 5]`. Elements with `A[i] == i` are `3` (index `3`), `4` (index `4`), and `5` (index `5`) — total `3`.

**Example 2:**
- **Input:** `A = [0, 1, 2, 3]`
- **Output:** `4`
- **Explanation:** All four elements satisfy `A[i] == i`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$, all elements in `A` are **distinct**.
- **Key Observations:**
  - When `A` is sorted in ascending order and **all elements are distinct**, the 0-based index `i` of `A[i]` is **exact** for the count of elements strictly smaller than `A[i]` (`A[0], A[1], ..., A[i - 1]`).
  - Therefore, `A[i]` is noble if and only if `A[i] == i`.
  - Negative numbers can never be noble because the count of smaller elements is always $\ge 0$.

## Pattern Recognition
- **Why this pattern fits:** Sorting transforms a global rank query ("how many elements are smaller than `A[i]`?") into a direct $O(1)$ index check `A[i] == i` in $O(N \log N)$ total time.

## Brute Force
### Intuition
For each element `A[i]`, scan the entire array to count how many elements `A[j] < A[i]`, and increment `count` if that count equals `A[i]`.

### Approach
1. Initialize `count = 0`.
2. For `i` from `0` to `N - 1`:
   - Count `j` in `0 .. N - 1` where `A[j] < A[i]`.
   - If `smaller == A[i]`, increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int findCountBrute(int[] A) {
        int n = A.length;
        int count = 0;

        for (int i = 0; i < n; i++) {
            int smaller = 0;
            for (int j = 0; j < n; j++) {
                if (A[j] < A[i]) {
                    smaller++;
                }
            }
            if (smaller == A[i]) {
                count++;
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [1, -5, 3, 5, -10, 4]`
- `3` has `3` smaller elements (`-10, -5, 1`), `5` has `5`, `4` has `4` $\rightarrow$ `3`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sort `A` in ascending order. Because all elements are distinct, index `i` equals the exact number of elements strictly less than `A[i]`, so count every index `i` where `A[i] == i`.

### Approach
1. Guard empty array (`A.length == 0`) by returning `0`.
2. Sort `A` using `Arrays.sort(A)`.
3. Initialize `count = 0`.
4. Loop `i` from `0` to `A.length - 1`:
   - If `A[i] == i`, increment `count`.
5. Return `count`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int findCount(int[] A) {
        if (A.length == 0) {
            return 0;
        }

        Arrays.sort(A);

        int count = 0;
        for (int i = 0; i < A.length; i++) {
            if (A[i] == i) {
                count++;
            }
        }

        return count;
    }
}
```

### Dry Run
Input: `A = [1, -5, 3, 5, -10, 4]` $\rightarrow$ Sorted: `[-10, -5, 1, 3, 4, 5]`
| Step (`i`) | `A[i]` | Smaller Count (`i`) | `A[i] == i`? | `count` |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `-10` | `0` | No | `0` |
| `1` | `-5` | `1` | No | `0` |
| `2` | `1` | `2` | No | `0` |
| `3` | `3` | `3` | Yes | `1` |
| `4` | `4` | `4` | Yes | `2` |
| `5` | `5` | `5` | Yes | `3` |

### Complexity
- **Time Complexity:** $O(N \log N)$ — sorting dominates, followed by an $O(N)$ scan.
- **Space Complexity:** $O(1)$ auxiliary space (excluding Java's dual-pivot quicksort stack).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[0]` returns `1`, while `[5]` or `[-1]` returns `0`.
- **Boundary Indices (`0`, `N - 1`):** `0` at index `0` is noble; `N - 1` at index `N - 1` is noble.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative values never match `i >= 0`; **note** that if duplicates exist, `A[i] == i` breaks and must be replaced by tracking the first occurrence index (see [[Noble Integers (Duplicates Allowed)]]).

## Key Learnings
- In a **distinct** sorted array, 0-based index `i` directly equals the count of elements strictly smaller than `A[i]`.

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]
- [[Noble Integers (Duplicates Allowed)]]
- [[Noble Integer (Count of Greater Elements)]]

## When to Apply This Pattern
- Rank/order-statistic conditions on an array of distinct elements.