---
module: Intermediate Module 1
pattern: Prefix Sum
type: pattern
---

# Pattern: Prefix Sum

## When to Use It
- Multiple range sum or range count queries `[L, R]` on a static array ($Q$ up to $10^5$).
- Partitioning an array around an index `i` where prefix and suffix aggregates must be queried in $O(1)$.

## Core Mechanics
- Precompute `pf[i] = pf[i - 1] + weight(A[i], i)` where `weight` can be `A[i]`, a parity-filtered `A[i]`, or a `0/1` indicator mark.
- Answer `[L, R]` in $O(1)$ via `pf[R] - (L == 0 ? 0 : pf[L - 1])`.

## Standard Java Skeleton
```java
long[] pf = new long[n];
pf[0] = A[0];
for (int i = 1; i < n; i++) {
    pf[i] = pf[i - 1] + A[i];
}
long rangeSum = (L == 0) ? pf[R] : pf[R] - pf[L - 1];
```

## Common Pitfalls
- Forgetting `L == 0` check (`pf[-1]` throws `ArrayIndexOutOfBoundsException`).
- Using `int[]` instead of `long[]` when summing up to $10^5$ integers.
- Confusing index parity (`i % 2 == 0`) with value parity (`A[i] % 2 == 0`).

## Problems Practicing This Pattern
- [[Special Index]]
- [[Equilibrium Index]]
- [[Lab - Prefix Sum & Carry Forward]]

