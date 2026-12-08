---
track: Advanced
module: Advanced Module 1
topic: Two Dimensional Arrays
source: Assignment
pattern: 2D Contribution Technique
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Sum of All Submatrices

## Problem Statement
Given a 2D integer matrix `A` of dimensions $N \times N$ (or $N \times M$), compute and return the **sum of elements across all possible contiguous submatrices** of `A`.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 1],
       [1, 1]]
  ```
- **Output:** `16`
- **Explanation:**
  - Four $1 \times 1$ submatrices: sum $= 4 \times 1 = 4$
  - Four $1 \times 2$ / $2 \times 1$ submatrices: sum $= 4 \times 2 = 8$
  - One $2 \times 2$ submatrix: sum $= 1 \times 4 = 4$
  - Total $= 4 + 8 + 4 = 16$.

**Example 2:**
- **Input:**
  ```text
  A = [[1, 2],
       [3, 4]]
  ```
- **Output:** `40`

## Constraints and Observations
- **Constraints:** $1 \le N \le 30$, $0 \le A[i][j] \le 10$.
- **Key Observations:**
  - Enumerating all submatrices takes $O(N^4)$ submatrices ($O(N^6)$ naively, or $O(N^4)$ with 2D prefix sums).
  - By the **Contribution Technique**, a submatrix is uniquely defined by its **top-left corner `(r1, c1)`** and **bottom-right corner `(r2, c2)`**.
  - Cell `A[i][j]` is contained inside a submatrix iff:
    - $0 \le r_1 \le i$ (**`i + 1`** choices for top row) and $0 \le c_1 \le j$ (**`j + 1`** choices for left column) $\implies \text{topLeft} = (i + 1)(j + 1)$
    - $i \le r_2 < N$ (**`N - i`** choices for bottom row) and $j \le c_2 < M$ (**`M - j`** choices for right column) $\implies \text{bottomRight} = (N - i)(M - j)$
  - Therefore, `A[i][j]` appears in exactly **`(i + 1) * (j + 1) * (N - i) * (M - j)`** submatrices!
  - Summing `contribution * A[i][j]` over all $N \times M$ cells computes the exact answer in **$O(N \times M)$ time** and **$O(1)$ space**.

## Pattern Recognition
- **Why this pattern fits:** Whenever we need the sum over all contiguous subarrays/submatrices, counting how many sub-regions include each element `(i, j)` collapses nested region enumeration into a single $O(N \times M)$ pass (`Pattern - Contribution Technique`).

## Brute Force
### Intuition
Enumerate every valid top-left `(r1, c1)` and bottom-right `(r2, c2)` pair, sum all elements inside `[r1..r2][c1..c2]`, and accumulate into `total`.

### Approach
1. Initialize `total = 0`.
2. Loop `r1 = 0 .. N - 1`, `c1 = 0 .. M - 1`, `r2 = r1 .. N - 1`, `c2 = c1 .. M - 1`:
   - Loop `r = r1 .. r2` and `c = c1 .. c2`: `total += A[r][c]`.
3. Return `total`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[][] A) {
        int n = A.length;
        int m = A[0].length;
        int total = 0;

        for (int r1 = 0; r1 < n; r1++) {
            for (int c1 = 0; c1 < m; c1++) {
                for (int r2 = r1; r2 < n; r2++) {
                    for (int c2 = c1; c2 < m; c2++) {
                        for (int r = r1; r <= r2; r++) {
                            for (int c = c1; c <= c2; c++) {
                                total += A[r][c];
                            }
                        }
                    }
                }
            }
        }
        return total;
    }
}
```

### Dry Run
Input: `[[1, 1], [1, 1]]`
- Sums all `9` submatrices explicitly $\rightarrow$ `16`.

### Complexity
- **Time Complexity:** $O(N^3 \cdot M^3)$ (or $O(N^6)$ for $N \times N$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
For each cell `(i, j)`, compute `topLeft = (i + 1) * (j + 1)` and `bottomRight = (n - i) * (m - j)`, multiply them to get the number of submatrices covering `(i, j)`, multiply by `A[i][j]`, and add to `total`.

### Approach
1. Let `n = A.length`, `m = A[0].length`, and initialize `long total = 0`.
2. Loop `i` from `0` to `n - 1`:
   - Loop `j` from `0` to `m - 1`:
     - `long topLeft = (long) (i + 1) * (j + 1);`
     - `long bottomRight = (long) (n - i) * (m - j);`
     - `long contribution = topLeft * bottomRight;`
     - `total += contribution * A[i][j];`
3. Return `(int) total`.

### Java Code
```java
public class Solution {
    public static int solve(int[][] A) {
        int n = A.length;
        int m = A[0].length;

        long total = 0;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                long topLeft = (long) (i + 1) * (j + 1);
                long bottomRight = (long) (n - i) * (m - j);
                long contribution = topLeft * bottomRight;

                total += contribution * A[i][j];
            }
        }

        return (int) total;
    }
}
```

### Dry Run
Input: `A = [[1, 2], [3, 4]]` ($n = 2, m = 2$)
| Cell `(i, j)` | `A[i][j]` | `topLeft = (i+1)(j+1)` | `bottomRight = (2-i)(2-j)` | `contribution` | `contribution * A[i][j]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `(0, 0)` | `1` | `1 * 1 = 1` | `2 * 2 = 4` | `4` | `4` |
| `(0, 1)` | `2` | `1 * 2 = 2` | `2 * 1 = 2` | `4` | `8` |
| `(1, 0)` | `3` | `2 * 1 = 2` | `1 * 2 = 2` | `4` | `12` |
| `(1, 1)` | `4` | `2 * 2 = 4` | `1 * 1 = 1` | `4` | `16` |

Total $= 4 + 8 + 12 + 16 = 40$.

### Complexity
- **Time Complexity:** $O(N \times M)$ — single pass over all cells.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[7]]` has `topLeft = 1, bottomRight = 1`, returning `7`.
- **Boundary Indices (Corners vs. Interior Cells):** Corner cells have minimal frequency ($N \times M$ submatrices), while center cells have maximal frequency.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Accumulating in `long` avoids intermediate overflow even for larger matrices; all-zero matrix returns `0`.

## Key Learnings
- The 2D generalization of 1D subarray frequency `(i + 1) * (N - i)` is simply the product of row choices and column choices: `(i + 1) * (j + 1) * (N - i) * (M - j)`.

## Related Problems
- [[Concept - Two Dimensional Arrays]]
- [[Sum of All Subarrays]]
- [[Pattern - Contribution Technique]]

## When to Apply This Pattern
- Computing the total sum across all contiguous submatrices of a 2D matrix in $O(N \times M)$ time.