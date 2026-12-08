---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Homework
pattern: Matrix Anti-Diagonal Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Print All Anti-Diagonals

## Problem Statement
Given a matrix `A` of size $N \times M$, print all **anti-diagonals** of `A` (each on a new line, elements separated by spaces), where an anti-diagonal starts at a boundary cell and moves down-left (`(i + 1, j - 1)`) until reaching the matrix boundary.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 3
  1 2 3
  4 5 6
  7 8 9
  ```
- **Output:**
  ```text
  1
  2 4
  3 5 7
  6 8
  9
  ```

**Example 2:**
- **Input:**
  ```text
  N = 3, M = 4
  1 2 3 4
  5 6 7 8
  9 10 11 12
  ```
- **Output:**
  ```text
  1
  2 5
  3 6 9
  4 7 10
  8 11
  12
  ```

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Along any anti-diagonal, `i + j` is constant (`(i + 1) + (j - 1) = i + j`), and there are $N + M - 1$ anti-diagonals in total.
  - Every anti-diagonal starts at either:
    1. A cell in the **first row** `(0, j)` for `j = 0 .. M - 1` ($M$ diagonals).
    2. A cell in the **last column** `(i, M - 1)` for `i = 1 .. N - 1` ($N - 1$ diagonals, skipping `i = 0` since `(0, M - 1)` was already processed in step 1).
  - Each matrix cell belongs to **exactly one** anti-diagonal, so total work across all diagonals is $O(N \times M)$.

## Pattern Recognition
- **Why this pattern fits:** Decomposing a 2D diagonal sweep into two boundary-starting loops (top row `0 .. M - 1`, then right column `1 .. N - 1`) + a reusable `(i++, j--)` helper cleanly covers any $N \times M$ matrix in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
Iterate across all starting positions `(0, j)` (`0 <= j < M`) on the top row, then down all remaining starting positions `(i, M - 1)` (`1 <= i < N`) on the rightmost column. From each start `(i, j)`, step `i++` and `j--` while `i < n && j >= 0`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. **Top-row starts:** For `j` from `0` to `m - 1`:
   - Call `printDiagonals(mat, 0, j)` and print a newline.
3. **Last-column starts:** For `i` from `1` to `n - 1`:
   - Call `printDiagonals(mat, i, m - 1)` and print a newline.
4. Inside `printDiagonals(mat, i, j)`:
   - While `i < n && j >= 0`: print `mat[i][j] + " "`, then `i++` and `j--`.

### Java Code
```java
public class Solution {
    public static void printAllAntiDiagonals(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        // Start anti-diagonals from every column of the 0th row
        int i = 0;
        for (int j = 0; j < m; j++) {
            printDiagonals(mat, i, j);
            System.out.println();
        }

        // Start remaining anti-diagonals from the last column (skip row 0)
        int j = m - 1;
        for (i = 1; i < n; i++) {
            printDiagonals(mat, i, j);
            System.out.println();
        }
    }

    public static void printDiagonals(int[][] mat, int i, int j) {
        int n = mat.length;

        while (i < n && j >= 0) {
            System.out.print(mat[i][j] + " ");
            i++;
            j--;
        }
    }
}
```

### Dry Run
Input: `3 x 4` matrix `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
| Phase | Start `(i, j)` | Traversal `(i++, j--)` | Output Line |
| :--- | :--- | :--- | :--- |
| Top Row | `(0, 0)` | `(0, 0)` | `1` |
| Top Row | `(0, 1)` | `(0, 1) -> (1, 0)` | `2 5` |
| Top Row | `(0, 2)` | `(0, 2) -> (1, 1) -> (2, 0)` | `3 6 9` |
| Top Row | `(0, 3)` | `(0, 3) -> (1, 2) -> (2, 1)` | `4 7 10` |
| Last Col | `(1, 3)` | `(1, 3) -> (2, 2)` | `8 11` |
| Last Col | `(2, 3)` | `(2, 3)` | `12` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — every cell of the $N \times M$ matrix is visited once.
- **Space Complexity:** $O(1)$ — constant pointer variables.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`):** Top-row loop runs once for `(0, 0)` printing `mat[0][0]`; last-column loop (`i = 1; i < 1`) skips cleanly.
- **Boundary Indices (`1 x M` row vector, `N x 1` column vector):** `1 x M` prints $M$ single-element lines; `N x 1` prints $N$ single-element lines.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely prints elements with `i < n && j >= 0` bounds; starting the second loop at `i = 1` prevents printing the `(0, m - 1)` anti-diagonal twice.

## Key Learnings
- Always start the last-column loop at `i = 1` (not `i = 0`) because the top-right corner `(0, m - 1)` is already covered as the final iteration of the top-row loop.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Minor Diagonal Sum]]
- [[Principal Diagonal]]

## When to Apply This Pattern
- Traversing all anti-diagonals (`i + j = constant`) of a square or rectangular 2D matrix.

