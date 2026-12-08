---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: In-Place Matrix Marker
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Row to Column Zero

## Problem Statement
Given an $N \times M$ 2D integer matrix `A`, if any element `A[i][j]` equals `0`, set **every element in row `i`** and **every element in column `j`** to `0`. Return the modified matrix.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3, 4],
       [5, 6, 7, 0],
       [9, 2, 0, 4]]
  ```
- **Output:**
  ```text
  [[1, 2, 0, 0],
   [0, 0, 0, 0],
   [0, 0, 0, 0]]
  ```
- **Explanation:** `A[1][3] == 0` and `A[2][2] == 0`, so rows `1` and `2` and columns `2` and `3` are all set to `0`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $0 \le A[i][j] \le 10^3$.
- **Key Observations:**
  - Zeroing rows/columns immediately while scanning causes a **chain reaction**, falsely zeroing rows/columns created by newly written `0`s.
  - Instead of allocating extra `rowZero[N]` and `colZero[M]` arrays ($O(N + M)$ space), reuse **row `0`** and **column `0`** of `A` itself as markers in $O(1)$ auxiliary space.
  - Save `firstRowZero` and `firstColZero` booleans *before* writing markers into row `0` and column `0`, and zero out row `0` / column `0` at the very end if those flags were `true`.

## Pattern Recognition
- **Why this pattern fits:** Repurposing the matrix's first row and first column as state flags eliminates $O(N + M)$ auxiliary marker arrays while preventing cascading zero-propagation bugs.

## Brute Force
### Intuition
Allocate a separate copy of `A` (or sentinel-mark affected cells), and whenever `A[i][j] == 0` in the original grid, zero out row `i` and column `j` in the copy.

### Approach
1. Create a copy `copy[N][M]` of `A`.
2. For every `(i, j)` where `A[i][j] == 0`:
   - Zero row `i` and column `j` in `copy`.
3. Return `copy`.

### Java Code
```java
public class Solution {
    public static int[][] solveBrute(int[][] A) {
        int rows = A.length;
        int cols = A[0].length;
        int[][] copy = new int[rows][cols];

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                copy[i][j] = A[i][j];
            }
        }

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                if (A[i][j] == 0) {
                    for (int c = 0; c < cols; c++) copy[i][c] = 0;
                    for (int r = 0; r < rows; r++) copy[r][j] = 0;
                }
            }
        }
        return copy;
    }
}
```

### Dry Run
| Step | Original Zero Found | Action on `copy` |
| :--- | :--- | :--- |
| 1 | `(1, 3)` | Zero row `1` and col `3` |
| 2 | `(2, 2)` | Zero row `2` and col `2` |

### Complexity
- **Time Complexity:** $O((N \times M) \cdot (N + M))$ worst case when many zeros exist.
- **Space Complexity:** $O(N \times M)$ for the cloned matrix.

## Better
### Intuition
Record which rows and columns contain at least one `0` in two boolean arrays `zeroRow[N]` and `zeroCol[M]`, then do a second pass to set `A[i][j] = 0` whenever `zeroRow[i] || zeroCol[j]`.

### Approach
1. Allocate `boolean[] zeroRow = new boolean[rows]` and `boolean[] zeroCol = new boolean[cols]`.
2. First pass: if `A[i][j] == 0`, set `zeroRow[i] = true` and `zeroCol[j] = true`.
3. Second pass: if `zeroRow[i] || zeroCol[j]`, set `A[i][j] = 0`.
4. Return `A`.

### Java Code
```java
public class Solution {
    public static int[][] solveBetter(int[][] A) {
        int rows = A.length;
        int cols = A[0].length;
        boolean[] zeroRow = new boolean[rows];
        boolean[] zeroCol = new boolean[cols];

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                if (A[i][j] == 0) {
                    zeroRow[i] = true;
                    zeroCol[j] = true;
                }
            }
        }

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                if (zeroRow[i] || zeroCol[j]) {
                    A[i][j] = 0;
                }
            }
        }
        return A;
    }
}
```

### Dry Run
| Step | Zero Found | Marker Arrays Updated |
| :--- | :--- | :--- |
| 1 | `(1, 3)` | `zeroRow[1] = true`, `zeroCol[3] = true` |
| 2 | `(2, 2)` | `zeroRow[2] = true`, `zeroCol[2] = true` |

### Complexity
- **Time Complexity:** $O(N \times M)$.
- **Space Complexity:** $O(N + M)$ for the two boolean arrays.

## Optimal
### Intuition
Use row `0` (`A[0][j]`) and column `0` (`A[i][0]`) of the input matrix itself as the row/column zero markers, while preserving whether row `0` or column `0` originally held a `0` in two boolean flags (`firstRowZero`, `firstColZero`).

### Approach
1. Scan row `0` to set `firstRowZero` and column `0` to set `firstColZero`.
2. Scan interior cells (`i = 1 .. rows - 1`, `j = 1 .. cols - 1`): if `A[i][j] == 0`, set `A[i][0] = 0` and `A[0][j] = 0`.
3. Scan interior cells (`i = 1 .. rows - 1`, `j = 1 .. cols - 1`): if `A[i][0] == 0 || A[0][j] == 0`, set `A[i][j] = 0`.
4. If `firstRowZero` is `true`, set all `A[0][j] = 0`.
5. If `firstColZero` is `true`, set all `A[i][0] = 0`.
6. Return `A`.

### Java Code
```java
public class Solution {
    public static int[][] solve(int[][] A) {
        int rows = A.length;
        int cols = A[0].length;

        boolean firstRowZero = false;
        boolean firstColZero = false;

        // Check if first row originally contains a zero
        for (int j = 0; j < cols; j++) {
            if (A[0][j] == 0) {
                firstRowZero = true;
                break;
            }
        }

        // Check if first column originally contains a zero
        for (int i = 0; i < rows; i++) {
            if (A[i][0] == 0) {
                firstColZero = true;
                break;
            }
        }

        // Use first row and first column as markers
        for (int i = 1; i < rows; i++) {
            for (int j = 1; j < cols; j++) {
                if (A[i][j] == 0) {
                    A[i][0] = 0;
                    A[0][j] = 0;
                }
            }
        }

        // Zero out interior cells based on markers
        for (int i = 1; i < rows; i++) {
            for (int j = 1; j < cols; j++) {
                if (A[i][0] == 0 || A[0][j] == 0) {
                    A[i][j] = 0;
                }
            }
        }

        // Zero out first row if needed
        if (firstRowZero) {
            for (int j = 0; j < cols; j++) {
                A[0][j] = 0;
            }
        }

        // Zero out first column if needed
        if (firstColZero) {
            for (int i = 0; i < rows; i++) {
                A[i][0] = 0;
            }
        }

        return A;
    }
}
```

### Dry Run
Input: `A = [[1, 2, 3, 4], [5, 6, 7, 0], [9, 2, 0, 4]]`
| Step | Phase | State / Action |
| :--- | :--- | :--- |
| 1 | Check row 0 & col 0 | `firstRowZero = false`, `firstColZero = false` |
| 2 | Mark interior zeros | `A[1][3] == 0` $\rightarrow$ `A[1][0]=0, A[0][3]=0`; `A[2][2] == 0` $\rightarrow$ `A[2][0]=0, A[0][2]=0` |
| 3 | Apply interior markers | Rows `1, 2` and cols `2, 3` in interior become `0` |
| 4 | Finalize row 0 & col 0 | Both flags `false`; row 0 is `[1, 2, 0, 0]`, col 0 is `[1, 0, 0]` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — constant number of passes over the matrix.
- **Space Complexity:** $O(1)$ auxiliary — only two boolean flags used beyond in-place modification.

## Edge Cases
- **Zero at `A[0][0]`:** Sets both `firstRowZero = true` and `firstColZero = true`, so both row `0` and column `0` are zeroed in steps 4–5.
- **Zero only in row `0` or only in column `0`:** Handled accurately because interior marking starts at `i = 1, j = 1` and steps 4–5 run after step 3.
- **`1 x M` or `N x 1` matrix:** Interior loops (`i = 1 .. rows - 1`, `j = 1 .. cols - 1`) skip cleanly, and steps 4–5 handle the single row or column.

## Key Learnings
- Never mutate a matrix in place during a single discovery pass when mutations can trigger false positives on unvisited cells; separate **marking** from **applying**, and store markers in row `0` / col `0` for $O(1)$ space.

## Related Problems
- [[Concept - 2D Matrices]]

## When to Apply This Pattern
- In-place 2D grid state propagation (`Set Matrix Zeroes`, Game of Life) where $O(1)$ auxiliary space is required.

