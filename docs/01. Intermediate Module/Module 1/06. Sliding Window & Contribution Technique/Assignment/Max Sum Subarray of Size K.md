---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Assignment
pattern: Fixed-Size Sliding Window
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Max Sum Subarray of Size K

## Problem Statement
Given an integer array `A` of size $N$ and a positive integer `K`, find and return the **maximum sum** among all contiguous subarrays of size `K`.

## Examples
**Example 1:**
- **Input:** `A = [2, 1, 5, 1, 3, 2]`, `K = 3`
- **Output:** `9`
- **Explanation:** Subarray `[5, 1, 3]` of length `3` has the maximum sum $5 + 1 + 3 = 9$.

**Example 2:**
- **Input:** `A = [-3, -2, -5, -1]`, `K = 2`
- **Output:** `-5`
- **Explanation:** Window sums are `-5`, `-7`, `-6`; initializing `result = sum` (the first window's sum) ensures negative maximums are handled properly.

## Constraints and Observations
- **Constraints:** $1 \le K \le N \le 10^5$, $-10^4 \le A[i] \le 10^4$.
- **Key Observations:**
  - Initializing `result = sum` (the sum of the first window `[0, K - 1]`) rather than `0` guarantees correctness even when all elements in `A` are negative.
  - Sliding `(s, e)` from `(1, K)` while `e < A.length` updates `sum = sum - A[s - 1] + A[e]` in $O(1)$ per step.
  - Note: If $A[i]$ can reach $\pm 10^9$, use `long` for `sum` and `result`.

## Pattern Recognition
- **Why this pattern fits:** Optimizing an aggregate (`max` sum) over all contiguous windows of fixed size `K` is the canonical `Pattern - Fixed-Size Sliding Window` problem.

## Brute Force
### Intuition
Compute the sum of every subarray of length `K` starting at `s` (`0 <= s <= N - K`) and track the maximum.

### Approach
1. Initialize `maxSum = Long.MIN_VALUE`.
2. For `s` from `0` to `N - K`:
   - Sum `A[s .. s + K - 1]` and update `maxSum = Math.max(maxSum, sum)`.
3. Return `(int) maxSum`.

### Java Code
```java
public class Solution {
    public static int maxSumBrute(int[] A, int K) {
        int n = A.length;
        if (n == 0 || K <= 0 || K > n) {
            return 0;
        }

        int maxSum = Integer.MIN_VALUE;
        for (int s = 0; s <= n - K; s++) {
            int sum = 0;
            for (int j = s; j < s + K; j++) {
                sum += A[j];
            }
            maxSum = Math.max(maxSum, sum);
        }
        return maxSum;
    }
}
```

### Dry Run
Input: `A = [2, 1, 5, 1, 3, 2]`, `K = 3`
- `[2, 1, 5] = 8`, `[1, 5, 1] = 7`, `[5, 1, 3] = 9`, `[1, 3, 2] = 6` $\rightarrow$ `9`.

### Complexity
- **Time Complexity:** $O(N \cdot K)$ — TLE for large $N, K$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sum the first `K` elements into `sum` and set `result = sum`. Then slide the window one position right at a time, subtracting `A[s - 1]`, adding `A[e]`, and updating `result = Math.max(result, sum)`.

### Approach
1. Guard invalid input (`A.length == 0 || K <= 0 || K > A.length`) by returning `0`.
2. Accumulate `A[0 .. K - 1]` into `sum` and initialize `result = sum`.
3. Set `s = 1` and `e = K`.
4. While `e < A.length`:
   - `sum = sum - A[s - 1] + A[e];`
   - `result = Math.max(result, sum);`
   - Increment `s` and `e`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static int slidingWindow(int[] A, int K) {
        // An empty array or an invalid window size
        // has no valid subarray.
        if (A.length == 0 || K <= 0 || K > A.length) {
            return 0;
        }

        // Stores the sum of the current window.
        int sum = 0;

        // Step 1: Build the first window
        int i = 0;
        while (i < K) {
            sum += A[i];
            i++;
        }

        // Step 2: Stores the sum of the first window
        int result = sum;

        // Step 3: Slide the window.
        int s = 1;
        int e = K;
        while (e < A.length) {
            sum = sum - A[s - 1] + A[e];

            // Update result
            result = Math.max(result, sum);

            s++;
            e++;
        }

        // Return the maximum window sum.
        return result;
    }
}
```

### Dry Run
Input: `A = [2, 1, 5, 1, 3, 2]`, `K = 3`
| Step | Window `[s, e]` | Calculation | `sum` | `result` |
| :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 2]` | `2 + 1 + 5` | `8` | `8` |
| 1 | `[1, 3]` | `8 - 2 + 1` | `7` | `8` |
| 2 | `[2, 4]` | `7 - 1 + 3` | `9` | `9` |
| 3 | `[3, 5]` | `9 - 5 + 2` | `6` | `9` |

### Complexity
- **Time Complexity:** $O(N)$ — single pass across `A`.
- **Space Complexity:** $O(1)$ — constant extra variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `K > N` or `K <= 0`):** Guard clause returns `0` safely.
- **Boundary Indices (`K = 1`, `K = N`):** `K = 1` finds the maximum single element; `K = N` returns the total array sum.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Initializing `result = sum` (rather than `0`) handles all-negative arrays accurately.

## Key Learnings
- Seed `result = sum` from the first window `[0, K - 1]` so negative subarray sums are never masked by a `0` default.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Subarray with Given Sum and Length]]
- [[Maximum Subarray Easy]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Finding the maximum or minimum sum/average of a contiguous subarray of fixed length `K`.

