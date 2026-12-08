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

# Subarray with Least Average

## Problem Statement
Given an integer array `A` of size $N$ and an integer `B`, find the contiguous subarray of size `B` that has the **least average**, and return the **0-based starting index** of that subarray.

## Examples
**Example 1:**
- **Input:** `A = [3, 7, 90, 20, 10, 50, 40]`, `B = 3`
- **Output:** `3`
- **Explanation:** Window `[20, 10, 50]` starting at index `3` has sum `80` (average `26.67`), which is smaller than every other length-`3` window (`100, 117, 120, 80, 100`).

**Example 2:**
- **Input:** `A = [3, 7, 5, 20, -10, 0, 12]`, `B = 2`
- **Output:** `4`
- **Explanation:** Window `[-10, 0]` starting at index `4` has sum `-10` (average `-5.0`), the minimum among all windows of size `2`.

## Constraints and Observations
- **Constraints:** $1 \le B \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$.
- **Key Observations:**
  - Since every candidate subarray has the **exact same length `B`**, minimizing `sum / B` is mathematically identical to **minimizing `sum`**. Comparing integer/long window sums avoids floating-point division altogether.
  - Because $N \le 10^5$ and $|A[i]| \le 10^5$, `sum` can reach $\pm 10^{10}$, so using `long` for `sum` and `minSum` prevents 32-bit `int` overflow.
  - Using strict inequality (`sum < minSum`) preserves the smallest starting index in case of ties.

## Pattern Recognition
- **Why this pattern fits:** Minimizing the sum/average across all contiguous subarrays of fixed size `B` and tracking the winning window's start index `s` maps directly to `Pattern - Fixed-Size Sliding Window`.

## Brute Force
### Intuition
Compute the sum of every subarray of size `B` starting at `s` (`0 <= s <= N - B`) and record the starting index with the smallest sum.

### Approach
1. Initialize `minSum = Long.MAX_VALUE` and `minIdx = 0`.
2. For `s` from `0` to `N - B`:
   - Sum `A[s .. s + B - 1]` into `long sum`.
   - If `sum < minSum`, update `minSum = sum` and `minIdx = s`.
3. Return `minIdx`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A, int B) {
        int n = A.length;
        if (n == 0 || B <= 0 || B > n) {
            return -1;
        }

        long minSum = Long.MAX_VALUE;
        int minIdx = 0;

        for (int s = 0; s <= n - B; s++) {
            long sum = 0;
            for (int j = s; j < s + B; j++) {
                sum += A[j];
            }
            if (sum < minSum) {
                minSum = sum;
                minIdx = s;
            }
        }
        return minIdx;
    }
}
```

### Dry Run
Input: `A = [3, 7, 90, 20, 10, 50, 40]`, `B = 3`
- Sums: `100 (s=0)`, `117 (s=1)`, `120 (s=2)`, `80 (s=3)`, `100 (s=4)` $\rightarrow$ `minIdx = 3`.

### Complexity
- **Time Complexity:** $O(N \cdot B)$ — TLE for large $N, B$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sum the first `B` elements into `long sum`, initialize `minSum = sum` and `minIdx = 0`, then slide `(s, e)` across the array updating `sum = sum - A[s - 1] + A[e]` and recording `minIdx = s` whenever `sum < minSum`.

### Approach
1. Guard invalid input (`A.length == 0 || B <= 0 || B > A.length`) by returning `-1`.
2. Accumulate `A[0 .. B - 1]` into `long sum`, and set `minSum = sum`, `minIdx = 0`.
3. Set `s = 1` and `e = B`.
4. While `e < A.length`:
   - `sum = sum - A[s - 1] + A[e];`
   - If `sum < minSum`: set `minSum = sum` and `minIdx = s`.
   - Increment `s` and `e`.
5. Return `minIdx`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A, int B) {
        // An empty array or an invalid window size
        // cannot form a valid subarray.
        if (A.length == 0 || B <= 0 || B > A.length) {
            return -1;
        }

        // Stores the sum of the current window.
        long sum = 0;

        // Step 1: Build the first window.
        int i = 0;
        while (i < B) {
            sum += A[i];
            i++;
        }

        // Step 2: Initialize the minimum sum
        // and its starting index.
        long minSum = sum;
        int minIdx = 0;

        // Step 3: Slide the window one element
        // at a time and update the minimum sum.
        int s = 1;
        int e = B;
        while (e < A.length) {
            sum = sum - A[s - 1] + A[e];

            if (sum < minSum) {
                minSum = sum;
                minIdx = s;
            }

            s++;
            e++;
        }

        return minIdx;
    }
}
```

### Dry Run
Input: `A = [3, 7, 90, 20, 10, 50, 40]`, `B = 3`
| Step | Window `[s, e]` | Update | `sum` | `minSum` | `minIdx` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 2]` | `3 + 7 + 90` | `100` | `100` | `0` |
| 1 | `[1, 3]` | `100 - 3 + 20` | `117` | `100` | `0` |
| 2 | `[2, 4]` | `117 - 7 + 10` | `120` | `100` | `0` |
| 3 | `[3, 5]` | `120 - 90 + 50` | `80` | `80` | `3` |
| 4 | `[4, 6]` | `80 - 20 + 40` | `100` | `80` | `3` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `B <= 0` or `B > N`):** Returns `-1` safely.
- **Boundary Indices (`B = 1`, `B = N`):** `B = 1` returns the index of the smallest element; `B = N` returns `0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `long` prevents overflow up to $10^{10}$; strict `<` (`sum < minSum`) keeps the earliest index when all elements or windows tie.

## Key Learnings
- For fixed-length subarrays of size `B`, comparing window sums is equivalent to comparing window averages without floating-point division or precision issues.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Minimum Sum Subarray of Size K]]
- [[Average of Every Subarray of Size K]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Finding the starting index of a fixed-size window with the minimum (or maximum) average or sum.

