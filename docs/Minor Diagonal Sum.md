---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Homework
pattern: Matrix Diagonal Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Minor Diagonal Sum

## Problem Statement
Given an $N \times N$ square integer matrix `A`, find and return the **sum of all minor diagonal elements** (the anti-diagonal running from top-right `(0, N - 1)` to bottom-left `(N - 1, 0)`).

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [
    [ 1, -2, -3 ],
    [ -4, 5, -6 ],
    [ -7, -8, 9 ]
  ]
  ```
- **Output:** `-5`
- **Explanation:** Minor diagonal elements are `A[0][2] + A[1][1] + A[2][0] = (-3) + 5 + (-7) = -5`.

**Example 2:**
- **Input:** `A = [[3, 2], [2, 3]]`
- **Output:** `4`
- **Explanation:** `A[0][1] + A[1][0] = 2 + 2 = 4`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^3$, $-1000 \le A[i][j] \le 1000$.
- **Key Observations:**
  - In 1-based indexing, minor diagonal cells satisfy $r + c = N + 1$.
  - Converting to **0-based indexing**, row `i` (`0 <= i < N`) pairs uniquely with column `j = N - 1 - i` (since $i + j = N - 1$).
  - Accessing `A[i][N - 1 - i]` directly in one loop computes the sum in $O(N)$ time instead of scanning all $N^2$ cells ($O(N^2)$).

## Pattern Recognition
- **Why this pattern fits:** Parameterizing the minor diagonal by row index `i` (`col = N - 1 - i`) visits only the $N$ diagonal cells in $O(N)$ time and $O(1)$ space.

## Brute Force
### Intuition
Scan all $N \times N$ cells `(i, j)` and add `A[i][j]` whenever `i + j == N - 1`.

### Approach
1. Initialize `sum = 0`.
2. For `i` from `0` to `N - 1` and `j` from `0` to `N - 1`:
   - If `i + j == N - 1`, `sum += A[i][j]`.
3. Return `sum`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[][] A) {
        int n = A.length;
        int sum = 0;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i + j == n - 1) {
                    sum += A[i][j];
                }
            }
        }
        return sum;
    }
}
```

### Dry Run
Input: `3 x 3` matrix
- Visits all `9` cells and sums `(0, 2)`, `(1, 1)`, `(2, 0)` $\rightarrow$ `-5`.

### Complexity
- **Time Complexity:** $O(N^2)$ — inspects all matrix entries unnecessarily.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Loop `i` from `0` to `n - 1` and accumulate `A[i][n - 1 - i]` directly into `sum`.

### Approach
1. Let `n = A.length` and initialize `sum = 0`.
2. Loop `i` from `0` to `n - 1`:
   - `sum += A[i][n - 1 - i];`
3. Return `sum`.

### Java Code
```java
public class Solution {
    public static int solve(int[][] A) {
        int n = A.length;
        int sum = 0;

        for (int i = 0; i < n; i++) {
            sum += A[i][n - 1 - i];
        }

        return sum;
    }
}
```

### Dry Run
Input: `A = [[1, -2, -3], [-4, 5, -6], [-7, -8, 9]]` ($n = 3$)
| Step (`i`) | Column (`3 - 1 - i`) | `A[i][col]` | `sum` |
| :--- | :--- | :--- | :--- |
| `0` | `2` | `-3` | `-3` |
| `1` | `1` | `5` | `2` |
| `2` | `0` | `-7` | `-5` |

### Complexity
- **Time Complexity:** $O(N)$ — visits only the $N$ minor diagonal elements.
- **Space Complexity:** $O(1)$ — single accumulator variable.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `[[7]]` accesses `A[0][0]` and returns `7`.
- **Boundary Indices (`0`, `N - 1`):** Starts at top-right `(0, N - 1)` and ends at bottom-left `(N - 1, 0)`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max absolute sum is $10^3 \times 1000 = 10^6$, safely within `int`; handles negative elements properly.

## Key Learnings
- In 0-based indexing on an $N \times N$ matrix, the **principal diagonal** is `(i, i)` (`i - j == 0`) and the **minor diagonal** is `(i, N - 1 - i)` (`i + j == N - 1`).

## Related Problems
- [[Concept - 2D Matrices]]
- [[Principal Diagonal]]
- [[Print All Anti-Diagonals]]

## When to Apply This Pattern
- Querying or updating the anti-diagonal / minor diagonal of a square matrix in $O(N)$ time.

