---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Homework
pattern: 2D Matrix Coordinate Mapping
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Transpose of a Rectangular Matrix

## Problem Statement
Given a **rectangular matrix** `A` of size $N \times M$, find and return its **transpose** as a new matrix of size $M \times N$, where `result[j][i] = A[i][j]` for every $0 \le i < N$ and $0 \le j < M$.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 4
  1 2 3 4
  5 6 7 8
  9 10 11 12
  ```
- **Output:**
  ```text
  1 5 9
  2 6 10
  3 7 11
  4 8 12
  ```
- **Explanation:** A $3 \times 4$ matrix transposes into a $4 \times 3$ matrix by mapping `(i, j)` $\rightarrow$ `(j, i)`.

**Example 2:**
- **Input:**
  ```text
  N = 2, M = 3
  1 2 3
  4 5 6
  ```
- **Output:**
  ```text
  1 4
  2 5
  3 6
  ```

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Unlike a square $N \times N$ matrix, a rectangular $N \times M$ matrix ($N \neq M$) changes dimensions when transposed ($N \times M \rightarrow M \times N$), so it cannot be transposed in-place via simple diagonal swaps.
  - Allocating `int[][] result = new int[m][n]` and copying `result[j][i] = mat[i][j]` visits every element once in $O(N \times M)$ time and $O(N \times M)$ space.

## Pattern Recognition
- **Why this pattern fits:** Out-of-place 2D coordinate transposition maps `(row, col)` $\rightarrow$ `(col, row)` into an $M \times N$ output grid in a single $O(N \times M)$ sweep.

## Optimal
### Intuition
Allocate `result` with `m` rows and `n` columns (`new int[m][n]`), iterate over every cell `(i, j)` of `mat`, assign `result[j][i] = mat[i][j]`, and return `result`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. Allocate `int[][] result = new int[m][n]`.
3. Loop `i` from `0` to `n - 1`:
   - Loop `j` from `0` to `m - 1`:
     - `result[j][i] = mat[i][j];`
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int[][] transpose(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        int[][] result = new int[m][n];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                result[j][i] = mat[i][j];
            }
        }

        return result;
    }
}
```

### Dry Run
Input: `mat = [[1, 2, 3], [4, 5, 6]]` ($n = 2, m = 3 \rightarrow \text{result is } 3 \times 2$)
| `(i, j)` | `mat[i][j]` | Assigned `result[j][i]` |
| :--- | :--- | :--- |
| `(0, 0)` | `1` | `result[0][0] = 1` |
| `(0, 1)` | `2` | `result[1][0] = 2` |
| `(0, 2)` | `3` | `result[2][0] = 3` |
| `(1, 0)` | `4` | `result[0][1] = 4` |
| `(1, 1)` | `5` | `result[1][1] = 5` |
| `(1, 2)` | `6` | `result[2][1] = 6` |

Result: `[[1, 4], [2, 5], [3, 6]]`.

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits all $N \times M$ cells once.
- **Space Complexity:** $O(N \times M)$ — required for the $M \times N$ output matrix.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[7]]` returns `[[7]]`.
- **Boundary Indices (`1 x M` row vector, `N x 1` column vector):** A `1 x 4` row vector transposes into a `4 x 1` column vector without index errors because `result` is sized `[m][n]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely copies integer values without arithmetic, so $-10^9 \le A[i][j] \le 10^9$ cannot overflow.

## Key Learnings
- Always allocate the transposed rectangular matrix as `new int[m][n]` (swapping `n` and `m`), whereas in-place `j = i + 1` swaps apply **only** when $N == M$.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Transpose of a Matrix]]
- [[Rotate Matrix by 90 Degrees]]

## When to Apply This Pattern
- Transposing a rectangular $N \times M$ matrix or reorienting rows into columns when $N \neq M$.

