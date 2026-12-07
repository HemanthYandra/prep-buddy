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

# Reverse Each Row of a Matrix

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, reverse the elements within **each row** of `A` **in-place** (keeping the top-to-bottom order of rows unchanged) and return `A`.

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
  4  3  2  1
  8  7  6  5
  12 11 10 9
  ```
- **Explanation:** Each row `A[i]` is reversed horizontally in place.

**Example 2:**
- **Input:**
  ```text
  N = 2, M = 5
  1  2  3  4  5
  6  7  8  9 10
  ```
- **Output:**
  ```text
  5  4  3  2  1
  10 9  8  7  6
  ```

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Each row `A[i]` is a 1D array of length `M` (`0 .. M - 1`).
  - Applying opposite-end two pointers (`l = 0`, `r = M - 1`, swapping `A[i][l]` and `A[i][r]` while `l < r`) reverses every row in-place in $O(N \times M)$ time and $O(1)$ space.
  - This is the exact horizontal reflection subroutine used in [[Rotate Matrix]] (90° clockwise rotation after transpose).

## Pattern Recognition
- **Why this pattern fits:** Reversing each row horizontally applies `Pattern - Two Pointers (Opposite Ends)` independently to every row of the matrix in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
For each row `i` from `0` to `n - 1`, initialize `l = 0` and `r = m - 1`, swap `A[i][l]` and `A[i][r]` while `l < r`, and return `A`.

### Approach
1. Let `n = A.length` and `m = A[0].length`.
2. Loop `i` from `0` to `n - 1`:
   - Set `l = 0` and `r = m - 1`.
   - While `l < r`:
     - Swap `A[i][l]` and `A[i][r]`.
     - Increment `l` and decrement `r`.
3. Return `A`.

### Java Code
```java
public class Solution {
    public static int[][] reverseEachRow(int[][] A) {
        int n = A.length;
        int m = A[0].length;

        for (int i = 0; i < n; i++) {
            int l = 0;
            int r = m - 1;
            while (l < r) {
                int temp = A[i][l];
                A[i][l] = A[i][r];
                A[i][r] = temp;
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
| Row `i` | Swaps (`l <-> r`) | Reversed Row `A[i]` |
| :--- | :--- | :--- |
| `0` | `(0 <-> 3), (1 <-> 2)` | `[4, 3, 2, 1]` |
| `1` | `(0 <-> 3), (1 <-> 2)` | `[8, 7, 6, 5]` |
| `2` | `(0 <-> 3), (1 <-> 2)` | `[12, 11, 10, 9]` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — performs $N \times \lfloor M / 2 \rfloor$ swaps.
- **Space Complexity:** $O(1)$ — in-place element swaps.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `N x 1`):** When `m == 1`, `l = 0, r = 0`, so `while (l < r)` does nothing and returns `A` unchanged.
- **Boundary Indices (Odd vs. Even `M`):** `l < r` avoids self-swapping the center column when `M` is odd.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely swaps elements in place; no arithmetic overflow possible.

## Key Learnings
- Reversing each row (`A[i][l] <-> A[i][r]`) mirrors the matrix horizontally, whereas reversing each column (`A[l][j] <-> A[r][j]`) mirrors the matrix vertically.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Reverse Each Column of a Matrix]]
- [[Rotate Matrix by 90 Degrees]]
- [[Pattern - Two Pointers (Opposite Ends)]]

## When to Apply This Pattern
- Horizontal reflection of a 2D matrix or as the second step of a 90° clockwise matrix rotation.

