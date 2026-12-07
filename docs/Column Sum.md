---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: Matrix Column-Wise Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Column Sum

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, compute the sum of elements in each column and return a 1D integer array of length $M$ containing the column sums.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3, 4],
       [5, 6, 7, 8],
       [9, 2, 3, 4]]
  ```
- **Output:** `[15, 10, 13, 16]`
- **Explanation:**
  - Column `0`: $1 + 5 + 9 = 15$
  - Column `1`: $2 + 6 + 2 = 10$
  - Column `2`: $3 + 7 + 3 = 13$
  - Column `3`: $4 + 8 + 4 = 16$

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $1 \le A[i][j] \le 10^3$.
- **Key Observations:**
  - There are $M = A[0].\text{length}$ columns, so the result array has length $M$.
  - Fixing column `j` in the outer loop (`0 .. cols - 1`) and iterating down all rows `i` (`0 .. rows - 1`) in the inner loop computes column `j`'s sum directly.

## Pattern Recognition
- **Why this pattern fits:** Column-by-column aggregation places the column index `j` on the outer loop and the row index `i` on the inner loop while keeping `A[i][j]` indexing order unchanged.

## Optimal
### Intuition
Allocate `result` of size `cols = A[0].length`. For each column `j` from `0` to `cols - 1`, reset `sum = 0`, iterate `i` from `0` to `rows - 1` adding `A[i][j]`, and store `sum` in `result[j]`.

### Approach
1. Let `rows = A.length` and `cols = A[0].length`.
2. Allocate `int[] result = new int[cols]`.
3. Loop `j` from `0` to `cols - 1`:
   - Initialize `int sum = 0`.
   - Loop `i` from `0` to `rows - 1`:
     - `sum += A[i][j];`
   - Store `result[j] = sum`.
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[][] A) {
        int rows = A.length;
        int cols = A[0].length;
        int[] result = new int[cols];

        for (int j = 0; j < cols; j++) {
            int sum = 0;
            for (int i = 0; i < rows; i++) {
                sum += A[i][j];
            }
            result[j] = sum;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 2, 3, 4]]`
| Step | Column `j` | Elements Summed (`i = 0..2`) | `result[j]` |
| :--- | :--- | :--- | :--- |
| 1 | `0` | `1 + 5 + 9` | `15` |
| 2 | `1` | `2 + 6 + 2` | `10` |
| 3 | `2` | `3 + 7 + 3` | `13` |
| 4 | `3` | `4 + 8 + 4` | `16` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(M)$ — output array storing one sum per column ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`1 x 1`):** Returns `[A[0][0]]`.
- **Boundary Indices (`1 x M` or `N x 1`):** Single-row matrix returns a copy of that row; single-column matrix returns a 1-element array containing the column total.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max column sum is $10^3 \times 10^3 = 10^6$, safely within `int`.

## Key Learnings
- Even when `j` is the outer loop and `i` is the inner loop, always index the matrix as `A[i][j]` (`A[row][col]`), never `A[j][i]`.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Row Sum]]
- [[Matrix Addition]]

## When to Apply This Pattern
- Per-column reductions (sum, max, min, count) across a 2D matrix.

