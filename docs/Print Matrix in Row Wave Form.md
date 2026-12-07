---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Additional Questions
pattern: Alternating Row Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Print Matrix in Row Wave Form

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, print all elements of the matrix in **row wave form**:
- Even-indexed rows (`0, 2, 4, ...`) are traversed from **left to right**.
- Odd-indexed rows (`1, 3, 5, ...`) are traversed from **right to left**.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 4
  1  2  3  4
  5  6  7  8
  9 10 11 12
  ```
- **Output:** `1 2 3 4 8 7 6 5 9 10 11 12`
- **Explanation:** Row `0` left-to-right (`1 2 3 4`), row `1` right-to-left (`8 7 6 5`), row `2` left-to-right (`9 10 11 12`).

**Example 2:**
- **Input:**
  ```text
  N = 4, M = 3
  1  2  3
  4  5  6
  7  8  9
  10 11 12
  ```
- **Output:** `1 2 3 6 5 4 7 8 9 12 11 10`

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - The outer loop always advances row by row (`i = 0 .. N - 1`).
  - The inner column loop direction depends solely on row parity (`i % 2 == 0` $\rightarrow$ `0 .. M - 1`; `i % 2 != 0` $\rightarrow$ `M - 1 .. 0`).
  - Each of the $N \times M$ cells is visited once without modifying the matrix or allocating extra memory.

## Pattern Recognition
- **Why this pattern fits:** Row-major matrix traversal with parity-controlled inner loop direction (`i % 2 == 0` forward, `i % 2 != 0` backward) prints the wave sequence in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
Iterate `i` from `0` to `n - 1`. If `i % 2 == 0`, print `mat[i][j]` for `j = 0 .. m - 1`; otherwise print `mat[i][j]` for `j = m - 1 .. 0`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. Loop `i` from `0` to `n - 1`:
   - If `i % 2 == 0`:
     - Loop `j` from `0` to `m - 1`: print `mat[i][j] + " "`.
   - Else:
     - Loop `j` from `m - 1` down to `0`: print `mat[i][j] + " "`.

### Java Code
```java
public class Solution {
    public static void printWaveArray(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        for (int i = 0; i < n; i++) {
            if (i % 2 == 0) {
                for (int j = 0; j < m; j++) {
                    System.out.print(mat[i][j] + " ");
                }
            } else {
                for (int j = m - 1; j >= 0; j--) {
                    System.out.print(mat[i][j] + " ");
                }
            }
        }
    }
}
```

### Dry Run
Input: `3 x 4` matrix `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
| Row `i` | `i % 2 == 0`? | Direction | Printed Elements |
| :--- | :--- | :--- | :--- |
| `0` | Yes | Left $\rightarrow$ Right (`0..3`) | `1 2 3 4` |
| `1` | No | Right $\rightarrow$ Left (`3..0`) | `8 7 6 5` |
| `2` | Yes | Left $\rightarrow$ Right (`0..3`) | `9 10 11 12` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(1)$ — no auxiliary storage used.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `1 x M`, `N x 1`):** `1 x M` prints left-to-right; `N x 1` prints down the single column (`j = 0`).
- **Boundary Indices (`0`, `M - 1`):** Odd-row loop starts at `m - 1` and terminates cleanly at `j >= 0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely prints matrix elements without arithmetic, so $-10^9 \le A[i][j] \le 10^9$ cannot overflow.

## Key Learnings
- Row-wave traversal is controlled by row-index parity (`i % 2 == 0`), whereas column-wave traversal swaps the outer and inner loops and checks column-index parity (`j % 2 == 0`).

## Related Problems
- [[Concept - 2D Matrices]]
- [[Print Matrix in Column Wave Form]]

## When to Apply This Pattern
- Snake / zig-zag row-by-row traversal over a 2D grid.

