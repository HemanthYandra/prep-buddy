---
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
pattern: Matrix Coordinate Mapping
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Transpose of a Matrix

## Problem Statement
Given a matrix `A` of size $N \times M$, return its **transpose**, where row `r` of `A` becomes column `r` of the result (dimension $M \times N$).

## Examples
- **Input:** `A = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]` ($3 \times 5$)
- **Output:** `[[1, 6, 11], [2, 7, 12], [3, 8, 13], [4, 9, 14], [5, 10, 15]]` ($5 \times 3$)
- **Explanation:** Element `A[r][c]` moves to `ans[c][r]`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $-10^9 \le A[r][c] \le 10^9$.
- **Key Observations:**
  - For a rectangular matrix ($N \neq M$), dimensions change from $N \times M$ to $M \times N$, so a new matrix `new int[M][N]` is required.
  - For every valid `r` (`0 .. N - 1`) and `c` (`0 .. M - 1`), `ans[c][r] = A[r][c]`.

## Pattern Recognition
- **Why Matrix Coordinate Mapping fits:** Swapping row and column coordinates directly constructs the transposed grid in one pass.

## Optimal
### Intuition
Allocate `int[][] ans = new int[M][N]` and copy `ans[c][r] = A[r][c]` across all rows and columns.

### Approach
1. Let `N = A.length` and `M = A[0].length`.
2. Create `int[][] ans = new int[M][N]`.
3. Loop `r` from `0` to `N - 1` and `c` from `0` to `M - 1`: set `ans[c][r] = A[r][c]`.
4. Return `ans`.

### Java Code
```java
public class Solution {
    public static int[][] transposeOptimal(int[][] A) {
        int n = A.length;
        int m = A[0].length;
        int[][] ans = new int[m][n];

        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                ans[c][r] = A[r][c];
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: $2 \times 3$ matrix `[[10, 20, 30], [14, 15, 18]]`
- `ans[0][0] = 10`, `ans[0][1] = 14` $\rightarrow$ `[10, 14]`
- `ans[1][0] = 20`, `ans[1][1] = 15` $\rightarrow$ `[20, 15]`
- `ans[2][0] = 30`, `ans[2][1] = 18` $\rightarrow$ `[30, 18]`.

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every cell once.
- **Space Complexity:** $O(N \times M)$ — allocates the $M \times N$ output matrix.

## Edge Cases
- **Single row ($1 \times M$):** Becomes an $M \times 1$ column matrix.
- **Single column ($N \times 1$):** Becomes a $1 \times N$ row matrix.

## Key Learnings
- Always check whether row and column counts can differ before assuming an in-place swap is possible.

## Related Problems
- [[Rotate Matrix by 90 Degrees]]

## When to Apply This Pattern
- Any matrix coordinate transformation requiring row-to-column index swapping.

