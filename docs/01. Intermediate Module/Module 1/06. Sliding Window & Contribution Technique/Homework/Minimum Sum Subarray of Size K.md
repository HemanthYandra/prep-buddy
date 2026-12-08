---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Homework
pattern: Fixed-Size Sliding Window
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Minimum Sum Subarray of Size K

## Problem Statement
Given an integer array `A` of size $N$ and an integer `K`, find and return the **minimum sum** among all contiguous subarrays of size `K`.

## Examples
**Example 1:**
- **Input:** `A = [3, 1, 4, 1, 5, 9, 2, 6]`, `K = 3`
- **Output:** `6`
- **Explanation:** Subarrays of size `3` have sums `8, 6, 10, 15, 16, 17`; the minimum sum is `6` (`[1, 4, 1]`).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^4 \le A[i] \le 10^4$, $1 \le K \le N$.
- **Key Observations:**
  - Every window has fixed length `K`, so sliding from `[s - 1, e - 1]` to `[s, e]` updates the window sum in $O(1)$ via `sum = sum - A[s - 1] + A[e]`.
  - Seeding `result = sum` from the initial window `[0, K - 1]` ensures positive-only arrays return the true minimum window sum rather than `0`.

## Pattern Recognition
- **Why this pattern fits:** Optimizing an aggregate (`min` sum) over every contiguous window of fixed length `K` maps directly to `Pattern - Fixed-Size Sliding Window`.

## Brute Force
### Intuition
Compute the sum of every contiguous subarray of length `K` starting at `s` (`0 <= s <= N - K`) and track the minimum.

### Approach
1. Initialize `minSum = Integer.MAX_VALUE`.
2. For `s` from `0` to `N - K`:
   - Sum `A[s .. s + K - 1]` and update `minSum = Math.min(minSum, sum)`.
3. Return `minSum`.

### Java Code
```java
public class Solution {
    public static int minSumBrute(int[] A, int K) {
        int n = A.length;
        if (n == 0 || K <= 0 || K > n) {
            return 0;
        }

        int minSum = Integer.MAX_VALUE;
        for (int s = 0; s <= n - K; s++) {
            int sum = 0;
            for (int j = s; j < s + K; j++) {
                sum += A[j];
            }
            minSum = Math.min(minSum, sum);
        }
        return minSum;
    }
}
```

### Dry Run
Input: `A = [3, 1, 4, 1, 5, 9, 2, 6]`, `K = 3`
- `[3, 1, 4] = 8`, `[1, 4, 1] = 6`, `[4, 1, 5] = 10` $\rightarrow$ minimum is `6`.

### Complexity
- **Time Complexity:** $O(N \cdot K)$ — TLE when $N = 10^5$ and $K \approx \frac{N}{2}$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Build the first window `[0, K - 1]` into `sum`, set `result = sum`, then slide `(s, e)` one index right at a time while updating `sum = sum - A[s - 1] + A[e]` and `result = Math.min(result, sum)`.

### Approach
1. Guard invalid input (`A.length == 0 || K <= 0 || K > A.length`) by returning `0`.
2. Sum `A[0 .. K - 1]` into `sum` and set `result = sum`.
3. Set `s = 1` and `e = K`.
4. While `e < A.length`:
   - `sum = sum - A[s - 1] + A[e];`
   - `result = Math.min(result, sum);`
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

        // Step 2: Process the first window
        int result = sum;

        // Step 3: Slide the window.
        int s = 1;
        int e = K;
        while (e < A.length) {
            sum = sum - A[s - 1] + A[e];

            // Update result
            result = Math.min(result, sum);

            s++;
            e++;
        }

        // Return the minimum window sum.
        return result;
    }
}
```

### Dry Run
Input: `A = [3, 1, 4, 1, 5, 9, 2, 6]`, `K = 3`
| Step | Window `[s, e]` | Update | `sum` | `result` |
| :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 2]` | `3 + 1 + 4` | `8` | `8` |
| 1 | `[1, 3]` | `8 - 3 + 1` | `6` | `6` |
| 2 | `[2, 4]` | `6 - 1 + 5` | `10` | `6` |
| 3 | `[3, 5]` | `10 - 4 + 9` | `15` | `6` |
| 4 | `[4, 6]` | `15 - 1 + 2` | `16` | `6` |
| 5 | `[5, 7]` | `16 - 5 + 6` | `17` | `6` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `K <= 0` or `K > N`):** Guard clause returns `0` safely.
- **Boundary Indices (`K = 1`, `K = N`):** `K = 1` returns the global minimum element; `K = N` returns the total array sum.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max absolute window sum is $10^5 \times 10^4 = 10^9$, safely within `int`; initializing `result = sum` handles strictly positive arrays properly.

## Key Learnings
- Always seed `result = sum` from the initial window `[0, K - 1]` so strictly positive arrays do not stay stuck at a default `0` or `MAX_VALUE` mistake.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Max Sum Subarray of Size K]]
- [[Subarray with Least Average]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Finding the minimum or maximum sum across all contiguous windows of fixed size `K`.

