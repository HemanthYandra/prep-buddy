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

# Principal Diagonal

## Problem Statement
Given a matrix `A` of size $N \times M$, print the elements present on its **principal diagonal**—starting from the top-left corner `(0, 0)` and moving down-right (`(i + 1, j + 1)`) until either the last row or the last column is reached.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 3
  1 2 3
  4 5 6
  7 8 9
  ```
- **Output:** `1 5 9`
- **Explanation:** Principal diagonal cells are `(0, 0) -> 1`, `(1, 1) -> 5`, `(2, 2) -> 9`.

**Example 2:**
- **Input:**
  ```text
  N = 3, M = 4
  1 2 3 4
  5 6 7 8
  9 10 11 12
  ```
- **Output:** `1 6 11`
- **Explanation:** Stops after `min(3, 4) = 3` steps at `(2, 2) -> 11`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - The matrix can be **rectangular** ($N \neq M$), so the principal diagonal has length $\min(N, M)$.
  - Starting at `(i = 0, j = 0)` and advancing both `i++` and `j++` while `i < n && j < m` safely handles both square and rectangular matrices without out-of-bounds access.

## Pattern Recognition
- **Why this pattern fits:** Stepping `(i++, j++)` from `(0, 0)` visits all $\min(N, M)$ principal diagonal entries directly in $O(\min(N, M))$ time and $O(1)$ space.

## Optimal
### Intuition
Initialize `i = 0` and `j = 0`. While `i < n && j < m`, print `mat[i][j]` and increment both `i` and `j`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. Initialize `i = 0` and `j = 0`.
3. While `i < n && j < m`:
   - Print `mat[i][j] + " "`.
   - Increment `i` and `j`.

### Java Code
```java
public class Solution {
    public static void printPrincipalDiagonal(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        int i = 0;
        int j = 0;

        while (i < n && j < m) {
            System.out.print(mat[i][j] + " ");
            i++;
            j++;
        }
    }
}
```

### Dry Run
Input: `3 x 4` matrix `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
| Step | `(i, j)` | `i < 3 && j < 4`? | Printed |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 0)` | Yes | `1` |
| 2 | `(1, 1)` | Yes | `6` |
| 3 | `(2, 2)` | Yes | `11` |
| 4 | `(3, 3)` | No (`i == 3`) | Terminate |

### Complexity
- **Time Complexity:** $O(\min(N, M))$ — visits only the principal diagonal entries.
- **Space Complexity:** $O(1)$ — two pointer variables `i` and `j`.

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `1 x M`, `N x 1`):** Single-row or single-column matrices print `mat[0][0]` and stop after 1 iteration.
- **Boundary Indices (Rectangular `N > M` vs `N < M`):** Guarding `i < n && j < m` stops cleanly at whichever boundary (`n` or `m`) is reached first.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely prints elements without arithmetic, so $-10^9 \le A[i][j] \le 10^9$ cannot overflow.

## Key Learnings
- On rectangular $N \times M$ matrices, always bound principal diagonal loops by `i < n && j < m` (i.e., `min(N, M)`), never `n` alone.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Minor Diagonal Sum]]
- [[Print All Anti-Diagonals]]

## When to Apply This Pattern
- Extracting or traversing the main/principal diagonal of a square or rectangular 2D matrix.

