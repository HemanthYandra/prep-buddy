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

# Average of Every Subarray of Size K

## Problem Statement
Given an integer array `A` of size $N$ and an integer `K`, compute the **average** of every contiguous subarray of size `K` and return the averages as a `double[]` array.

## Examples
**Example 1:**
- **Input:** `A = [1, 3, 2, 6, 4]`, `K = 2`
- **Output:** `[2.0, 2.5, 4.0, 5.0]`
- **Explanation:** Windows of size `2` are `[1, 3]` (`2.0`), `[3, 2]` (`2.5`), `[2, 6]` (`4.0`), and `[6, 4]` (`5.0`).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^4 \le A[i] \le 10^4$, $1 \le K \le N$.
- **Key Observations:**
  - An array of length $N$ has exactly $N - K + 1$ contiguous subarrays of size `K`, indexed by their starting position `s` (`0 <= s <= N - K`).
  - Maintaining `sum` as a `double` avoids integer division truncation (`sum / K` performs floating-point division directly) and prevents 32-bit `int` overflow.

## Pattern Recognition
- **Why this pattern fits:** Computing a sliding metric (`sum / K`) for every window of fixed size `K` is a direct `Pattern - Fixed-Size Sliding Window` application.

## Brute Force
### Intuition
For each starting index `s` from `0` to `N - K`, sum `A[s .. s + K - 1]` and store `sum / K` in `result[s]`.

### Approach
1. Allocate `double[] result = new double[N - K + 1]`.
2. For `s` from `0` to `N - K`:
   - Sum `A[s .. s + K - 1]` into `double sum` and set `result[s] = sum / K`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static double[] averageBrute(int[] A, int K) {
        int n = A.length;
        if (n == 0 || K <= 0 || K > n) {
            return new double[0];
        }

        double[] result = new double[n - K + 1];
        for (int s = 0; s <= n - K; s++) {
            double sum = 0.0;
            for (int j = s; j < s + K; j++) {
                sum += A[j];
            }
            result[s] = sum / K;
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [1, 3, 2, 6, 4]`, `K = 2`
- `s = 0`: `(1 + 3) / 2.0 = 2.0`
- `s = 1`: `(3 + 2) / 2.0 = 2.5`
- `s = 2`: `(2 + 6) / 2.0 = 4.0`
- `s = 3`: `(6 + 4) / 2.0 = 5.0`

### Complexity
- **Time Complexity:** $O(N \cdot K)$ — TLE for large $N, K$.
- **Space Complexity:** $O(N - K + 1)$ for output ($O(1)$ auxiliary).

## Optimal
### Intuition
Compute the first window's sum into `double sum`, store `result[0] = sum / K`, and slide `(s, e)` right one step at a time while storing `result[s] = sum / K`.

### Approach
1. Guard invalid input (`A.length == 0 || K <= 0 || K > A.length`) by returning `new double[0]`.
2. Allocate `double[] result = new double[n - K + 1]`.
3. Accumulate `A[0 .. K - 1]` into `double sum` and set `result[0] = sum / K`.
4. Set `s = 1` and `e = K`.
5. While `e < n`:
   - `sum = sum - A[s - 1] + A[e];`
   - `result[s] = sum / K;`
   - Increment `s` and `e`.
6. Return `result`.

### Java Code
```java
public class Solution {
    public static double[] slidingWindow(int[] A, int K) {
        // An empty array or an invalid window size
        // has no valid subarrays.
        if (A.length == 0 || K <= 0 || K > A.length) {
            return new double[0];
        }

        int n = A.length;

        // Number of possible subarrays of size K.
        int totalWindows = n - K + 1;
        double[] result = new double[totalWindows];

        double sum = 0.0;

        // Step 1: Build the first window.
        int i = 0;
        while (i < K) {
            sum += A[i];
            i++;
        }

        // Step 2: Store the average of the first window.
        result[0] = sum / K;

        // Step 3: Slide the window.
        int s = 1;
        int e = K;
        while (e < n) {
            sum = sum - A[s - 1] + A[e];

            // Update result
            result[s] = sum / K;

            s++;
            e++;
        }

        // Return all window averages.
        return result;
    }
}
```

### Dry Run
Input: `A = [1, 3, 2, 6, 4]`, `K = 2` (`totalWindows = 4`)
| Step | Window `[s, e]` | `sum` | `result[s] = sum / 2` |
| :--- | :--- | :--- | :--- |
| Init | `[0, 1]` | `4.0` | `result[0] = 2.0` |
| 1 | `[1, 2]` | `5.0` | `result[1] = 2.5` |
| 2 | `[2, 3]` | `8.0` | `result[2] = 4.0` |
| 3 | `[3, 4]` | `10.0` | `result[3] = 5.0` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear scan.
- **Space Complexity:** $O(N - K + 1)$ — for the returned `double[]` array ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `K <= 0` or `K > N`):** Returns `new double[0]` safely.
- **Boundary Indices (`K = 1`, `K = N`):** `K = 1` returns each element cast to `double`; `K = N` returns a 1-element array with the overall mean.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Keeping `sum` as `double` avoids integer division truncation (`5 / 2 = 2`) and handles negative values accurately.

## Key Learnings
- There are always `N - K + 1` windows of length `K` in an array of size `N`, and storing `sum` as `double` ensures `sum / K` preserves decimal precision.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Subarray with Least Average]]
- [[SuperStream Engineers]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Moving averages or per-window statistics across all contiguous subarrays of size `K`.

