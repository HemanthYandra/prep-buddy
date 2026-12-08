---
module: Intermediate Module 2
topic: Problem Solving Session 1
pattern: Staircase Search
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Search in Row-Wise Column-Wise Sorted Matrix

## Problem Statement
Given an $N \times M$ integer matrix `A` where every row is sorted in non-decreasing order and every column is sorted in non-decreasing order, determine whether integer `target` exists in `A`.

## Examples
- **Input:** `A = [[1, 4, 5, 7, 8], [18, 26, 27, 30, 40], [25, 40, 42, 50, 51]]`, `target = 40`
- **Output:** `true`
- **Explanation:** `40` appears in the matrix (at `(1, 4)` and `(2, 1)`).

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^3$, $-10^9 \le A[i][j], \text{target} \le 10^9$.
- **Key Observations:**
  - Starting at **top-right `(0, M - 1)`**: moving down (`i++`) increases values (next row), while moving left (`j--`) decreases values (earlier column).
  - Starting at **bottom-left `(N - 1, 0)`** also works symmetrically (up decreases, right increases).
  - Top-left and bottom-right do not work because both allowed moves only increase or both only decrease.

```mermaid
flowchart LR
    C["Start: Top-Right (0, M-1)"] -->|"A[i][j] < target"| D["Move Down (i++) — Eliminate Row"]
    C -->|"A[i][j] > target"| L["Move Left (j--) — Eliminate Col"]
    C -->|"A[i][j] == target"| F["Return true"]
```

## Pattern Recognition
- **Why Staircase Search fits:** Both rows and columns are monotonic, so standing at a saddle corner (`top-right` or `bottom-left`) eliminates a full row or column on every comparison.

## Brute Force
### Intuition
Scan every cell `(i, j)` in the $N \times M$ matrix and return `true` if `A[i][j] == target`.

### Approach
1. Loop `i` from `0` to `n - 1`:
   - Loop `j` from `0` to `m - 1`:
     - If `A[i][j] == target`, return `true`.
2. Return `false`.

### Java Code
```java
public class Solution {
    public static boolean searchMatrixBrute(int[][] A, int target) {
        if (A == null || A.length == 0 || A[0].length == 0) return false;
        int n = A.length;
        int m = A[0].length;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (A[i][j] == target) {
                    return true;
                }
            }
        }
        return false;
    }
}
```

### Dry Run
Input: `A = [[1, 4], [2, 5]]`, `target = 5`
- Checks `(0,0)=1`, `(0,1)=4`, `(1,0)=2`, `(1,1)=5` $\rightarrow$ returns `true`.

### Complexity
- **Time Complexity:** $O(N \times M)$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Start at `i = 0, j = m - 1` (top-right). Compare `A[i][j]` with `target`: if smaller, move down (`i++`); if larger, move left (`j--`); if equal, return `true`.

### Approach
1. Guard empty/null matrix; set `i = 0`, `j = m - 1`.
2. While `i < n && j >= 0`:
   - If `A[i][j] == target`, return `true`.
   - Else if `A[i][j] < target`, `i++`.
   - Else `j--`.
3. Return `false`.

### Java Code
```java
public class Solution {
    public static boolean searchMatrixOptimal(int[][] A, int target) {
        if (A == null || A.length == 0 || A[0].length == 0) return false;
        int n = A.length;
        int m = A[0].length;

        int i = 0;
        int j = m - 1;

        while (i < n && j >= 0) {
            if (A[i][j] == target) {
                return true;
            } else if (A[i][j] < target) {
                i++;
            } else {
                j--;
            }
        }
        return false;
    }
}
```

### Dry Run
Input: `A = [[1, 4, 5, 7, 8], [18, 26, 27, 30, 40], [25, 40, 42, 50, 51]]`, `target = 42`
| Step | `(i, j)` | `A[i][j]` | Comparison | Move |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `(0, 4)` | `8` | `8 < 42` | `i++` $\rightarrow$ `(1, 4)` |
| 2 | `(1, 4)` | `40` | `40 < 42` | `i++` $\rightarrow$ `(2, 4)` |
| 3 | `(2, 4)` | `51` | `51 > 42` | `j--` $\rightarrow$ `(2, 3)` |
| 4 | `(2, 3)` | `50` | `50 > 42` | `j--` $\rightarrow$ `(2, 2)` |
| 5 | `(2, 2)` | `42` | `42 == 42` | Found (`true`) |

### Complexity
- **Time Complexity:** $O(N + M)$ — at most $N$ increments of `i` and $M$ decrements of `j`.
- **Space Complexity:** $O(1)$.

## Edge Cases
- **Target smaller than `A[0][0]` or larger than `A[N-1][M-1]`:** Exits loop in $\le N + M$ steps and returns `false`.
- **$1 \times 1$ matrix:** Single comparison at `(0, 0)`.

## Key Learnings
- Saddle-point search requires one direction to strictly increase and the orthogonal direction to strictly decrease.

## Related Problems
- [[Concept - 2D Matrices]]

## When to Apply This Pattern
- Searching or counting in a 2D matrix where every row and every column is sorted monotonically.

