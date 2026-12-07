---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Homework
pattern: Single-Pass Linear Scan
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Second Largest

## Problem Statement
Given an integer array `A`, find and return the **second largest distinct element** in the array. If no such element exists, return `-1`.

## Examples
**Example 1:**
- **Input:** `A = [2, 1, 2]`
- **Output:** `1`
- **Explanation:** The largest element is `2` and the second largest distinct element is `1`.

**Example 2:**
- **Input:** `A = [2]`
- **Output:** `-1`
- **Explanation:** Only one distinct element exists, so there is no second largest element.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$, $0 \le A[i] \le 10^9$.
- **Key Observations:**
  - We need the **second largest distinct** element—duplicates of the maximum (like `[2, 1, 2]`) must not count as the second largest.
  - Tracking `max` and `secondMax` in a single pass handles both strict increases (`A[i] > max`, shifting the old `max` down to `secondMax`) and runner-up updates (`A[i] < max && A[i] > secondMax`).
  - Note: Because problem constraints specify $0 \le A[i] \le 10^9$, `Integer.MIN_VALUE` safely acts as a sentinel for "unassigned". (If `Integer.MIN_VALUE` could ever be a valid array element, use `long` with `Long.MIN_VALUE` or a boolean flag.)

## Pattern Recognition
- **Why this pattern fits:** Maintaining top-$k$ ($k = 2$) distinct order statistics in a single $O(N)$ pass avoids $O(N \log N)$ sorting and uses $O(1)$ space.

## Brute Force
### Intuition
Sort `A` in ascending order, then scan backward from the end to find the first element strictly less than `A[N - 1]`.

### Approach
1. Sort `A` using `Arrays.sort(A)`.
2. Let `largest = A[A.length - 1]`.
3. Loop `i` from `A.length - 2` down to `0`:
   - If `A[i] < largest`, return `A[i]`.
4. Return `-1`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int solveBrute(int[] A) {
        if (A == null || A.length < 2) {
            return -1;
        }
        Arrays.sort(A);
        int largest = A[A.length - 1];
        for (int i = A.length - 2; i >= 0; i--) {
            if (A[i] < largest) {
                return A[i];
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `A = [2, 1, 2]`
- Sorted: `[1, 2, 2]`, `largest = 2`
- `i = 1`: `A[1] = 2 == largest` (skip)
- `i = 0`: `A[0] = 1 < 2` $\rightarrow$ return `1`.

### Complexity
- **Time Complexity:** $O(N \log N)$ due to sorting.
- **Space Complexity:** $O(1)$ auxiliary (mutates input array).

## Optimal
### Intuition
Track `max` and `secondMax` in one scan. Whenever a new maximum arrives (`A[i] > max`), demote the previous `max` to `secondMax` before updating `max`; otherwise, if `A[i] < max && A[i] > secondMax`, update `secondMax`.

### Approach
1. If `A.length == 0`, return `-1`.
2. Initialize `max = Integer.MIN_VALUE` and `secondMax = Integer.MIN_VALUE`.
3. Loop `i` from `0` to `A.length - 1`:
   - If `A[i] > max`: set `secondMax = max` and `max = A[i]`.
   - If `A[i] > secondMax && A[i] < max`: set `secondMax = A[i]`.
1. If `secondMax == Integer.MIN_VALUE`, return `-1`; otherwise return `secondMax`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int max = Integer.MIN_VALUE;
        int secondMax = Integer.MIN_VALUE;

        if (A.length == 0) {
            return -1;
        }

        for (int i = 0; i < A.length; i++) {
            if (A[i] > max) {
                secondMax = max;
                max = A[i];
            }

            if (A[i] > secondMax && A[i] < max) {
                secondMax = A[i];
            }
        }

        if (secondMax == Integer.MIN_VALUE) {
            return -1;
        }
        return secondMax;
    }
}
```

### Dry Run
Input: `A = [2, 1, 2]`
| Step | `i` | `A[i]` | `max` | `secondMax` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | `2` | `MIN_VALUE` |
| 2 | `1` | `1` | `2` | `1` |
| 3 | `2` | `2` | `2` | `1` |

Result: `secondMax = 1`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass without modifying `A`.
- **Space Complexity:** $O(1)$ — two scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns `-1` safely.
- **Boundary Indices (`0`, `N - 1`):** Handles largest/second-largest occurring at either end or in descending/ascending order.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Duplicate maxima (`[5, 5, 5]`) leave `secondMax == Integer.MIN_VALUE` and return `-1` because `A[i] < max` is required for runner-up updates.

## Key Learnings
- Always enforce strict inequality (`A[i] < max`) when updating `secondMax` so duplicate occurrences of the largest element are ignored.

## Related Problems
- [[Concept - Intro to Arrays]]
- [[Max Min of an Array]]

## When to Apply This Pattern
- Finding the second largest or second smallest distinct element in a stream or unsorted array in $O(N)$ time and $O(1)$ space.

