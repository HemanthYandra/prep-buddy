---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Additional Questions
pattern: 2D Matrix Traversal (Global Extremum)
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Maximum Element of a Matrix

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, find and return the **maximum element** present in the matrix.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 3, M = 4
  12 65 89 74
  22 44 12 30
  10 12 97 19
  ```
- **Output:** `97`
- **Explanation:** `97` at `(2, 2)` is the largest value across all `12` cells.

**Example 2:**
- **Input:**
  ```text
  N = 2, M = 3
  5 18 7
  21 9 14
  ```
- **Output:** `21`

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Since the matrix is unsorted, every element must be inspected at least once, giving a lower bound of $\Omega(N \times M)$.
  - Initializing `max = mat[0][0]` (instead of `0`) ensures all-negative matrices return the true largest (least negative) element rather than `0`.

## Pattern Recognition
- **Why this pattern fits:** Finding a global extremum across an unsorted 2D grid requires a full row-major scan in $O(N \times M)$ time and $O(1)$ space.

## Optimal
### Intuition
Seed `max = mat[0][0]`, traverse every cell `(i, j)` of `mat`, update `max = mat[i][j]` whenever `mat[i][j] > max`, and return `max`.

### Approach
1. Let `n = mat.length` and `m = mat[0].length`.
2. Initialize `int max = mat[0][0]`.
3. Loop `i` from `0` to `n - 1`:
   - Loop `j` from `0` to `m - 1`:
     - If `mat[i][j] > max`, update `max = mat[i][j]`.
4. Return `max`.

### Java Code
```java
public class Solution {
    public static int maxOfMatrix(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;

        int max = mat[0][0];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (mat[i][j] > max) {
                    max = mat[i][j];
                }
            }
        }

        return max;
    }
}
```

### Dry Run
Input: `2 x 3` matrix `[[5, 18, 7], [21, 9, 14]]`
| Cell `(i, j)` | `mat[i][j]` | `max` |
| :--- | :--- | :--- |
| `(0, 0)` | `5` | `5` |
| `(0, 1)` | `18` | `18` |
| `(0, 2)` | `7` | `18` |
| `(1, 0)` | `21` | `21` |
| `(1, 1..2)` | `9, 14` | `21` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — inspects all $N \times M$ cells once.
- **Space Complexity:** $O(1)$ — single scalar tracker `max`.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[42]]` seeds `max = 42` and returns `42`.
- **Boundary Indices (`(0, 0)`, `(N - 1, M - 1)`):** Maximum at either corner is captured properly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Seeding `max = mat[0][0]` handles all-negative matrices (e.g., `[[-10, -3], [-8, -5]]` $\rightarrow$ `-3`) without returning `0`.

## Key Learnings
- Always seed running extrema with an actual matrix element (`mat[0][0]`) or `Integer.MIN_VALUE` rather than `0` so negative inputs are handled accurately.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Maximum of Every Row]]
- [[Max Min of an Array]]

## When to Apply This Pattern
- Finding the global maximum or minimum element in an unsorted 2D matrix.

