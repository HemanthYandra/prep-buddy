---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Assignment
pattern: Single-Pass Linear Scan
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Max Min of an Array

## Problem Statement
Given an integer array `A` of size $N$, find and return the sum of the **maximum** and **minimum** elements in the array.

## Examples
**Example 1:**
- **Input:** `A = [-2, 1, -4, 5, 3]`
- **Output:** `1`
- **Explanation:** Maximum is `5` and minimum is `-4`; `5 + (-4) = 1`.

**Example 2:**
- **Input:** `A = [1, 3, 4, 1]`
- **Output:** `5`
- **Explanation:** Maximum is `4` and minimum is `1`; `4 + 1 = 5`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$.
- **Key Observations:**
  - Both the minimum and maximum elements can be tracked in a single left-to-right scan without sorting.
  - Because $-10^9 \le A[i] \le 10^9$, `min + max` lies in $[-2 \times 10^9, 2 \times 10^9]$, which fits within a 32-bit signed `int` (`Integer.MIN_VALUE` to `Integer.MAX_VALUE`).

## Pattern Recognition
- **Why this pattern fits:** Computing global extrema (`min` and `max`) over an unsorted array requires inspecting every element once in $O(N)$ time and $O(1)$ space.

## Brute Force
### Intuition
Sort the array in ascending order, then add the first element `A[0]` (minimum) and last element `A[N - 1]` (maximum).

### Approach
1. Sort `A` with `Arrays.sort(A)`.
2. Return `A[0] + A[A.length - 1]`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int solveBrute(int[] A) {
        Arrays.sort(A);
        return A[0] + A[A.length - 1];
    }
}
```

### Dry Run
Input: `A = [-2, 1, -4, 5, 3]`
- After sorting: `[-4, -2, 1, 3, 5]`
- `A[0] + A[4] = -4 + 5 = 1`.

### Complexity
- **Time Complexity:** $O(N \log N)$ due to sorting.
- **Space Complexity:** $O(1)$ auxiliary (mutates input array).

## Optimal
### Intuition
Initialize `max = Integer.MIN_VALUE` and `min = Integer.MAX_VALUE`, scan through `A` once updating both extrema, and return `min + max`.

### Approach
1. Initialize `int max = Integer.MIN_VALUE` and `int min = Integer.MAX_VALUE`.
2. Loop `i` from `0` to `A.length - 1`:
   - If `A[i] > max`, set `max = A[i]`.
   - If `A[i] < min`, set `min = A[i]`.
3. Return `min + max`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int max = Integer.MIN_VALUE;
        int min = Integer.MAX_VALUE;

        for (int i = 0; i < A.length; i++) {
            if (A[i] > max) {
                max = A[i];
            }
            if (A[i] < min) {
                min = A[i];
            }
        }
        return min + max;
    }
}
```

### Dry Run
Input: `A = [-2, 1, -4, 5, 3]`
| Step | `i` | `A[i]` | `max` | `min` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `-2` | `-2` | `-2` |
| 2 | `1` | `1` | `1` | `-2` |
| 3 | `2` | `-4` | `1` | `-4` |
| 4 | `3` | `5` | `5` | `-4` |
| 5 | `4` | `3` | `5` | `-4` |

Result: `-4 + 5 = 1`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear traversal.
- **Space Complexity:** $O(1)$ — two scalar variables, without mutating `A`.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `A = [7]` updates both `max = 7` and `min = 7`, returning `14`.
- **Boundary Indices (`0`, `N - 1`):** Extrema at either endpoint are checked properly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-negative arrays (e.g., `[-5, -2, -9]`) work because `max` starts at `Integer.MIN_VALUE` rather than `0`; `min + max` stays within `[-2e9, 2e9]`.

## Key Learnings
- Never initialize `max = 0` or `min = 0` when tracking extrema of arrays that can contain negative or strictly positive numbers; use `Integer.MIN_VALUE` / `Integer.MAX_VALUE` or `A[0]`.

## Related Problems
- [[Concept - Intro to Arrays]]
- [[Smallest Subarray with Min and Max]]

## When to Apply This Pattern
- Finding global minimum, maximum, or range statistics in a single pass without modifying the input array.

