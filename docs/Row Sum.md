---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: Matrix Row-Wise Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Row Sum

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, compute the sum of elements in each row and return a 1D integer array of length $N$ containing the row sums.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3, 4],
       [5, 6, 7, 8],
       [9, 2, 3, 4]]
  ```
- **Output:** `[10, 26, 18]`
- **Explanation:**
  - Row `0`: $1 + 2 + 3 + 4 = 10$
  - Row `1`: $5 + 6 + 7 + 8 = 26$
  - Row `2`: $9 + 2 + 3 + 4 = 18$

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $1 \le A[i][j] \le 10^3$.
- **Key Observations:**
  - There are $N = A.\text{length}$ rows, so the output array has size $N$.
  - Fixing row `i` in the outer loop and scanning columns `j = 0 .. A[i].length - 1` in the inner loop computes row `i`'s sum cleanly.

## Pattern Recognition
- **Why this pattern fits:** Row-by-row aggregation maps directly to an outer loop over rows `i` and an inner loop over columns `j`.

## Optimal
### Intuition
Allocate `result` of length `A.length`. For each row `i`, reset `sum = 0`, add every element `A[i][j]` across columns `j`, and store `sum` in `result[i]`.

### Approach
1. Allocate `int[] result = new int[A.length]`.
2. Loop `i` from `0` to `A.length - 1`:
   - Initialize `int sum = 0`.
   - Loop `j` from `0` to `A[i].length - 1`:
     - `sum += A[i][j];`
   - Store `result[i] = sum`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[][] A) {
        int[] result = new int[A.length];

        for (int i = 0; i < A.length; i++) {
            int sum = 0;
            for (int j = 0; j < A[i].length; j++) {
                sum += A[i][j];
            }
            result[i] = sum;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 2, 3, 4]]`
| Step | Row `i` | Elements Summed | `result[i]` |
| :--- | :--- | :--- | :--- |
| 1 | `0` | `1 + 2 + 3 + 4` | `10` |
| 2 | `1` | `5 + 6 + 7 + 8` | `26` |
| 3 | `2` | `9 + 2 + 3 + 4` | `18` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(N)$ — output array storing one sum per row ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`1 x 1`):** Returns `[A[0][0]]`.
- **Boundary Indices (`1 x M` or `N x 1`):** Single-row matrix returns a 1-element array; single-column matrix returns `[A[0][0], A[1][0], ...]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max row sum is $10^3 \times 10^3 = 10^6$, which fits safely in `int`.

## Key Learnings
- Reset `sum = 0` inside the outer row loop so previous row totals do not bleed into the next row.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Column Sum]]
- [[Matrix Addition]]

## When to Apply This Pattern
- Per-row reductions (sum, max, min, count) across a 2D matrix.

