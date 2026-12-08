---
type: mistake-log
module: Advanced Module 1
error_category: edge-case
resolved: true
date: 2026-11-27
---

# Mistake: One Dimensional Arrays, Difference Updates & Interval Edge Cases

## Where It Happened
- **Problem / Concept Notes:** [[Max Sum Contiguous Subarray]] | [[Continuous Sum Query]] | [[Merge Sorted Overlapping Intervals]]

## What I Did Wrong
1. **Kadane's Algorithm (`Max Sum Contiguous Subarray`):** Resetting `currSum = 0` when `currSum < 0` *before* updating `maxSum`, or using `int` instead of `long` for `currSum` / `maxSum` when $N \le 10^5$ and $|A[i]| \le 10^6$.
2. **Difference Array (`Continuous Sum Query`):** Writing `ans[e + 1] -= v` without checking `if (e + 1 < N)`, or keeping `ans[]` as `int[]` instead of `long[]` across $Q \le 10^5$ queries.
3. **Merge Sorted Overlapping Intervals:**
   - Forgetting to append the final tracked interval `[s1, e1]` after the `for` loop ends.
   - Overwriting `e1 = e2` instead of `e1 = Math.max(e1, e2)` when a later interval is completely contained inside `[s1, e1]`.
   - Indexing `A.get(0)` without guarding `A == null || A.isEmpty()`.

## Why It Failed
- Resetting `currSum = 0` before checking `currSum > maxSum` returns `0` instead of the least-negative number when all elements are negative.
- When `e == N - 1`, `e + 1 == N`, causing an immediate `ArrayIndexOutOfBoundsException`.
- In interval merging, the loop only commits `[s1, e1]` when a *non-overlapping* interval arrives—so the last active interval is never added unless flushed after the loop.

## Buggy Code vs. Corrected Fix (Java)
```java
// Buggy snippets
// 1. Kadane's reset before max update
if (currSum < 0) currSum = 0;
maxSum = Math.max(maxSum, currSum);

// 2. Difference array without right-bound guard
ans[s] += v;
ans[e + 1] -= v; // ArrayIndexOutOfBoundsException when e == N - 1

// 3. Merge intervals missing post-loop flush & max end
if (s2 <= e1) {
    e1 = e2; // Bug: shrinks e1 when [s2, e2] is nested inside [s1, e1]
}
// Bug: forgot ans.add(makeInterval(s1, e1)) after loop
```

```java
// Corrected snippets
// 1. Kadane's update maxSum first, then reset negative running sum
currSum += x;
if (currSum > maxSum) maxSum = currSum;
if (currSum < 0) currSum = 0;

// 2. Difference array with right-bound guard and long[]
ans[s] += v;
if (e + 1 < N) {
    ans[e + 1] -= v;
}

// 3. Merge intervals with Math.max and post-loop flush
if (s2 <= e1) {
    e1 = Math.max(e1, e2);
} else {
    ans.add(makeInterval(s1, e1));
    s1 = s2;
    e1 = e2;
}
ans.add(makeInterval(s1, e1));
```

## Rule to Remember Next Time
- **Kadane's:** Update `maxSum` *before* resetting `currSum < 0`, and accumulate in `long`.
- **Difference Array:** Always guard `if (e + 1 < N)` before subtracting at `e + 1`, and use `long[]`.
- **Merge Intervals:** Use `e1 = Math.max(e1, e2)` on overlap, guard empty input before `A.get(0)`, and always flush `[s1, e1]` after the loop.

