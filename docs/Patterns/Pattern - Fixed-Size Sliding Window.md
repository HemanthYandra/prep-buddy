---
module: Intermediate Module 1
pattern: Fixed-Size Sliding Window
type: pattern
---

# Pattern: Fixed-Size Sliding Window

## When to Use It
- Optimizing or counting over all contiguous subarrays of a **known fixed length $K$**.

## Core Mechanics
- Build the initial window `[0 .. K - 1]` in $O(K)$.
- Slide `[s .. e]` right by one position per step (`s = 1, e = K` until `e == N - 1`), removing `A[s - 1]` and incorporating `A[e]` in $O(1)$.

## Standard Java Skeleton
```java
long sum = 0;
for (int i = 0; i < k; i++) sum += A[i];
long best = sum;

for (int s = 1, e = k; e < n; s++, e++) {
    sum = sum - A[s - 1] + A[e];
    best = Math.max(best, sum);
}
```

## Common Pitfalls
- Off-by-one window bounds (`e = k - 1` for the first window, so the first slide starts at `s = 1, e = k`).
- Forgetting that there are `N - K + 1` total windows.

## Problems Practicing This Pattern
- [[Max Subarray Sum of Length K]]

