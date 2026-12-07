---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Additional Questions
pattern: Alternating Column Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Print Matrix in Column Wave Form

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, print all elements of the matrix in **column wave form**:
- Even-indexed columns (`0, 2, 4, ...`) are traversed from **top to bottom**.
- Odd-indexed columns (`1, 3, 5, ...`) are traversed from **bottom to top**.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 4
  1  2  3  4
  5  6  7  8
  9 10 11 12
  ```
- **Output:** `1 5 9 10 6 2 3 7 11 12 8 4`
- **Explanation:** Col `0` top-to-bottom (`1 5 9`), col `1` bottom-to-top (`10 6 2`), col `2` top-to-bottom (`3 7 11`), col `3` bottom-to-top (`12 8 4`).

**Example 2:**
- **Input:**
  ```text
  N = 4, M = 3
  1  2  3
  4  5  6
  7  8  9
  10 11 12
  ```
- **Output:** `1 4 7 10 11 8 5 2 3 6 9 12`

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Place the **column loop `j = 0 .. M - 1` on the outside** and the **row loop `i` on the inside**.
  - When `j % 2 == 0`, iterate `i` from `0` to `N - 1` (top-to-bottom); when `j % 2 != 0`, iterate `i` from `N - 1` down to `0` (bottom-to-top).
  - Always index `mat[i][j]` (`[row][col]`) even when `j` is the outer loop variable!

## Pattern Recognition
- **Why this pattern fits:** Column-major traversal with parity-controlled vertical direction (`j % 2 == 0` downward, `j % 2 != 0` upward) prints every element in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
Iterate column `j` from `0` to `m - 1`. If `j % 2 == 0`, print `mat[i][j]` for `i = 0 .. n - 1`; otherwise print `mat[i][j]` for `i = n - 1 .. 0`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. Loop `j` from `0` to `m - 1`:
   - If `j % 2 == 0`:
     - Loop `i` from `0` to `n - 1`: print `mat[i][j] + " "`.
   - Else:
     - Loop `i` from `n - 1` down to `0`: print `mat[i][j] + " "`.

### Java Code
```java
public class Solution {
    public static void printWaveArray(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        for (int j = 0; j < m; j++) {
            if (j % 2 == 0) {
                for (int i = 0; i < n; i++) {
                    System.out.print(mat[i][j] + " ");
                }
            } else {
                for (int i = n - 1; i >= 0; i--) {
                    System.out.print(mat[i][j] + " ");
                }
            }
        }
    }
}
```

### Dry Run
Input: `3 x 4` matrix `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
| Col `j` | `j % 2 == 0`? | Direction | Printed Elements |
| :--- | :--- | :--- | :--- |
| `0` | Yes | Top $\rightarrow$ Bottom (`0..2`) | `1 5 9` |
| `1` | No | Bottom $\rightarrow$ Top (`2..0`) | `10 6 2` |
| `2` | Yes | Top $\rightarrow$ Bottom (`0..2`) | `3 7 11` |
| `3` | No | Bottom $\rightarrow$ Top (`2..0`) | `12 8 4` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(1)$ — constant extra variables.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `1 x M`, `N x 1`):** `1 x M` prints left-to-right across the single row; `N x 1` prints top-to-bottom down column `0`.
- **Boundary Indices (`0`, `N - 1`):** Odd-column loop starts at `n - 1` and ends cleanly at `i >= 0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely prints elements without arithmetic; $-10^9 \le A[i][j] \le 10^9$ cannot overflow.

## Key Learnings
- Even when `j` (column) is the outer loop, keep the 2D array access as `mat[i][j]` (`mat[row][col]`)—swapping to `mat[j][i]` causes `ArrayIndexOutOfBoundsException` on rectangular matrices ($N \neq M$).

## Related Problems
- [[Concept - 2D Matrices]]
- [[Print Matrix in Row Wave Form]]

## When to Apply This Pattern
- Column-by-column zig-zag traversal over a 2D grid.

