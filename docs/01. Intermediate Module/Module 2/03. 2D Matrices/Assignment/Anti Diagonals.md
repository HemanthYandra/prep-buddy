---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: Matrix Diagonal Traversal
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Anti Diagonals

## Problem Statement
Given an $N \times N$ square matrix `A`, return a 2D integer array of size $(2N - 1) \times N$ containing all of its **anti-diagonals** (elements sharing the same value of `row + column`). Any anti-diagonal with fewer than $N$ elements must have its remaining trailing positions padded with `0`.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
  ```
- **Output:**
  ```text
  [[1, 0, 0],
   [2, 4, 0],
   [3, 5, 7],
   [6, 8, 0],
   [9, 0, 0]]
  ```
- **Explanation:** The $2(3) - 1 = 5$ anti-diagonals are `[1]`, `[2, 4]`, `[3, 5, 7]`, `[6, 8]`, and `[9]`, each right-padded with `0` to length `3`.

**Example 2:**
- **Input:**
  ```text
  A = [[1, 2],
       [3, 4]]
  ```
- **Output:**
  ```text
  [[1, 0],
   [2, 3],
   [4, 0]]
  ```

## Constraints and Observations
- **Constraints:** $1 \le N \le 1000$, $1 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - For an $N \times N$ matrix, `row + col` ranges from `0` to `2N - 2`, giving exactly `2N - 1` anti-diagonals.
  - Every anti-diagonal starts on the **top row** `(0, 0) .. (0, N - 1)` or the **rightmost column** `(1, N - 1) .. (N - 1, N - 1)` (skipping `(0, N - 1)` in the second loop so it isn't counted twice).
  - From any starting cell `(i, j)`, moving down-left (`i++`, `j--`) visits every cell on that anti-diagonal in order.
  - Java initializes `new int[2 * n - 1][n]` to `0` by default, so trailing slots in shorter diagonals automatically contain the required `0` padding.

## Pattern Recognition
- **Why this pattern fits:** Grouping or walking cells by constant `r + c` via boundary start points (`top row` + `last column`) visits each cell in the matrix once in $O(N^2)$ time.

## Optimal
### Intuition
Allocate `result` of size `(2 * n - 1) x n`. Launch a down-left walk (`i++`, `j--`) from every cell in row `0` (`j = 0 .. n - 1`), and then from every remaining cell in column `n - 1` (`i = 1 .. n - 1`), writing each visited value sequentially into `result[d][idx++]`.

### Approach
1. Let `n = A.length` and allocate `int[][] result = new int[2 * n - 1][n]`.
2. Initialize anti-diagonal row pointer `d = 0`.
3. Loop `j` from `0` to `n - 1`:
   - Walk down-left from `(0, j)` into `result[d]` and increment `d`.
4. Loop `i` from `1` to `n - 1`:
   - Walk down-left from `(i, n - 1)` into `result[d]` and increment `d`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static int[][] diagonal(int[][] A) {
        int n = A.length;
        int[][] result = new int[2 * n - 1][n];
        int d = 0;

        // First N anti-diagonals starting along the top row
        for (int j = 0; j < n; j++) {
            fillAntiDiagonal(A, result, d, 0, j);
            d++;
        }

        // Remaining N - 1 anti-diagonals starting along the last column
        for (int i = 1; i < n; i++) {
            fillAntiDiagonal(A, result, d, i, n - 1);
            d++;
        }

        return result;
    }

    private static void fillAntiDiagonal(int[][] A, int[][] result, int d, int i, int j) {
        int n = A.length;
        int idx = 0;

        while (i < n && j >= 0) {
            result[d][idx] = A[i][j];
            i++;
            j--;
            idx++;
        }
    }
}
```

### Dry Run
Input: `A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` ($N = 3$)
| Step | Start `(i, j)` | Walk (`i++, j--`) | `d` | `result[d]` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `(0, 0)` | `(0,0)` | `0` | `[1, 0, 0]` |
| 2 | `(0, 1)` | `(0,1) -> (1,0)` | `1` | `[2, 4, 0]` |
| 3 | `(0, 2)` | `(0,2) -> (1,1) -> (2,0)` | `2` | `[3, 5, 7]` |
| 4 | `(1, 2)` | `(1,2) -> (2,1)` | `3` | `[6, 8, 0]` |
| 5 | `(2, 2)` | `(2,2)` | `4` | `[9, 0, 0]` |

### Complexity
- **Time Complexity:** $O(N^2)$ — every cell of the $N \times N$ matrix is visited once, and allocating/zero-initializing `(2N - 1) x N` takes $O(N^2)$.
- **Space Complexity:** $O(N^2)$ — output matrix of size $(2N - 1) \times N$.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `2 * 1 - 1 = 1` row; second loop (`i = 1; i < 1`) does not run, returning `[[A[0][0]]]`.
- **Boundary Indices (`(0, N - 1)` corner):** Covered once by the top-row loop (`j = n - 1`), and skipped by starting the column loop at `i = 1`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Values up to $10^9$ fit in `int` since no addition is performed.

## Key Learnings
- All cells on the same anti-diagonal share a constant `r + c` sum, and starting from the top row + right column (excluding duplicate corner `(0, N - 1)`) cleanly enumerates all `2N - 1` anti-diagonals.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Main Diagonal Sum]]

## When to Apply This Pattern
- Diagonal or anti-diagonal grouping/traversal in 2D grids where cells share `r + c` (anti-diagonals) or `r - c` (main diagonals).

