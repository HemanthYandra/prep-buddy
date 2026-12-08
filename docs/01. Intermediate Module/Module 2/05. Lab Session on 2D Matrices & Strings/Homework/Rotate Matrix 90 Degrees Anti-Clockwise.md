---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Homework
pattern: Transpose + Row-Order Reversal (In-Place Rotation)
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Rotate Matrix 90 Degrees Anti-Clockwise

## Problem Statement
Given an $N \times N$ square integer matrix `A` representing an image, rotate `A` by **90 degrees anti-clockwise** **in-place** without using an additional matrix.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 2
  1 2
  3 4
  ```
- **Output:**
  ```text
  3 4
  1 2
  ```
- **Explanation:** Transpose gives `[[1, 3], [2, 4]]`; reversing the top-to-bottom order of rows gives `[[3, 4], [1, 2]]`.

**Example 2:**
- **Input:**
  ```text
  N = 3
  1 2 3
  4 5 6
  7 8 9
  ```
- **Output:**
  ```text
  3 6 9
  2 5 8
  1 4 7
  ```

## Constraints and Observations
- **Constraints:** $1 \le N \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Under a **90° anti-clockwise** rotation, cell `(i, j)` moves to `(N - 1 - j, i)`.
  - Decomposing this mapping into two simple in-place steps avoids 4-way cycle arithmetic:
    1. **Transpose:** `(i, j)` $\rightarrow$ `(j, i)`.
    2. **Reverse the order of rows** (`top = 0`, `bottom = N - 1`, swapping row pointers `A[top]` $\leftrightarrow$ `A[bottom]`): `(j, i)` $\rightarrow$ `(N - 1 - j, i)`.
  - Swapping row references `int[] temp = A[top]; A[top] = A[bottom]; A[bottom] = temp;` reverses all columns vertically in just $O(N)$ pointer swaps instead of $O(N^2)$ element swaps!

## Pattern Recognition
- **Why this pattern fits:** Combining in-place upper-triangular transposition with two-pointer row-reference reversal achieves a 90° anti-clockwise rotation in $O(N^2)$ time and $O(1)$ auxiliary space.

## Brute Force
### Intuition
Allocate a new $N \times N$ matrix `rotated` and place each `A[i][j]` at `rotated[N - 1 - j][i]`, then copy back into `A`.

### Approach
1. Allocate `int[][] rotated = new int[n][n]`.
2. For `i = 0 .. n - 1` and `j = 0 .. n - 1`: `rotated[n - 1 - j][i] = A[i][j]`.
3. Copy `rotated` back into `A`.

### Java Code
```java
public class Solution {
    public static void rotateAntiClockwiseExtraSpace(int[][] A) {
        int n = A.length;
        int[][] rotated = new int[n][n];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                rotated[n - 1 - j][i] = A[i][j];
            }
        }

        for (int i = 0; i < n; i++) {
            System.arraycopy(rotated[i], 0, A[i], 0, n);
        }
    }
}
```

### Dry Run
Input: `[[1, 2], [3, 4]]`
- `(0, 0) -> (1, 0)`, `(0, 1) -> (0, 0)`, `(1, 0) -> (1, 1)`, `(1, 1) -> (0, 1)` $\rightarrow$ `[[3, 4], [1, 2]]`.

### Complexity
- **Time Complexity:** $O(N^2)$.
- **Space Complexity:** $O(N^2)$ — violates the in-place requirement.

## Optimal
### Intuition
First transpose `A` in-place across its main diagonal (`j = i + 1 .. n - 1`), then reverse the vertical order of rows using two opposite-end pointers `top = 0` and `bottom = n - 1` (`swap(A[top], A[bottom])`).

### Approach
1. Call `transpose(A)`:
   - For `i` from `0` to `n - 1` and `j` from `i + 1` to `n - 1`, swap `A[i][j]` and `A[j][i]`.
2. Call `reverseRowOrder(A)`:
   - Initialize `top = 0` and `bottom = n - 1`.
   - While `top < bottom`, swap `A[top]` and `A[bottom]`, then `top++` and `bottom--`.

### Java Code
```java
public class Solution {
    public static void rotateAntiClockwise(int[][] A) {
        transpose(A);
        reverseRowOrder(A);
    }

    public static void transpose(int[][] A) {
        int n = A.length;

        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int temp = A[i][j];
                A[i][j] = A[j][i];
                A[j][i] = temp;
            }
        }
    }

    public static void reverseRowOrder(int[][] A) {
        int n = A.length;
        int top = 0;
        int bottom = n - 1;

        while (top < bottom) {
            int[] temp = A[top];
            A[top] = A[bottom];
            A[bottom] = temp;

            top++;
            bottom--;
        }
    }
}
```

### Dry Run
Input: `A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`
| Step | Operation | Matrix State |
| :--- | :--- | :--- |
| Initial | Original | `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` |
| 1 | `transpose(A)` | `[[1, 4, 7], [2, 5, 8], [3, 6, 9]]` |
| 2 | `reverseRowOrder(A)` (`swap(A[0], A[2])`) | `[[3, 6, 9], [2, 5, 8], [1, 4, 7]]` |

### Complexity
- **Time Complexity:** $O(N^2)$ — $O(N^2)$ for `transpose` + $O(N)$ row-reference swaps in `reverseRowOrder`.
- **Space Complexity:** $O(1)$ — completely in-place.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** Both `transpose` and `reverseRowOrder` exit immediately, leaving `[[x]]` unchanged.
- **Boundary Indices (`0`, `N - 1`):** Corners `(0, 0) -> (N - 1, 0) -> (N - 1, N - 1) -> (0, N - 1)` cycle cleanly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely swaps references/integers in-place without arithmetic, so $-10^9 \le A[i][j] \le 10^9$ cannot overflow.

## Key Learnings
- Compare the two 90° rotations side by side:
  - **90° Clockwise** = `Transpose` $\rightarrow$ `Reverse each row` (`A[i][l] <-> A[i][r]`).
  - **90° Anti-Clockwise** = `Transpose` $\rightarrow$ `Reverse row order` (`A[top] <-> A[bottom]`).

## Related Problems
- [[Concept - 2D Matrices]]
- [[Rotate Matrix by 90 Degrees]]
- [[Transpose of a Matrix]]
- [[Pattern - Two Pointers (Opposite Ends)]]

## When to Apply This Pattern
- Rotating an $N \times N$ square matrix 90° counter-clockwise in-place with $O(1)$ auxiliary memory.

