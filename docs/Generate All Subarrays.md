---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Subarray Enumeration
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Generate All Subarrays

## Problem Statement
Given an integer array `A` of size $N$, return a 2D integer array containing **all contiguous subarrays** of `A` (in any order).

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3]`
- **Output:** `[[1], [1, 2], [1, 2, 3], [2], [2, 3], [3]]`
- **Explanation:** There are $\frac{3 \times 4}{2} = 6$ non-empty contiguous subarrays.

**Example 2:**
- **Input:** `A = [5, 2, 1, 4]`
- **Output:** `[[5], [5, 2], [5, 2, 1], [5, 2, 1, 4], [2], [2, 1], [2, 1, 4], [1], [1, 4], [4]]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 100$, $1 \le A[i] \le 10^5$.
- **Key Observations:**
  - An array of length $N$ has exactly $\text{total} = \frac{N(N + 1)}{2}$ non-empty contiguous subarrays.
  - Each subarray is uniquely determined by its start index `i` (`0 <= i < N`) and end index `j` (`i <= j < N`), having length `size = j - i + 1`.
  - Since $N \le 100$, $\frac{N(N+1)(N+2)}{6} \approx 1.7 \times 10^5$ total elements across all subarrays, so $O(N^3)$ generation and storage is completely feasible.

## Pattern Recognition
- **Why this pattern fits:** Materializing every contiguous slice `A[i .. j]` requires iterating over all start-end pairs `(i, j)` and copying each slice of length `j - i + 1`.

## Optimal
### Intuition
Allocate a jagged 2D array `subarrays` with $\frac{N(N + 1)}{2}$ rows. For every start index `i` and end index `j >= i`, allocate a row of size `j - i + 1`, copy `A[i .. j]` into it, and advance `index`.

### Approach
1. Guard empty array `A` (`return new int[0][]`).
2. Compute `total = n * (n + 1) / 2` and allocate `int[][] subarrays = new int[total][]`.
3. Initialize `index = 0`.
4. Loop `i` from `0` to `n - 1`:
   - Loop `j` from `i` to `n - 1`:
     - Set `size = j - i + 1` and allocate `subarrays[index] = new int[size]`.
     - Loop `k` from `i` to `j`: copy `subarrays[index][k - i] = A[k]`.
     - Increment `index`.
5. Return `subarrays`.

### Java Code
```java
public class Solution {
    public static int[][] solve(int[] A) {
        if (A.length == 0) {
            return new int[0][];
        }

        int n = A.length;
        int total = n * (n + 1) / 2;
        int[][] subarrays = new int[total][];
        int index = 0;

        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int size = j - i + 1;
                subarrays[index] = new int[size];

                for (int k = i; k <= j; k++) {
                    subarrays[index][k - i] = A[k];
                }
                index++;
            }
        }

        return subarrays;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3]` (`total = 3 * 4 / 2 = 6`)
| Step | `(i, j)` | `size` | `subarrays[index]` |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 0)` | `1` | `[1]` |
| 2 | `(0, 1)` | `2` | `[1, 2]` |
| 3 | `(0, 2)` | `3` | `[1, 2, 3]` |
| 4 | `(1, 1)` | `1` | `[2]` |
| 5 | `(1, 2)` | `2` | `[2, 3]` |
| 6 | `(2, 2)` | `1` | `[3]` |

### Complexity
- **Time Complexity:** $O(N^3)$ — $\frac{N(N+1)}{2}$ subarrays with average length $\frac{N+1}{3}$, matching the output size lower bound $\Omega(N^3)$.
- **Space Complexity:** $O(N^3)$ — stores all $\frac{N(N+1)(N+2)}{6}$ elements in the output jagged array.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Empty input returns `new int[0][]`; `[7]` returns `[[7]]` (`total = 1`).
- **Boundary Indices (`0`, `N - 1`):** Covers single-element subarrays (`i == j`) and the full array (`i = 0, j = N - 1`).
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Duplicate values still produce distinct subarrays for distinct index pairs `(i, j)`.

## Key Learnings
- A 1D array of length $N$ has $\frac{N(N + 1)}{2}$ non-empty subarrays, and whenever a problem actually asks to **return all subarrays**, $O(N^3)$ time and space is optimal because the output itself has $\Theta(N^3)$ integers.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Subarray in Given Range]]
- [[Sum of All Subarray Sums]]

## When to Apply This Pattern
- Explicitly constructing all contiguous subarrays when $N$ is small ($N \le 100$).

