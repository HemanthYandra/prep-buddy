---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Assignment
pattern: Matrix Diagonal Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Main Diagonal Sum

## Problem Statement
Given an $N \times N$ square integer matrix `A`, find and return the sum of all elements on its **main diagonal** (all cells `A[i][j]` where `i == j`).

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[ 1, -2, -3],
       [-4,  5, -6],
       [-7, -8,  9]]
  ```
- **Output:** `15`
- **Explanation:** `A[0][0] + A[1][1] + A[2][2] = 1 + 5 + 9 = 15`.

**Example 2:**
- **Input:**
  ```text
  A = [[3, 2],
       [2, 3]]
  ```
- **Output:** `6`
- **Explanation:** `A[0][0] + A[1][1] = 3 + 3 = 6`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^3$, $-1000 \le A[i][j] \le 1000$.
- **Key Observations:**
  - On the main diagonal, row index equals column index (`i == j`).
  - Rather than scanning all $N^2$ cells and checking `if (i == j)`, a single loop over `i` from `0` to `N - 1` directly accesses `A[i][i]` in $O(N)$ time.

## Pattern Recognition
- **Why this pattern fits:** Diagonal elements follow a fixed 1-parameter index relationship (`r = i, c = i`), reducing a 2D scan to a single $O(N)$ loop.

## Brute Force
### Intuition
Iterate over every cell `(i, j)` in the $N \times N$ matrix and add `A[i][j]` whenever `i == j`.

### Approach
1. Initialize `sum = 0`.
2. For `i` from `0` to `N - 1` and `j` from `0` to `N - 1`:
   - If `i == j`, add `A[i][j]` to `sum`.
3. Return `sum`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[][] A) {
        int n = A.length;
        int sum = 0;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i == j) {
                    sum += A[i][j];
                }
            }
        }
        return sum;
    }
}
```

### Dry Run
| Step | `(i, j)` | `i == j`? | `sum` |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 0)` | Yes | `1` |
| 2 | `(1, 1)` | Yes | `6` |
| 3 | `(2, 2)` | Yes | `15` |

### Complexity
- **Time Complexity:** $O(N^2)$ — scans all cells unnecessarily.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Step directly down the main diagonal using a single index `i` from `0` to `A.length - 1` and accumulate `A[i][i]`.

### Approach
1. Initialize `sum = 0` and `i = 0`.
2. While `i < A.length`:
   - `sum += A[i][i];`
   - `i++;`
3. Return `sum`.

### Java Code
```java
public class Solution {
    public static int solve(int[][] A) {
        int sum = 0;
        int i = 0;

        while (i < A.length) {
            sum += A[i][i];
            i++;
        }
        return sum;
    }
}
```

### Dry Run
Input: `A = [[1, -2, -3], [-4, 5, -6], [-7, -8, 9]]`
| Step | `i` | `A[i][i]` | `sum` |
| :--- | :--- | :--- | :--- |
| 1 | `0` | `1` | `1` |
| 2 | `1` | `5` | `6` |
| 3 | `2` | `9` | `15` |

### Complexity
- **Time Complexity:** $O(N)$ — visits only the $N$ main diagonal elements.
- **Space Complexity:** $O(1)$ — single accumulator variable.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `[[x]]` returns `x`.
- **Boundary Indices (`0`, `N - 1`):** Starts at `(0, 0)` and ends at `(N - 1, N - 1)`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max absolute sum is $10^3 \times 1000 = 10^6$, which fits easily in `int`; negative elements sum properly.

## Key Learnings
- Main diagonal cells satisfy `r == c` (`A[i][i]`), while minor/anti-diagonal cells of an $N \times N$ matrix satisfy `r + c == N - 1` (`A[i][N - 1 - i]`).

## Related Problems
- [[Concept - 2D Matrices]]
- [[Anti Diagonals]]

## When to Apply This Pattern
- Extracting or aggregating elements along the primary or secondary diagonal of a square matrix.

