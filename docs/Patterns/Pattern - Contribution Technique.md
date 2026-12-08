---
module: Intermediate Module 1
pattern: Contribution Technique
type: pattern
---

# Pattern: Contribution Technique

## When to Use It
- Computing a total sum or aggregate across **all subarrays** (or subsets) when brute-force enumeration takes $\Omega(N^2)$.

## Core Mechanics
- Count how many subarrays include index `i`: `(i + 1)` valid start indices $\times$ `(N - i)` valid end indices.
- Sum `A[i] * (i + 1) * (N - i)` across `i = 0 .. N - 1` in $O(N)$ time and $O(1)$ space.

## Standard Java Skeleton
```java
long total = 0;
for (int i = 0; i < n; i++) {
    long freq = (long) (i + 1) * (n - i);
    total += freq * A[i];
}
```

## Common Pitfalls
- Multiplying `(i + 1) * (n - i)` in 32-bit `int` before assigning to `long`, causing silent overflow for $N \ge 46{,}341$.

## Problems Practicing This Pattern
- [[Sum of All Subarray Sums]]

