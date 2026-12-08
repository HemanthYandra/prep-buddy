---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Additional Questions
pattern: Two Pointers (Opposite Ends)
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Reverse Each Column of a Matrix

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, reverse the elements within **each column** of `A` **in-place** (keeping the left-to-right order of columns unchanged) and return `A`.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 4
  1  2  3  4
  5  6  7  8
  9 10 11 12
  ```
- **Output:**
  ```text
  9 10 11 12
  5  6  7  8
  1  2  3  4
  ```
- **Explanation:** Each column `j` (`0..3`) is reversed vertically in place.

**Example 2:**
- **Input:**
  ```text
  N = 4, M = 3
  1  2  3
  4  5  6
  7  8  9
  10 11 12
  ```
- **Output:**
  ```text
  10 11 12
  7  8  9
  4  5  6
  1  2  3
  ```

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Each column `j` (`0 <= j < M`) has `N` row entries (`0 .. N - 1`).
  - Using opposite-end two pointers `l = 0` and `r = N - 1` and swapping `A[l][j]` with `A[r][j]` while `l < r` reverses column `j` in-place.
  - *(Note: Reversing every column is equivalent to reversing the top-to-bottom row references `A[l] <-> A[r]` in $O(N)$ pointer swaps.)*

## Pattern Recognition
- **Why this pattern fits:** Vertical reversal of each column applies `Pattern - Two Pointers (Opposite Ends)` along the row dimension (`0 .. N - 1`) for every column `j` in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
For each column `j` from `0` to `m - 1`, initialize `l = 0` and `r = n - 1`, swap `A[l][j]` and `A[r][j]` while `l < r`, and return `A`.

### Approach
1. Let `n = A.length` and `m = A[0].length`.
2. Loop `j` from `0` to `m - 1`:
   - Set `l = 0` and `r = n - 1`.
   - While `l < r`:
     - Swap `A[l][j]` and `A[r][j]`.
     - Increment `l` and decrement `r`.
3. Return `A`.

### Java Code
```java
public class Solution {
    public static int[][] reverseEachColumn(int[][] A) {
        int n = A.length;
        int m = A[0].length;

        for (int j = 0; j < m; j++) {
            int l = 0;
            int r = n - 1;

            while (l < r) {
                int temp = A[l][j];
                A[l][j] = A[r][j];
                A[r][j] = temp;
                l++;
                r--;
            }
        }

        return A;
    }
}
```

### Dry Run
Input: `3 x 4` matrix `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
| Col `j` | Swaps (`l <-> r`) | Resulting Column `j` (Top $\rightarrow$ Bottom) |
| :--- | :--- | :--- |
| `0` | `(0 <-> 2)` (`1 <-> 9`) | `[9, 5, 1]` |
| `1` | `(0 <-> 2)` (`2 <-> 10`) | `[10, 6, 2]` |
| `2` | `(0 <-> 2)` (`3 <-> 11`) | `[11, 7, 3]` |
| `3` | `(0 <-> 2)` (`4 <-> 12`) | `[12, 8, 4]` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — performs $M \times \lfloor N / 2 \rfloor$ element swaps.
- **Space Complexity:** $O(1)$ — in-place element swaps.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `1 x M`):** When `n == 1`, `l = 0, r = 0`, so `while (l < r)` skips cleanly and returns `A` unchanged.
- **Boundary Indices (Odd vs. Even `N`):** `l < r` leaves the middle row untouched when `N` is odd.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely swaps elements in place; no arithmetic overflow possible.

## Key Learnings
- When reversing columns (`j = 0 .. M - 1`), initialize `r = n - 1` (row count minus 1, **not** `m - 1`) and index `A[l][j]` / `A[r][j]`.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Reverse Each Row of a Matrix]]
- [[Rotate Matrix 90 Degrees Anti-Clockwise]]
- [[Pattern - Two Pointers (Opposite Ends)]]

## When to Apply This Pattern
- Vertical reflection of a 2D matrix or as the second step of a 90° anti-clockwise matrix rotation.

