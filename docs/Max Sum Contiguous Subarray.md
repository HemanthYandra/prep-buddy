---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Lecture
pattern: Kadane's Algorithm
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Max Sum Contiguous Subarray

## Problem Statement
Given an integer array `A` of size $N$, find and return the maximum sum among all non-empty contiguous subarrays of `A`.

## Examples
**Example 1:**
- **Input:** `A = [-2, 3, 4, -1, 5, -10, 7]`
- **Output:** `11`
- **Explanation:** The contiguous subarray `[3, 4, -1, 5]` sums to $3 + 4 - 1 + 5 = 11$, which is greater than any other subarray sum.

**Example 2:**
- **Input:** `A = [-4, -3, -6, -9, -2]`
- **Output:** `-2`
- **Explanation:** Since all elements are negative, the maximum non-empty contiguous subarray is the single element `[-2]` with sum `-2`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^6 \le A[i] \le 10^6$.
- **Key Observations:**
  - There are $\frac{N(N + 1)}{2}$ non-empty subarrays. For $N = 10^5$, enumerating all subarrays is too slow.
  - A negative running sum dragged forward reduces the sum of any future subarray that extends it, so once `currSum < 0` we discard it by resetting `currSum = 0`.
  - Updating `maxSum` before resetting `currSum` ensures all-negative inputs return the maximum element rather than `0`.

## Pattern Recognition
- **Why this pattern fits:** Finding the maximum sum of any contiguous subarray in $O(N)$ time and $O(1)$ space is the classic use case for Kadane's algorithm.

## Brute Force
### Intuition
Enumerate every subarray `[s, e]` (`0 <= s <= e < n`), sum its elements with a third loop `k` from `s` to `e`, and track the maximum sum.

### Approach
1. Initialize `maxSum = Long.MIN_VALUE`.
2. Loop `s` from `0` to `n - 1`:
   - Loop `e` from `s` to `n - 1`:
     - Compute `sum` of `A[s .. e]` and update `maxSum = Math.max(maxSum, sum)`.
3. Return `maxSum`.

### Java Code
```java
public class Solution {
    public static long maxSubarrayBrute(int[] A) {
        int n = A.length;
        long maxSum = Long.MIN_VALUE;

        for (int s = 0; s < n; s++) {
            for (int e = s; e < n; e++) {
                long sum = 0;
                for (int k = s; k <= e; k++) {
                    sum += A[k];
                }
                if (sum > maxSum) {
                    maxSum = sum;
                }
            }
        }
        return maxSum;
    }
}
```

### Dry Run
| Step | Subarray | Sum | `maxSum` |
| :--- | :--- | :--- | :--- |
| 1 | `[-2]` | `-2` | `-2` |
| 2 | `[-2, 3]` | `1` | `1` |
| 3 | `[3, 4, -1, 5]` | `11` | `11` |

### Complexity
- **Time Complexity:** $O(N^3)$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$.

## Better
### Intuition
For each starting index `s`, carry forward `sum` as `e` advances from `s` to `n - 1`, eliminating the innermost summation loop while keeping $O(1)$ space.

### Approach
1. Initialize `maxSum = Long.MIN_VALUE`.
2. For `s` from `0` to `n - 1`:
   - Set `long sum = 0`.
   - For `e` from `s` to `n - 1`:
     - `sum += A[e]`; update `maxSum = Math.max(maxSum, sum)`.
3. Return `maxSum`.

### Java Code
```java
public class Solution {
    public static long maxSubarrayBetter(int[] A) {
        int n = A.length;
        long maxSum = Long.MIN_VALUE;

        for (int s = 0; s < n; s++) {
            long sum = 0;
            for (int e = s; e < n; e++) {
                sum += A[e];
                if (sum > maxSum) {
                    maxSum = sum;
                }
            }
        }
        return maxSum;
    }
}
```

### Dry Run
| Step | Start `s` | End `e` | `sum` | `maxSum` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `0` | `-2` | `-2` |
| 2 | `1` | `4` (`[3..5]`) | `11` | `11` |

### Complexity
- **Time Complexity:** $O(N^2)$ (still TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Scan `A` once with `currSum` (sum of the current candidate subarray) and `maxSum` (best sum seen so far). Add `A[i]` to `currSum`, update `maxSum`, and if `currSum < 0`, reset `currSum = 0` because a negative prefix only hurts subsequent subarrays.

### Approach
1. Initialize `long currSum = 0` and `long maxSum = Long.MIN_VALUE`.
2. Loop `i` from `0` to `n - 1`:
   - `currSum += A[i];`
   - If `currSum > maxSum`, `maxSum = currSum`.
   - If `currSum < 0`, `currSum = 0`.
3. Return `maxSum`.

### Java Code
```java
public class Solution {
    public static long maxSubarrayOptimal(int[] A) {
        int n = A.length;
        long currSum = 0;
        long maxSum = Long.MIN_VALUE;

        for (int i = 0; i < n; i++) {
            currSum += A[i];
            if (currSum > maxSum) {
                maxSum = currSum;
            }
            if (currSum < 0) {
                currSum = 0;
            }
        }
        return maxSum;
    }
}
```

### Dry Run
Input: `A = [-2, 3, 4, -1, 5, -10, 7]`
| Step | `i` | `A[i]` | `currSum` (after add) | `maxSum` | `currSum` (after reset) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `-2` | `-2` | `-2` | `0` |
| 2 | `1` | `3` | `3` | `3` | `3` |
| 3 | `2` | `4` | `7` | `7` | `7` |
| 4 | `3` | `-1` | `6` | `7` | `6` |
| 5 | `4` | `5` | `11` | `11` | `11` |
| 6 | `5` | `-10` | `1` | `11` | `1` |
| 7 | `6` | `7` | `8` | `11` | `8` |

### Complexity
- **Time Complexity:** $O(N)$ — single pass through `A`.
- **Space Complexity:** $O(1)$ — two scalar `long` variables.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Single element `[-5]` returns `-5`; `[9]` returns `9`.
- **Boundary Indices (`0`, `N - 1`):** Optimal subarray can start at `0` or end at `N - 1` naturally because `maxSum` is updated on every index `i`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-negative arrays return the least-negative value; use `long` when sums can exceed `Integer.MAX_VALUE`.

## Key Learnings
- Always update `maxSum` before resetting `currSum < 0` so all-negative inputs are handled without special cases.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Max Sum Subarray of Size K]]

## When to Apply This Pattern
- Finding the maximum (or minimum via sign flip) contiguous subarray sum in linear time and constant space.

