---
track: Advanced
module: Advanced Module 1
topic: Two Dimensional Arrays
source: Assignment
pattern: Staircase Search (Top-Right Elimination)
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Search in a Row-Wise and Column-Wise Sorted Matrix

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$ where every row and every column is sorted in ascending order, and a target integer `B`, determine whether `B` exists in `A`. Return `true` if `B` is present, otherwise return `false`.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
  B = 2
  ```
- **Output:** `true`
- **Explanation:** `2` is located at `(0, 1)`.

**Example 2:**
- **Input:**
  ```text
  A = [[1, 2],
       [3, 3]]
  B = 7
  ```
- **Output:** `false`
- **Explanation:** `7` does not appear anywhere in `A`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^9 \le A[i][j], B \le 10^9$, rows sorted ascending, columns sorted ascending.
- **Key Observations:**
  - Starting at the **top-right corner** `(i = 0, j = M - 1)` places us at an element that is simultaneously the **largest in its row** (`0`) and the **smallest in its column** (`M - 1`).
  - Comparing `A[i][j]` with `B` eliminates an entire row or column on every step:
    - If `A[i][j] == B` $\rightarrow$ found (`return true`).
    - If `A[i][j] < B` $\rightarrow$ every element left of `j` in row `i` is even smaller, so row `i` cannot contain `B`; step **down** (`i++`).
    - If `A[i][j] > B` $\rightarrow$ every element below `i` in column `j` is even larger, so column `j` cannot contain `B`; step **left** (`j--`).
  - *(Equivalently, starting at the **bottom-left corner** `(N - 1, 0)` moves up `i--` when `A[i][j] > B` and right `j++` when `A[i][j] < B`.)*

## Pattern Recognition
- **Why this pattern fits:** Exploiting dual monotonicity (sorted rows + sorted columns) from an anti-diagonal corner (`(0, M - 1)` or `(N - 1, 0)`) eliminates one row or column per comparison in $O(N + M)$ time (`Pattern - Staircase Search`).

## Brute Force
### Intuition
Scan every cell `(i, j)` of the $N \times M$ matrix and return `true` if `A[i][j] == B`.

### Approach
1. Loop `i` from `0` to `N - 1` and `j` from `0` to `M - 1`:
   - If `A[i][j] == B`, return `true`.
2. Return `false`.

### Java Code
```java
public class Solution {
    public static boolean solveBrute(int[][] A, int B) {
        for (int i = 0; i < A.length; i++) {
            for (int j = 0; j < A[0].length; j++) {
                if (A[i][j] == B) {
                    return true;
                }
            }
        }
        return false;
    }
}
```

### Dry Run
Input: `3 x 3` matrix, `B = 2`
- Checks `(0, 0) = 1`, then `(0, 1) = 2` $\rightarrow$ returns `true`.

### Complexity
- **Time Complexity:** $O(N \times M)$ — ignores sorted structure.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Start at the top-right corner `i = 0, j = m - 1`. While `i < n && j >= 0`, return `true` if `A[i][j] == B`, increment `i` if `A[i][j] < B`, or decrement `j` if `A[i][j] > B`. If the loop exits, return `false`.

### Approach
1. Let `n = A.length` and `m = A[0].length`.
2. Initialize `i = 0` and `j = m - 1`.
3. While `i < n && j >= 0`:
   - If `A[i][j] == B`, return `true`.
   - Else if `A[i][j] < B`, increment `i`.
   - Else, decrement `j`.
4. Return `false`.

### Java Code
```java
public class Solution {
    public static boolean solveFromTopRight(int[][] A, int B) {
        int n = A.length;
        int m = A[0].length;

        int i = 0;      // start row: top
        int j = m - 1;  // start col: rightmost

        while (i < n && j >= 0) {
            if (A[i][j] == B) {
                return true;
            } else if (A[i][j] < B) {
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
Input: `A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, `B = 2`
| Step | `(i, j)` | `A[i][j]` | Comparison with `B = 2` | Action |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `(0, 2)` | `3` | `3 > 2` (too large) | `j--` (`j = 1`) |
| 2 | `(0, 1)` | `2` | `2 == 2` (match) | `return true` |

### Complexity
- **Time Complexity:** $O(N + M)$ — each iteration increments `i` (at most $N$ times) or decrements `j` (at most $M$ times).
- **Space Complexity:** $O(1)$ — constant pointer variables `i` and `j`.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[5]]` with `B = 5` returns `true`; with `B = 3` decrements `j` to `-1` and returns `false`.
- **Boundary Indices (`B < A[0][0]` or `B > A[N - 1][M - 1]`):** `B < A[0][0]` walks left across row `0` (`j` reaches `-1`) in $M$ steps; `B > A[N - 1][M - 1]` walks down column `M - 1` (`i` reaches `N`) in $N$ steps.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely value comparisons (`==`, `<`, `>`), so $-10^9 \le A[i][j], B \le 10^9$ cannot overflow.

## Key Learnings
- Never start Staircase Search at top-left `(0, 0)` or bottom-right `(N - 1, M - 1)`, because both neighbors increase (or both decrease), removing the binary elimination choice. Always start at **top-right `(0, M - 1)`** or **bottom-left `(N - 1, 0)`**.

## Related Problems
- [[Concept - Two Dimensional Arrays]]
- [[Search in a Row-Wise and Column-Wise Sorted Matrix - 1]]
- [[Pattern - Staircase Search]]

## When to Apply This Pattern
- Searching for a target value in a 2D matrix where both rows and columns are sorted independently.