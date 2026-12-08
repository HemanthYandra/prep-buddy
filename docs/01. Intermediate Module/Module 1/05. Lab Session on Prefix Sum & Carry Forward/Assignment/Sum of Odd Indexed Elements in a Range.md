---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Prefix Sum (Parity-Filtered)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Sum of Odd Indexed Elements in a Range

## Problem Statement
Given an integer array `A` of size $N$ and a 2D array `B` of $Q$ queries where each row `B[i] = [L, R]`, compute and return the **sum of elements at odd indices** (`k % 2 != 0`) within the inclusive range `[L, R]` for each query.

## Examples
**Example 1:**
- **Input:** `A = [2, 8, 3, 9, 15]`, `B = [[1, 4], [0, 2], [2, 3]]`
- **Output:** `[17, 8, 9]`
- **Explanation:**
  - `[1, 4]`: odd indices are `1, 3` $\rightarrow$ `A[1] + A[3] = 8 + 9 = 17`.
  - `[0, 2]`: odd index is `1` $\rightarrow$ `A[1] = 8`.
  - `[2, 3]`: odd index is `3` $\rightarrow$ `A[3] = 9`.

**Example 2:**
- **Input:** `A = [5, 15, 25, 35, 45]`, `B = [[2, 2], [2, 4]]`
- **Output:** `[0, 35]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$, $1 \le Q \le 10^5$, $0 \le L \le R < N$.
- **Key Observations:**
  - Index `0` is even, so the odd-indexed prefix sum starts at `pSum[0] = 0`.
  - For `i >= 1`, add `A[i]` when `i % 2 != 0`, otherwise carry forward `pSum[i - 1]`.
  - Each `[L, R]` query is answered in $O(1)$ via `L == 0 ? pSum[R] : pSum[R] - pSum[L - 1]`.

## Pattern Recognition
- **Why this pattern fits:** Parity-filtered range sum queries reduce to a 1D prefix sum where even indices contribute `0`.

## Brute Force
### Intuition
For each query `[L, R]`, loop `j` from `L` to `R` and sum `A[j]` whenever `j % 2 != 0`.

### Approach
1. Allocate `long[] result = new long[B.length]`.
2. For each query `[L, R]`:
   - Accumulate `A[j]` for `L <= j <= R` where `j % 2 != 0`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static long[] sumOfOddBrute(int[] A, int[][] B) {
        long[] result = new long[B.length];
        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];
            long sum = 0;
            for (int j = L; j <= R; j++) {
                if (j % 2 != 0) {
                    sum += A[j];
                }
            }
            result[i] = sum;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [2, 8, 3, 9, 15]`, query `[1, 4]`
- `j = 1`: `sum += 8`
- `j = 3`: `sum += 9` $\rightarrow$ `17`.

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ — TLE for $N, Q = 10^5$.
- **Space Complexity:** $O(1)$ auxiliary.

## Optimal
### Intuition
Build `long[] pSum` with `pSum[0] = 0` and `pSum[i] = pSum[i - 1] + (i % 2 != 0 ? A[i] : 0)`, then answer every `[L, R]` query in $O(1)$.

### Approach
1. Guard empty input `A`.
2. Allocate `long[] pSum = new long[A.length]` and initialize `pSum[0] = 0`.
3. Loop `i` from `1` to `A.length - 1`:
   - If `i % 2 != 0`, `pSum[i] = pSum[i - 1] + A[i]`.
   - Else, `pSum[i] = pSum[i - 1]`.
4. For each query `[L, R]` in `B`:
   - Set `result[i] = (L == 0) ? pSum[R] : pSum[R] - pSum[L - 1]`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static long[] sumOfOddIndexedElements(int[] A, int[][] B) {
        if (A.length == 0) {
            return new long[0];
        }

        long[] pSum = new long[A.length];
        pSum[0] = 0;

        for (int i = 1; i < A.length; i++) {
            if (i % 2 != 0)
                pSum[i] = pSum[i - 1] + A[i];
            else
                pSum[i] = pSum[i - 1];
        }

        long[] result = new long[B.length];
        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];
            if (L == 0)
                result[i] = pSum[R];
            else
                result[i] = pSum[R] - pSum[L - 1];
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [2, 8, 3, 9, 15]`, `B = [[1, 4], [0, 2], [2, 3]]`
| Step | Query `[L, R]` | `pSum = [0, 8, 8, 17, 17]` | `result[i]` |
| :--- | :--- | :--- | :--- |
| 1 | `[1, 4]` | `pSum[4] - pSum[0] = 17 - 0` | `17` |
| 2 | `[0, 2]` | `L == 0` $\rightarrow$ `pSum[2]` | `8` |
| 3 | `[2, 3]` | `pSum[3] - pSum[1] = 17 - 8` | `9` |

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(N)$ preprocessing + $O(Q)$ queries.
- **Space Complexity:** $O(N)$ — for `pSum` (excluding output `result`).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns `long[0]` when empty; `[0, 0]` on `[5]` returns `[0]` since index `0` is even.
- **Boundary Indices (`L == R` at an even index, e.g., `[2, 2]`):** `pSum[2] - pSum[1] = 0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative values in `A` sum accurately in `long[]`.

## Key Learnings
- Remember `pSum[0] = 0` for odd-indexed prefix sums since index `0` is even (`0 % 2 == 0`).

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Sum of Even Indexed Elements in a Range]]
- [[Special Index]]

## When to Apply This Pattern
- Multiple `[L, R]` range sum queries over odd array indices.

