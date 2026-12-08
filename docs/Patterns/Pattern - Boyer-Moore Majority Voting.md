---
module: Intermediate Module 2
pattern: Boyer-Moore Majority Voting
type: pattern
---

# Pattern: Boyer-Moore Majority Voting

## When to Use It
- Finding elements whose frequency exceeds $\lfloor N / 2 \rfloor$ or $\lfloor N / 3 \rfloor$ in $O(N)$ time and $O(1)$ auxiliary space.

## Core Mechanics
- Pair/cancel distinct elements against candidate vote counters (`c1`, `c2`).
- Any element occurring strictly more than $\lfloor N / k \rfloor$ times cannot be completely eliminated by cancelling groups of $k$ distinct elements.
- Always run a verification pass when existence is not guaranteed.

## Standard Java Skeleton
```java
int candidate = 0, count = 0;
for (int x : nums) {
    if (count == 0) candidate = x;
    count += (x == candidate) ? 1 : -1;
}
```

## Common Pitfalls
- Skipping the verification pass when a majority element is not guaranteed.
- Allowing a zero-count slot to adopt a value already held with positive count by the other candidate in the $N / 3$ case.

## Problems Practicing This Pattern
- [[Majority Element I (N by 2)]]
- [[Majority Element II (N by 3)]]