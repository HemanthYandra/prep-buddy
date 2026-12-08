---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Prefix Sum
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Range Sum Query

## Problem Statement
Given an integer array `A` of length $N$ and a 2D integer array `B` of dimensions $M \times 2$ where each row represents a query `[L, R]`, find and return the sum of all elements from index `L` to index `R` (inclusive) in `A` for every query.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4, 5]`, `B = [[0, 3], [1, 2]]`
- **Output:** `[10, 5]`
- **Explanation:**
  - `A[0..3]`: $1 + 2 + 3 + 4 = 10$.
  - `A[1..2]`: $2 + 3 = 5$.

**Example 2:**
- **Input:** `A = [2, 2, 2]`, `B = [[0, 0], [1, 2]]`
- **Output:** `[2, 4]`

## Constraints and Observations
- **Constraints:** $1 \le N, M \le 10^5$, $1 \le A[i] \le 10^9$, $0 \le L \le R < N$.
- **Key Observations:**
  - Brute-force summing `[L, R]` per query takes $O(N \cdot M)$ ($\approx 10^{10}$ operations), which TLEs.
  - Because $A[i] \le 10^9$ and $N \le 10^5$, the cumulative sum can reach $10^{14}$, exceeding `Integer.MAX_VALUE` ($\approx 2.14 \times 10^9$). `pSum` and `result` must use `long[]`.
  - Precomputing `pSum[i] = A[0] + ... + A[i]` answers each `[L, R]` in $O(1)$ via `L == 0 ? pSum[R] : pSum[R] - pSum[L - 1]`.

## Pattern Recognition
- **Why this pattern fits:** Multiple static `[L, R]` subarray sum queries on an immutable array are the canonical use case for a 1D prefix sum array (`Pattern - Prefix Sum`).

## Brute Force
### Intuition
For each query `[L, R]`, iterate `j` from `L` to `R` and accumulate `A[j]`.

### Approach
1. Allocate `long[] result = new long[B.length]`.
2. For each query `i` with `L = B[i][0]` and `R = B[i][1]`:
   - Loop `j` from `L` to `R` and add `A[j]` to `sum`.
   - Store `result[i] = sum`.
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
                sum += A[j];
            }
            result[i] = sum;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`, `B = [[0, 3], [1, 2]]`
- `[0, 3]`: $1 + 2 + 3 + 4 = 10$
- `[1, 2]`: $2 + 3 = 5$

### Complexity
- **Time Complexity:** $O(N \cdot M)$ — TLE for $N, M = 10^5$.
- **Space Complexity:** $O(1)$ auxiliary (excluding output).

## Optimal
### Intuition
Build a `long[] pSum` array where `pSum[i]` holds the cumulative sum of `A[0 .. i]`, then answer each query `[L, R]` in $O(1)$ by subtracting `pSum[L - 1]` from `pSum[R]` (or taking `pSum[R]` directly when `L == 0`).

### Approach
1. Guard empty input `A`.
2. Allocate `long[] pSum = new long[A.length]`; set `pSum[0] = A[0]`.
3. For `i` from `1` to `A.length - 1`:
   - `pSum[i] = pSum[i - 1] + A[i];`
4. Allocate `long[] result = new long[B.length]`.
5. For each query `i` (`L = B[i][0]`, `R = B[i][1]`):
   - If `L == 0`, `result[i] = pSum[R]`; else `result[i] = pSum[R] - pSum[L - 1]`.
6. Return `result`.

### Java Code
```java
public class Solution {
    public static long[] rangeSum(int[] A, int[][] B) {
        if (A.length == 0) {
            return new long[0];
        }

        long[] pSum = new long[A.length];
        pSum[0] = A[0];

        for (int i = 1; i < A.length; i++) {
            pSum[i] = pSum[i - 1] + A[i];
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
Input: `A = [1, 2, 3, 4, 5]`, `B = [[0, 3], [1, 2]]`
| Step | Query `[L, R]` | Lookup | `result[i]` |
| :--- | :--- | :--- | :--- |
| Preprocessing | — | `pSum = [1, 3, 6, 10, 15]` | — |
| 1 | `[0, 3]` | `L == 0` $\rightarrow$ `pSum[3]` | `10` |
| 2 | `[1, 2]` | `pSum[2] - pSum[0] = 6 - 1` | `5` |

### Complexity
- **Time Complexity:** $O(N + M)$ — $O(N)$ to build `pSum` + $O(M)$ to answer all queries.
- **Space Complexity:** $O(N)$ — for `pSum` (excluding output `result`).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns empty `long[0]` when `A.length == 0`; single element `[x]` with `[0, 0]` returns `[x]`.
- **Boundary Indices (`L = 0`, `L == R`):** `L == 0` avoids `pSum[-1]`; `L == R` returns `pSum[R] - pSum[R - 1] = A[R]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `long[]` prevents overflow when $N \cdot \max(A[i])$ reaches $10^{14}$.

## Key Learnings
- Always store prefix sums in `long[]` when $N \le 10^5$ and $A[i] \le 10^9$, and always guard `L == 0` before indexing `pSum[L - 1]`.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Sum of Even Indexed Elements in a Range]]

## When to Apply This Pattern
- Multiple `[L, R]` subarray sum queries on a static 1D array.

