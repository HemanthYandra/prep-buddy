---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Prefix Sum (Parity-Filtered)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Sum of Even Indexed Elements in a Range

## Problem Statement
Given an integer array `A` of size $N$ and a 2D array `B` of $Q$ queries where each row `B[i] = [L, R]`, calculate and return the **sum of elements at even indices** (`k % 2 == 0`) within the inclusive range `[L, R]` for each query.

## Examples
**Example 1:**
- **Input:** `A = [2, 8, 3, 9, 15]`, `B = [[1, 4], [0, 2], [2, 3]]`
- **Output:** `[18, 5, 3]`
- **Explanation:**
  - `[1, 4]`: even indices are `2, 4` $\rightarrow$ `A[2] + A[4] = 3 + 15 = 18`.
  - `[0, 2]`: even indices are `0, 2` $\rightarrow$ `A[0] + A[2] = 2 + 3 = 5`.
  - `[2, 3]`: even index is `2` $\rightarrow$ `A[2] = 3`.

**Example 2:**
- **Input:** `A = [5, 15, 25, 35, 45]`, `B = [[1, 1], [0, 0]]`
- **Output:** `[0, 5]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$, $1 \le Q \le 10^5$, $0 \le L \le R < N$.
- **Key Observations:**
  - Index parity (`i % 2 == 0`) is a fixed property of each position in `A`.
  - Define `pSum[i]` as the sum of elements at even indices in `A[0 .. i]`: add `A[i]` when `i % 2 == 0`, otherwise carry forward `pSum[i - 1]` unchanged.
  - Each `[L, R]` query is answered in $O(1)$ via `L == 0 ? pSum[R] : pSum[R] - pSum[L - 1]`.

## Pattern Recognition
- **Why this pattern fits:** Filtered range sums (even indices, odd indices, or elements matching a predicate) reduce to a standard prefix sum where non-matching positions contribute `0`.

## Brute Force
### Intuition
For each query `[L, R]`, scan `j` from `L` to `R` and add `A[j]` whenever `j % 2 == 0`.

### Approach
1. Allocate `long[] result = new long[B.length]`.
2. For each query `[L, R]`:
   - Loop `j` from `L` to `R`: if `j % 2 == 0`, add `A[j]`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static long[] rangeSumBrute(int[] A, int[][] B) {
        long[] result = new long[B.length];
        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];
            long sum = 0;
            for (int j = L; j <= R; j++) {
                if (j % 2 == 0) {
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
- `j = 2`: `sum += 3`
- `j = 4`: `sum += 15` $\rightarrow$ `18`.

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ — TLE for $N, Q = 10^5$.
- **Space Complexity:** $O(1)$ auxiliary.

## Optimal
### Intuition
Precompute `pSum[i]` containing the prefix sum of even-indexed elements up to `i` (`pSum[0] = A[0]`; for `i >= 1`, add `A[i]` if `i % 2 == 0`, else copy `pSum[i - 1]`), then answer each query in $O(1)$.

### Approach
1. Guard empty array `A`.
2. Allocate `long[] pSum = new long[A.length]` and initialize `pSum[0] = A[0]`.
3. Loop `i` from `1` to `A.length - 1`:
   - If `i % 2 == 0`, `pSum[i] = pSum[i - 1] + A[i]`.
   - Else, `pSum[i] = pSum[i - 1]`.
4. For each query `[L, R]` in `B`:
   - Set `result[i] = (L == 0) ? pSum[R] : pSum[R] - pSum[L - 1]`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static long[] rangeSum(int[] A, int[][] B) {
        if (A.length == 0) {
            return new long[0];
        }

        long[] pSum = new long[A.length];
        // Initialize with the first element since index 0 is an even index.
        pSum[0] = A[0];

        for (int i = 1; i < A.length; i++) {
            // If the current index is even, add its value to the prefix sum.
            // Otherwise, carry forward the previous prefix sum unchanged.
            if (i % 2 == 0)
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
| Step | Query `[L, R]` | `pSum = [2, 2, 5, 5, 20]` | `result[i]` |
| :--- | :--- | :--- | :--- |
| 1 | `[1, 4]` | `pSum[4] - pSum[0] = 20 - 2` | `18` |
| 2 | `[0, 2]` | `L == 0` $\rightarrow$ `pSum[2]` | `5` |
| 3 | `[2, 3]` | `pSum[3] - pSum[1] = 5 - 2` | `3` |

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(N)$ preprocessing + $O(Q)$ queries.
- **Space Complexity:** $O(N)$ — for `pSum` (excluding output `result`).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns `long[0]` when empty; `[0, 0]` on `[5]` returns `[5]`.
- **Boundary Indices (`L == R` at an odd index, e.g., `[1, 1]`):** `pSum[1] - pSum[0] = 0`, accurately returning `0` when no even indices lie in `[L, R]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative values in `A` sum accurately in `long[]`.

## Key Learnings
- Building parity-filtered prefix sums (`pSumEven` and `pSumOdd`) is the foundation for problems like `Special Index` where removing an element flips the parity of all subsequent indices.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Range Sum Query]]
- [[Special Index]]

## When to Apply This Pattern
- Multiple `[L, R]` range queries restricted to even (or odd) array indices.

