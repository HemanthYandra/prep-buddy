---
pattern: Kadane's Algorithm
type: pattern
first_seen_in: Advanced Module 1 — One Dimensional Arrays
---

# Pattern: Kadane's Algorithm

## When to Use It (Signals in Problem Statement & Constraints)
- Finding the **maximum (or minimum) sum of a contiguous subarray** (or circular/2D extension) in an array containing both positive and negative numbers.
- Input constraints $N \le 10^5$ or $10^6$, requiring an $O(N)$ time, $O(1)$ space solution instead of $O(N^2)$ subarray enumeration.

## Core Mechanics & Invariant
- **What state is maintained:**
  - `currSum`: the best contiguous subarray sum ending at the current index `i`.
  - `maxSum`: the best contiguous subarray sum observed anywhere across `0 .. i`.
- **How state updates per step:**
  - Add `A[i]` to `currSum`.
  - Update `maxSum = Math.max(maxSum, currSum)` **before** any reset (so all-negative arrays still record the largest single negative value).
  - If `currSum < 0`, reset `currSum = 0` because carrying a negative prefix forward only reduces any subsequent subarray's sum.

## Standard Java Skeleton
```java
public class KadaneTemplate {
    public static long maxSubarraySum(int[] A) {
        long currSum = 0;
        long maxSum = Long.MIN_VALUE;

        for (int x : A) {
            currSum += x;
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

## Complexity Profile
- **Typical Time Complexity:** $O(N)$ — single linear pass.
- **Typical Space Complexity:** $O(1)$ — two scalar accumulators.

## Common Pitfalls
- **Resetting `currSum = 0` before updating `maxSum`:** Causes all-negative arrays (e.g., `[-4, -3, -2]`) to return `0` instead of `-2`.
- **Using `int` instead of `long`:** For $N \le 10^5$ and $|A[i]| \le 10^6$ or $10^9$, the subarray sum can overflow 32-bit `int`.

## Problems Practicing This Pattern
- [[Max Sum Contiguous Subarray]]
- [[Concept - One Dimensional Arrays]]