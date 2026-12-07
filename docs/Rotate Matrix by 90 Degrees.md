---
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
pattern: Transpose + Row Reversal
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Rotate Matrix by 90 Degrees

## Problem Statement
Given a matrix `mat` of size $N \times M$, rotate it by **$90^\circ$ clockwise** and return/output the rotated matrix (dimensions $M \times N$).

## Examples
- **Input:** `mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`
- **Output:** `[[7, 4, 1], [8, 5, 2], [9, 6, 3]]`
- **Explanation:** Transposing yields `[[1, 4, 7], [2, 5, 8], [3, 6, 9]]`; reversing each row yields `[[7, 4, 1], [8, 5, 2], [9, 6, 3]]`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $-10^9 \le mat[r][c] \le 10^9$.
- **Key Observations:**
  - A $90^\circ$ clockwise rotation maps `mat[r][c]` to column `N - 1 - r` of row `c` in an $M \times N$ matrix.
  - This equals **first transposing** ($N \times M \rightarrow M \times N$) and **then reversing each row** of the transposed matrix.

## Pattern Recognition
- **Why Transpose + Row Reversal fits:** Decomposing a $90^\circ$ clockwise rotation into coordinate transposition followed by two-pointer row reversal is clean, general across $N \times M$ grids, and runs in linear cell time.

## Brute Force
### Intuition
Directly place each original element `mat[r][c]` into its rotated destination `(c, N - 1 - r)` in a new matrix of size $M \times N$.

### Approach
1. Allocate `int[][] rotated = new int[M][N]`.
2. For `r` from `0` to `N - 1` and `c` from `0` to `M - 1`:
   - `rotated[c][N - 1 - r] = mat[r][c]`.
3. Return `rotated`.

### Java Code
```java
public class Solution {
    public static int[][] rotate90Direct(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;
        int[][] rotated = new int[m][n];

        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                rotated[c][n - 1 - r] = mat[r][c];
            }
        }
        return rotated;
    }
}
```

### Dry Run
Input: `[[1, 2], [3, 4]]` ($N = 2, M = 2$)
- `r=0, c=0 (1)` $\rightarrow$ `rotated[0][1] = 1`
- `r=0, c=1 (2)` $\rightarrow$ `rotated[1][1] = 2`
- `r=1, c=0 (3)` $\rightarrow$ `rotated[0][0] = 3`
- `r=1, c=1 (4)` $\rightarrow$ `rotated[1][0] = 4`
- Result: `[[3, 1], [4, 2]]`.

### Complexity
- **Time Complexity:** $O(N \times M)$.
- **Space Complexity:** $O(N \times M)$.

## Optimal
### Intuition
First compute the transpose (`M x N`), then reverse every row in place using two pointers (`left = 0, right = N - 1`).

### Approach
1. Compute `int[][] transposed = transpose(mat)` of size `M x N`.
2. For each row `i` from `0` to `M - 1`, reverse `transposed[i]` from `0` to `N - 1` using two pointers.
3. Return `transposed`.

### Java Code
```java
public class Solution {
    public static int[][] rotate90Optimal(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        int[][] transposed = new int[m][n];
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                transposed[c][r] = mat[r][c];
            }
        }

        for (int r = 0; r < m; r++) {
            int left = 0;
            int right = n - 1;
            while (left < right) {
                int temp = transposed[r][left];
                transposed[r][left] = transposed[r][right];
                transposed[r][right] = temp;
                left++;
                right--;
            }
        }
        return transposed;
    }
}
```

### Dry Run
Input: `[[1, 2, 3], [4, 5, 6]]` ($2 \times 3$)
- Transpose ($3 \times 2$): `[[1, 4], [2, 5], [3, 6]]`
- Reverse each row: `[[4, 1], [5, 2], [6, 3]]`.

### Complexity
- **Time Complexity:** $O(N \times M)$ — transpose plus row reversals.
- **Space Complexity:** $O(N \times M)$ — holds the transposed/rotated $M \times N$ matrix.

## Edge Cases
- **Rectangular matrix ($N \neq M$):** Transposed matrix has dimensions $M \times N$, and each reversed row has length $N$.
- **$1 \times 1$ matrix:** Returns `[[mat[0][0]]]`.

## Key Learnings
- $90^\circ$ clockwise rotation = Transpose + Reverse each row; $90^\circ$ counter-clockwise rotation = Reverse each row + Transpose.

## Related Problems
- [[Transpose of a Matrix]]

## When to Apply This Pattern
- Rotating 2D matrices by multiples of $90^\circ$.

