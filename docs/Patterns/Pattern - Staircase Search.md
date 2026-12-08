---
module: Intermediate Module 2
pattern: Staircase Search
type: pattern
---

# Pattern: Staircase Search

## When to Use It
- Searching or locating a target in a 2D matrix sorted in non-decreasing order along **both** rows and columns.

## Core Mechanics
- Start at a corner where moving one way increases values and moving the perpendicular way decreases values—such as top-right `(0, M - 1)` (down increases, left decreases) or bottom-left `(N - 1, 0)` (up decreases, right increases).
- Each step eliminates a full row or column in $O(N + M)$ total time.

## Standard Java Skeleton
```java
int i = 0, j = m - 1;
while (i < n && j >= 0) {
    if (mat[i][j] == target) return true;
    else if (mat[i][j] < target) i++;
    else j--;
}
```

## Common Pitfalls
- Starting at top-left `(0, 0)` or bottom-right `(N - 1, M - 1)`, where both directions move monotonically in the same direction.

## Problems Practicing This Pattern
- [[Search in Row-Wise Column-Wise Sorted Matrix]]