---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Prefix Sum (Indicator Count)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Odd Numbers in a Range

## Problem Statement
Given an integer array `A` of length $N$ and a 2D array `B` of $Q$ queries where each row is `[L, R]`, return an integer array where the $i$-th element is the count of **odd numbers** (`A[k] % 2 != 0`) in the subarray `A[L .. R]`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4, 5]`, `B = [[0, 2], [2, 4], [1, 4]]`
- **Output:** `[2, 2, 2]`
- **Explanation:**
  - `[0, 2]` (`[1, 2, 3]`): `{1, 3}` $\rightarrow$ `2`.
  - `[2, 4]` (`[3, 4, 5]`): `{3, 5}` $\rightarrow$ `2`.
  - `[1, 4]` (`[2, 3, 4, 5]`): `{3, 5}` $\rightarrow$ `2`.

**Example 2:**
- **Input:** `A = [2, 1, 8, 3, 9, 6]`, `B = [[0, 3], [3, 5], [1, 3], [2, 4]]`
- **Output:** `[2, 2, 2, 2]`

## Constraints and Observations
- **Constraints:** $1 \le N, Q \le 10^5$, $1 \le A[i] \le 10^9$, $0 \le L \le R < N$.
- **Key Observations:**
  - Using `A[i] % 2 != 0` (rather than `A[i] % 2 == 1`) safely handles both positive and negative odd numbers in Java (`-3 % 2 == -1 != 0`).
  - Building `pSum[i]` as the cumulative count of odd numbers in `A[0 .. i]` answers every `[L, R]` query in $O(1)$.

## Pattern Recognition
- **Why this pattern fits:** Counting elements matching a static predicate (`A[i] % 2 != 0`) over multiple `[L, R]` ranges reduces to a cumulative indicator prefix sum.

## Brute Force
### Intuition
For each query `[L, R]`, iterate `j` from `L` to `R` and count how many `A[j] % 2 != 0`.

### Approach
1. Allocate `int[] result = new int[B.length]`.
2. For each query `[L, R]`:
   - Count `j` in `[L, R]` with `A[j] % 2 != 0`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(int[] A, int[][] B) {
        int[] result = new int[B.length];
        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];
            int count = 0;
            for (int j = L; j <= R; j++) {
                if (A[j] % 2 != 0) {
                    count++;
                }
            }
            result[i] = count;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`, query `[0, 2]`
- Odd values in `[1, 2, 3]` are `1` and `3` $\rightarrow$ `2`.

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ — TLE for $N, Q = 10^5$.
- **Space Complexity:** $O(1)$ auxiliary.

## Optimal
### Intuition
Build `int[] pSum` storing the cumulative count of odd numbers in `A[0 .. i]`, then answer each `[L, R]` query in $O(1)$ via `L == 0 ? pSum[R] : pSum[R] - pSum[L - 1]`.

### Approach
1. Guard empty input `A`.
2. Allocate `int[] pSum = new int[A.length]`; set `pSum[0] = (A[0] % 2 != 0) ? 1 : 0`.
3. Loop `i` from `1` to `A.length - 1`:
   - If `A[i] % 2 != 0`, `pSum[i] = pSum[i - 1] + 1`; else `pSum[i] = pSum[i - 1]`.
4. For each query `[L, R]` in `B`:
   - Set `result[i] = (L == 0) ? pSum[R] : pSum[R] - pSum[L - 1]`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A, int[][] B) {
        if (A.length == 0) {
            return new int[0];
        }

        int[] pSum = new int[A.length];

        if (A[0] % 2 != 0) {
            pSum[0] = 1;
        } else {
            pSum[0] = 0;
        }

        for (int i = 1; i < A.length; i++) {
            if (A[i] % 2 != 0) {
                pSum[i] = pSum[i - 1] + 1;
            } else {
                pSum[i] = pSum[i - 1];
            }
        }

        int[] result = new int[B.length];

        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];

            if (L == 0) {
                result[i] = pSum[R];
            } else {
                result[i] = pSum[R] - pSum[L - 1];
            }
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`, `B = [[0, 2], [2, 4], [1, 4]]`
| Step | Query `[L, R]` | `pSum = [1, 1, 2, 2, 3]` | `result[i]` |
| :--- | :--- | :--- | :--- |
| 1 | `[0, 2]` | `L == 0` $\rightarrow$ `pSum[2]` | `2` |
| 2 | `[2, 4]` | `pSum[4] - pSum[1] = 3 - 1` | `2` |
| 3 | `[1, 4]` | `pSum[4] - pSum[0] = 3 - 1` | `2` |

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(N)$ preprocessing + $O(Q)$ queries.
- **Space Complexity:** $O(N)$ — for `pSum` (excluding output `result`).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Empty input returns `int[0]`; `[7]` with `[0, 0]` returns `[1]`.
- **Boundary Indices (`L = 0`, `L == R`):** `L == 0` avoids `pSum[-1]`; `L == R` returns `1` if `A[R]` is odd, else `0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `A[i] % 2 != 0` handles negative odd integers cleanly in Java.

## Key Learnings
- Always prefer `x % 2 != 0` over `x % 2 == 1` in Java so negative odd numbers (`-5 % 2 == -1`) are never missed.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Even Numbers in a Range]]
- [[Range Divisibility]]

## When to Apply This Pattern
- Multiple `[L, R]` range count queries for odd numbers (or any static predicate).

