---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Homework
pattern: 2D Matrix Traversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Matrix Scalar Product

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$ and an integer scalar `B`, multiply every element of `A` by `B` and return the resulting 2D integer matrix.

## Examples
**Example 1:**
- **Input:** `A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, `B = 2`
- **Output:** `[[2, 4, 6], [8, 10, 12], [14, 16, 18]]`
- **Explanation:** Every cell `A[i][j]` is multiplied by `2`.

**Example 2:**
- **Input:** `A = [[1]]`, `B = 5`
- **Output:** `[[5]]`

## Constraints and Observations
- **Constraints:** $1 \le A.\text{size}() \le 1000$, $1 \le A[i].\text{size}() \le 1000$, $1 \le A[i][j] \le 1000$, $1 \le B \le 1000$.
- **Key Observations:**
  - Every cell `(i, j)` is transformed independently via `A[i][j] = A[i][j] * B`.
  - Maximum product is $1000 \times 1000 = 10^6$, which fits safely inside 32-bit `int`.
  - Updating `A` in-place achieves $O(1)$ auxiliary space.

## Pattern Recognition
- **Why this pattern fits:** Element-wise matrix transformation visits every cell `(i, j)` once in row-major order in $O(N \times M)$ time.

## Optimal
### Intuition
Iterate through every row `i` and column `j` of matrix `A`, replace `A[i][j]` with `A[i][j] * B`, and return `A`.

### Approach
1. Loop `i` from `0` to `A.length - 1`:
   - Loop `j` from `0` to `A[0].length - 1`:
     - Set `A[i][j] = A[i][j] * B`.
2. Return `A`.

### Java Code
```java
public class Solution {
    public static int[][] solve(int[][] A, int B) {
        for (int i = 0; i < A.length; i++) {
            for (int j = 0; j < A[0].length; j++) {
                A[i][j] = A[i][j] * B;
            }
        }
        return A;
    }
}
```

### Dry Run
Input: `A = [[1, 2], [3, 4]]`, `B = 3`
| Cell `(i, j)` | Original `A[i][j]` | Updated `A[i][j] * 3` |
| :--- | :--- | :--- |
| `(0, 0)` | `1` | `3` |
| `(0, 1)` | `2` | `6` |
| `(1, 0)` | `3` | `9` |
| `(1, 1)` | `4` | `12` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every matrix cell once.
- **Space Complexity:** $O(1)$ auxiliary — modifies `A` in place.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[1]] * 5` returns `[[5]]`.
- **Boundary Indices (Rectangular `N != M`):** Uses `A.length` for rows and `A[0].length` for columns so non-square matrices work without index errors.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `B = 0` zeros out the matrix; `B = 1` leaves it unchanged; max value $10^6$ cannot overflow `int`.

## Key Learnings
- Always bound the inner column loop with `A[0].length` (not `A.length`) so rectangular $N \times M$ matrices never cause `ArrayIndexOutOfBoundsException`.

## Related Problems
- [[Concept - 2D Matrices]]

## When to Apply This Pattern
- Point-wise 2D matrix transformations where each output cell depends only on the corresponding input cell `(i, j)`.

