---
track: Intermediate
module: Intermediate Module 2
topic: Contest 1
pattern: Prefix Sum
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Range Divisibility

## Problem Statement
Given an integer array `A` of size $N$ and a 2D query array `B` of $Q$ queries where `B[i] = [L, R]`, return an integer array of size $Q$ where the $i$-th element is the count of numbers in `A[L .. R]` that are divisible by `7`.

## Examples
- **Input:** `A = [7, 9, 14, 21, 2, 5, 56]`, `B = [[1, 3], [4, 5], [2, 3], [0, 4]]`
- **Output:** `[2, 0, 2, 3]`
- **Explanation:** Multiples of `7` are at indices `0 (7)`, `2 (14)`, `3 (21)`, and `6 (56)`. In `[1, 3]` there are `2` (`14, 21`); in `[4, 5]` there are `0`; in `[2, 3]` there are `2` (`14, 21`); in `[0, 4]` there are `3` (`7, 14, 21`).

## Constraints and Observations
- **Constraints:** $1 \le N, Q \le 10^5$, $1 \le A[i] \le 10^9$, $0 \le L \le R < N$.
- **Key Observations:**
  - $N \times Q$ can reach $10^{10}$, so scanning `[L, R]` per query will TLE.
  - Build a prefix sum array `pref[]` where `pref[i]` stores the cumulative count of elements divisible by `7` in `A[0 .. i]`.
  - Any query `[L, R]` is then answered in $O(1)$: return `pref[R]` when `L == 0`, otherwise return `pref[R] - pref[L - 1]`.

## Pattern Recognition
- **Why Prefix Sum fits:** Counting elements satisfying a static predicate (`A[i] % 7 == 0`) over multiple `[L, R]` ranges is a direct prefix-sum-over-indicator-marks problem.

## Brute Force
### Intuition
For each query `[L, R]`, iterate `j` from `L` to `R` and count how many `A[j] % 7 == 0`.

### Approach
1. Allocate `int[] ans = new int[Q]`.
2. For each query `q` (`0 .. Q - 1`):
   - Count `j` in `[L, R]` where `A[j] % 7 == 0` and store in `ans[q]`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(int[] A, int[][] B) {
        int q = B.length;
        int[] ans = new int[q];

        for (int i = 0; i < q; i++) {
            int L = B[i][0];
            int R = B[i][1];
            int count = 0;
            for (int j = L; j <= R; j++) {
                if (A[j] % 7 == 0) {
                    count++;
                }
            }
            ans[i] = count;
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = [6, 7, 21, 20, 37]`, query `[1, 4]`
- Checks indices `1 (7)`, `2 (21)`, `3 (20)`, `4 (37)` $\rightarrow$ `2`.

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ (TLE for $N, Q = 10^5$).
- **Space Complexity:** $O(1)$ auxiliary (excluding output).

## Optimal
### Intuition
Build `pref[i]` storing the cumulative count of elements divisible by `7` in `A[0 .. i]` in a single pass using explicit `if-else` checks (`+ 1` when `A[i] % 7 == 0`, otherwise carry `pref[i - 1]` forward), then answer each `[L, R]` query in $O(1)$.

### Approach
1. Allocate `int[] pref = new int[n]`. If `A[0] % 7 == 0`, set `pref[0] = 1`; else set `pref[0] = 0`.
2. For `i` from `1` to `n - 1`:
   - If `A[i] % 7 == 0`, set `pref[i] = pref[i - 1] + 1`.
   - Else, set `pref[i] = pref[i - 1]`.
3. Allocate `int[] ans = new int[q]`.
4. For each query `i` with `L = B[i][0]` and `R = B[i][1]`:
   - If `L == 0`, set `ans[i] = pref[R]`.
   - Else, set `ans[i] = pref[R] - pref[L - 1]`.
5. Return `ans`.

### Java Code
```java
public class Solution {
    public static int[] solveOptimal(int[] A, int[][] B) {
        int n = A.length;
        int[] pref = new int[n];
        if (A[0] % 7 == 0) {
            pref[0] = 1;
        } else {
            pref[0] = 0;
        }

        for (int i = 1; i < n; i++) {
            if (A[i] % 7 == 0) {
                pref[i] = pref[i - 1] + 1;
            } else {
                pref[i] = pref[i - 1];
            }
        }

        int q = B.length;
        int[] ans = new int[q];
        for (int i = 0; i < q; i++) {
            int L = B[i][0];
            int R = B[i][1];

            if (L == 0) {
                ans[i] = pref[R];
            } else {
                ans[i] = pref[R] - pref[L - 1];
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = [2, 7, 14, 5, 7]`, `B = [[0, 2], [2, 4]]`
- `pref = [0, 1, 2, 2, 3]`
- Query `[0, 2]`: `L == 0` $\rightarrow$ `ans[0] = pref[2] = 2`
- Query `[2, 4]`: `L != 0` $\rightarrow$ `ans[1] = pref[4] - pref[1] = 3 - 1 = 2`.

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(N)$ preprocessing + $O(1)$ per query.
- **Space Complexity:** $O(N)$ for `pref` (excluding output `ans`).

## Edge Cases
- **`L == 0`:** Handled by the `if (L == 0)` branch, returning `pref[R]` directly rather than indexing `pref[-1]`.
- **`L == R`:** `pref[R] - pref[R - 1]` returns `1` if `A[R]` is divisible by `7`, else `0`.

## Key Learnings
- Any static range-count query ("how many elements in `[L, R]` satisfy property $P$?") reduces to a cumulative count prefix sum in $O(N + Q)$.

## Related Problems
- [[Lab - Prefix Sum & Carry Forward]] (Even Numbers in a Range)

## When to Apply This Pattern
- Multiple `[L, R]` count queries on an unchanging array.