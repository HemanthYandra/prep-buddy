---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Additional Questions
pattern: Row-Wise Aggregation
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Maximum of Every Row

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$, find the **maximum element of each row** and return a 1D integer array `ans` of length $N$, where `ans[i]` is the maximum element in row `i`.

## Examples
**Example 1:**
- **Input:**
  ```text
  N = 5, M = 4
  21 16 17 14
  7  8  10 1
  6  11 13 21
  32 50 6  10
  15 18 49 4
  ```
- **Output:** `[21, 10, 21, 50, 49]`
- **Explanation:** Maximum values of rows `0..4` are `21`, `10`, `21`, `50`, and `49`.

**Example 2:**
- **Input:**
  ```text
  N = 3, M = 3
  5 2 8
  10 7 4
  3 9 6
  ```
- **Output:** `[8, 10, 9]`

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j] \le 10^9$.
- **Key Observations:**
  - Each row `i` is independent of all other rows, so `max` must be **reset to `mat[i][0]` at the start of every row `i`**.
  - Initializing `max = mat[i][0]` handles negative row values properly without needing `Integer.MIN_VALUE`.

## Pattern Recognition
- **Why this pattern fits:** Independent row-level reduction maps each row `mat[i]` to a single scalar `ans[i]` in $O(N \times M)$ total time and $O(N)$ output space.

## Optimal
### Intuition
Allocate `int[] ans = new int[n]`. For each row `i`, seed `max = mat[i][0]`, scan columns `j = 0 .. m - 1` updating `max`, and store `ans[i] = max`.

### Approach
1. Let `n = mat.length`, `m = mat[0].length`, and allocate `int[] ans = new int[n]`.
2. Loop `i` from `0` to `n - 1`:
   - Initialize `int max = mat[i][0]`.
   - Loop `j` from `0` to `m - 1`:
     - If `mat[i][j] > max`, set `max = mat[i][j]`.
   - Store `ans[i] = max`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static int[] maxOfEveryRow(int[][] mat) {
        int n = mat.length;
        int m = mat[0].length;
        int[] ans = new int[n];

        for (int i = 0; i < n; i++) {
            int max = mat[i][0];
            for (int j = 0; j < m; j++) {
                if (mat[i][j] > max) {
                    max = mat[i][j];
                }
            }
            ans[i] = max;
        }

        return ans;
    }
}
```

### Dry Run
Input: `3 x 3` matrix `[[5, 2, 8], [10, 7, 4], [3, 9, 6]]`
| Row `i` | Elements | `max` | `ans[i]` |
| :--- | :--- | :--- | :--- |
| `0` | `[5, 2, 8]` | `8` | `8` |
| `1` | `[10, 7, 4]` | `10` | `10` |
| `2` | `[3, 9, 6]` | `9` | `9` |

### Complexity
- **Time Complexity:** $O(N \times M)$ — visits every matrix cell once.
- **Space Complexity:** $O(N)$ — for the returned `ans` array ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`1 x 1`, `1 x M`, `N x 1`):** `N x 1` returns a length-$N$ array equal to the single column; `1 x M` returns a 1-element array with the row's maximum.
- **Boundary Indices (`0`, `M - 1`):** Row maxima at the first or last column are captured cleanly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Resetting `max = mat[i][0]` inside the outer loop handles all-negative rows accurately.

## Key Learnings
- Always reset row-level accumulators (`max = mat[i][0]`) **inside** the outer row loop so previous rows do not bleed into subsequent rows.

## Related Problems
- [[Concept - 2D Matrices]]
- [[Maximum Element of a Matrix]]

## When to Apply This Pattern
- Computing per-row summaries (row max, row min, or row sum) across a 2D matrix.

