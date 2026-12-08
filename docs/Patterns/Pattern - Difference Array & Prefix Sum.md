---
pattern: Difference Array & Prefix Sum
type: pattern
first_seen_in: Advanced Module 1 — One Dimensional Arrays
---

# Pattern: Difference Array & Prefix Sum

## When to Use It (Signals in Problem Statement & Constraints)
- Applying **multiple offline range-increment/decrement updates** (`+v` over `[s, N - 1]` or `[s, e]`) across $Q$ queries before reading the final array state.
- Input constraints $N, Q \le 10^5$ where updating elements inside each query takes $O(N \cdot Q) \approx 10^{10}$ operations (TLE), requiring $O(N + Q)$.

## Core Mechanics & Invariant
- **What state is maintained:**
  - `diff[]` of size $N$, storing net boundary changes rather than full element values.
- **How state updates per step:**
  - **Suffix update `[s, N - 1]` by `+v`:** `diff[s] += v`.
  - **Bounded range update `[s, e]` by `+v`:** `diff[s] += v`, and if `e + 1 < N`, `diff[e + 1] -= v` to cancel `+v` starting at `e + 1`.
  - **Reconstruction:** Take a single left-to-right prefix sum `diff[i] += diff[i - 1]` (`i = 1 .. N - 1`) after all queries finish.

## Standard Java Skeleton
```java
public class DifferenceArrayTemplate {
    public static long[] applyRangeQueries(int n, int[][] queries) {
        long[] diff = new long[n];

        for (int[] q : queries) {
            int s = q[0];
            int e = q[1];
            long v = q[2];

            diff[s] += v;
            if (e + 1 < n) {
                diff[e + 1] -= v;
            }
        }

        for (int i = 1; i < n; i++) {
            diff[i] += diff[i - 1];
        }

        return diff;
    }
}
```

## Complexity Profile
- **Typical Time Complexity:** $O(N + Q)$ — $O(1)$ per query + $O(N)$ final prefix-sum pass.
- **Typical Space Complexity:** $O(N)$ for the difference/result array ($O(1)$ auxiliary if applied directly on an existing array).

## Common Pitfalls
- **Missing bounds check on `e + 1`:** Writing `diff[e + 1] -= v` without `if (e + 1 < n)` throws `ArrayIndexOutOfBoundsException` whenever `e == n - 1`.
- **32-bit `int` overflow:** Use `long[]` when cumulative updates across $Q$ queries can exceed `Integer.MAX_VALUE`.
- **Interleaved online queries:** Difference arrays work when all updates happen before final array reconstruction; if updates and point/range reads interleave dynamically, use a Fenwick Tree / Segment Tree instead.

## Problems Practicing This Pattern
- [[Range Increment Query]]
- [[Continuous Sum Query]]
- [[Concept - One Dimensional Arrays]]