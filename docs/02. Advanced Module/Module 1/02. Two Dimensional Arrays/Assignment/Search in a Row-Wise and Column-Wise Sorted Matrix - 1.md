---
track: Advanced
module: Advanced Module 1
topic: Two Dimensional Arrays
source: Assignment
pattern: Staircase Search + Leftmost Duplicate Scan
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Search in a Row-Wise and Column-Wise Sorted Matrix - 1

## Problem Statement
Given a 2D integer matrix `A` of size $N \times M$ where every row and every column is sorted in **non-decreasing** order, and an integer `B`, find and return `i * 1009 + j` (using **1-based indexing**) where `A[i][j] == B`. If multiple occurrences of `B` exist, return the **smallest** value of `i * 1009 + j`; if `B` is not present, return `-1`.

## Examples
**Example 1:**
- **Input:**
  ```text
  A = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
  B = 2
  ```
- **Output:** `1011`
- **Explanation:** `2` is at 1-based `(1, 2)` $\rightarrow 1 \times 1009 + 2 = 1011$.

**Example 2:**
- **Input:**
  ```text
  A = [[1, 2],
       [3, 3]]
  B = 3
  ```
- **Output:** `2019`
- **Explanation:** `3` occurs at 1-based `(2, 1)` ($2 \times 1009 + 1 = 2019$) and `(2, 2)` ($2 \times 1009 + 2 = 2020$); the minimum value is `2019`.

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 1000$, $-10^5 \le A[i][j], B \le 10^5$.
- **Key Observations:**
  - Since $1 \le j \le M \le 1000 < 1009$, minimizing `i * 1009 + j` is strictly equivalent to **minimizing the row index `i` first, and breaking ties by minimizing the column index `j`** (lexicographically first `(i, j)`).
  - Starting Staircase Search at the **top-right corner** `(i = 0, j = M - 1)` only ever **increments `i`** (`i++`) when moving vertically. Therefore, the **very first time** `A[i][j] == B` is encountered, row `i` is guaranteed to be the **topmost (smallest) row** containing `B`!
  - Because row `i` is sorted in non-decreasing order, any duplicates of `B` in row `i` sit contiguously to the left of `j`. Scanning left (`while (col - 1 >= 0 && A[i][col - 1] == B) col--;`) finds the **leftmost column** in that topmost row in at most $O(M)$ steps, keeping overall runtime strictly $O(N + M)$.

## Pattern Recognition
- **Why this pattern fits:** Top-right Staircase Search discovers rows in strictly increasing order (`i` only increases), so combining it with a single leftward duplicate scan yields the lexicographically smallest 1-based coordinate `(i + 1, col + 1)` in $O(N + M)$ time.

## Brute Force
### Intuition
Iterate in row-major order (`i = 0 .. N - 1`, `j = 0 .. M - 1`); the first cell matching `B` automatically has the smallest `(i + 1) * 1009 + (j + 1)`.

### Approach
1. Loop `i` from `0` to `N - 1`:
   - Loop `j` from `0` to `M - 1`:
     - If `A[i][j] == B`, return `(i + 1) * 1009 + (j + 1)`.
2. Return `-1`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[][] A, int B) {
        for (int i = 0; i < A.length; i++) {
            for (int j = 0; j < A[0].length; j++) {
                if (A[i][j] == B) {
                    return (i + 1) * 1009 + (j + 1);
                }
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `A = [[1, 2], [3, 3]]`, `B = 3`
- Hits `(1, 0)` first $\rightarrow (1 + 1) \times 1009 + (0 + 1) = 2019$.

### Complexity
- **Time Complexity:** $O(N \times M)$ — quadratic scan instead of expected linear $O(N + M)$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Start at top-right `i = 0, j = m - 1`. Walk down (`i++`) if `A[i][j] < B` and left (`j--`) if `A[i][j] > B`. When `A[i][j] == B`, scan left in row `i` to find the leftmost duplicate column `col` and return `(i + 1) * 1009 + (col + 1)`.

### Approach
1. Let `n = A.length` and `m = A[0].length`.
2. Initialize `i = 0` and `j = m - 1`.
3. While `i < n && j >= 0`:
   - If `A[i][j] == B`:
     - Set `int col = j`.
     - While `col - 1 >= 0 && A[i][col - 1] == B`, decrement `col`.
     - Return `(i + 1) * 1009 + (col + 1)`.
   - Else if `A[i][j] < B`, increment `i`.
   - Else, decrement `j`.
4. Return `-1`.

### Java Code
```java
public class Solution {
    public static int solveFromTopRight(int[][] A, int B) {
        int n = A.length;
        int m = A[0].length;

        int i = 0;      // start row: top
        int j = m - 1;  // start col: rightmost

        while (i < n && j >= 0) {
            if (A[i][j] == B) {
                int col = j;
                while (col - 1 >= 0 && A[i][col - 1] == B) {
                    col--;
                }
                return (i + 1) * 1009 + (col + 1);
            } else if (A[i][j] < B) {
                i++;
            } else {
                j--;
            }
        }

        return -1;
    }
}
```

### Dry Run
Input: `A = [[1, 2], [3, 3]]`, `B = 3` ($n = 2, m = 2$)
| Step | `(i, j)` | `A[i][j]` | Action |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 1)` | `2` | `2 < 3` $\rightarrow$ `i++` (`i = 1`) |
| 2 | `(1, 1)` | `3` | Match! Scan left: `A[1][0] == 3` $\rightarrow$ `col = 0`. Return `(1 + 1) * 1009 + (0 + 1) = 2019` |

### Complexity
- **Time Complexity:** $O(N + M)$ — at most $N + M$ staircase steps, plus one leftward scan of at most $M$ elements upon finding `B`.
- **Space Complexity:** $O(1)$ — constant pointer variables.

## Edge Cases
- **Empty / Minimum Input (`1 x 1` matrix):** `[[3]]` with `B = 3` returns `1 * 1009 + 1 = 1010`; with `B = 5` returns `-1`.
- **Boundary Indices (Duplicates Spanning Whole Row, e.g., `[[3, 3, 3]]`):** `col` walks back to `0` (`col - 1 >= 0` prevents `-1` index) and returns `1010`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max return value for $N = M = 1000$ is $1000 \times 1009 + 1000 = 1,010,000$, safely within 32-bit `int`; negative elements in `A` are handled cleanly.

## Key Learnings
- Starting from **top-right `(0, M - 1)`** (rather than bottom-left `(N - 1, 0)`) is essential here because top-right guarantees the first match lies in the **minimum row `i`**, leaving only the leftmost column in that single row to resolve.

## Related Problems
- [[Concept - Two Dimensional Arrays]]
- [[Search in a Row-Wise and Column-Wise Sorted Matrix]]
- [[Pattern - Staircase Search]]

## When to Apply This Pattern
- Finding the lexicographically first (topmost, then leftmost) occurrence of a target in a row- and column-sorted matrix with duplicates.