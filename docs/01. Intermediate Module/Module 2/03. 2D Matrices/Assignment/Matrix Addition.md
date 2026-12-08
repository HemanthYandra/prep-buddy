---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: Matrix Element-Wise Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Matrix Addition

## Problem Statement
Given two 2D integer arrays `A` and `B` of the same dimensions $N \times M$, return a new 2D integer array `result` representing the element-wise sum of the two matrices (`result[i][j] = A[i][j] + B[i][j]`).

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
  B = [[9, 8, 7],
       [6, 5, 4],
       [3, 2, 1]]
  ```
- **Output:**
  ```text
  [[10, 10, 10],
   [10, 10, 10],
   [10, 10, 10]]
  ```
- **Explanation:** Each cell `(i, j)` in the result is `A[i][j] + B[i][j]`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $1 \le A[i][j], B[i][j] \le 1000$.
- **Key Observations:**
  - Both matrices share identical row count (`A.length`) and column count (`A[0].length`).
  - Every cell `(i, j)` is independent and computed in $O(1)$ time.

## Pattern Recognition
- **Why this pattern fits:** Transforming two identically sized grids cell-by-cell requires a standard nested row-column traversal across all $N \times M$ cells.

## Optimal
### Intuition
Allocate a new `result` matrix of size `rows x cols` and iterate through every row `i` and column `j`, storing `A[i][j] + B[i][j]` into `result[i][j]`.

### Approach
1. Let `rows = A.length` and `cols = A[0].length`.
2. Allocate `int[][] result = new int[rows][cols]`.
3. Loop `i` from `0` to `rows - 1`:
   - Loop `j` from `0` to `cols - 1`:
     - Set `result[i][j] = A[i][j] + B[i][j]`.
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int[][] solve(int[][] A, int[][] B) {
        int rows = A.length;
        int cols = A[0].length;
        int[][] result = new int[rows][cols];

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                result[i][j] = A[i][j] + B[i][j];
            }
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [[1, 2], [3, 4]]`, `B = [[5, 6], [7, 8]]`
| Step | `(i, j)` | `A[i][j] + B[i][j]` | `result[i][j]` |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 0)` | `1 + 5` | `6` |
| 2 | `(0, 1)` | `2 + 6` | `8` |
| 3 | `(1, 0)` | `3 + 7` | `10` |
| 4 | `(1, 1)` | `4 + 8` | `12` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(N \times M)$ — allocates the output matrix of size $N \times M$ ($O(1)$ auxiliary if modifying `A` in place is allowed).

## Edge Cases
- **Empty / Minimum Input (`N = 1, M = 1`):** Single cell `[[a]] + [[b]]` returns `[[a + b]]`.
- **Boundary Indices (`0`, `N - 1`, `M - 1`):** Rectangular grids ($N \neq M$) work cleanly because `rows = A.length` and `cols = A[0].length` are tracked separately.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max sum per cell is $1000 + 1000 = 2000$, safely within `int`.

## Key Learnings
- Always separate `rows = A.length` and `cols = A[0].length` rather than assuming a square matrix.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Row Sum]]
- [[Column Sum]]

## When to Apply This Pattern
- Element-wise arithmetic or comparison between two matrices of matching dimensions.

