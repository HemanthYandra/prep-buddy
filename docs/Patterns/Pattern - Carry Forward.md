---
module: Intermediate Module 1
pattern: Carry Forward
type: pattern
---

# Pattern: Carry Forward

## When to Use It
- Counting ordered pairs `(i, j)` with `i < j` where `A[i]` pairs with a count/property on its right (or left).
- Comparing `A[i]` against the running minimum, maximum, or latest occurrence seen so far.

## Core Mechanics
- Scan in one direction (left-to-right or right-to-left) while maintaining a scalar accumulator (`count`, `maxFromRight`, `lastMin`, `lastMax`, `leftSum`) instead of running an inner loop.

## Standard Java Skeleton
```java
int runningMax = A[n - 1];
for (int i = n - 2; i >= 0; i--) {
    if (A[i] > runningMax) {
        // Process valid element
        runningMax = A[i];
    }
}
```

## Common Pitfalls
- Scanning in the wrong direction when the condition depends on suffix elements rather than prefix elements.
- Initializing running extrema to `0` instead of `Integer.MIN_VALUE` / `Integer.MAX_VALUE` or an actual array element.

## Problems Practicing This Pattern
- [[AG Pairs]]
- [[Leaders in an Array]]
- [[Smallest Subarray with Min and Max]]
- [[Equilibrium Index]]

