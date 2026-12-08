---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Homework
pattern: Kadane's Algorithm (Subarray Tracking)
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Print Subarray of Max Subarray Sum

## Problem Statement
Given an integer array `A` of length $N$, find the contiguous subarray that yields the **maximum possible sum** and return the elements of that subarray in order. If multiple subarrays share the maximum sum, return any one of them.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4, -10]`
- **Output:** `[1, 2, 3, 4]`
- **Explanation:** The contiguous subarray `[1, 2, 3, 4]` achieves the maximum sum of `10`.

**Example 2:**
- **Input:** `A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`
- **Output:** `[4, -1, 2, 1]`
- **Explanation:** The contiguous subarray `[4, -1, 2, 1]` achieves the maximum sum of `6`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^6$, $-1000 \le A[i] \le 1000$.
- **Key Observations:**
  - Standard Kadane's algorithm tracks `curr_max` and `overall_max`. To reconstruct the actual subarray without extra $O(N)$ auxiliary tables, track three indices:
    - `start`: start index of the active candidate subarray (`curr_max`).
    - `bestStart` and `bestEnd`: boundaries of the subarray that achieved `overall_max`.
  - Whenever `curr_max <= 0`, extending the previous prefix hurts the sum, so reset `curr_max = A[i]` and `start = i`.
  - Whenever `curr_max > overall_max`, update `overall_max = curr_max`, `bestStart = start`, and `bestEnd = i`.
  - Max possible sum is $10^6 \times 1000 = 10^9$, which fits cleanly within a 32-bit `int`.

## Pattern Recognition
- **Why this pattern fits:** Extending Kadane's algorithm with window-start tracking (`start`, `bestStart`, `bestEnd`) extracts the optimal contiguous subarray in a single $O(N)$ scan.

## Brute Force
### Intuition
Evaluate the sum of every possible subarray `A[i ... j]` ($0 \le i \le j < N$), track the indices `[bestStart, bestEnd]` giving the maximum sum, and copy `A[bestStart ... bestEnd]`.

### Approach
1. Initialize `overall_max = A[0]`, `bestStart = 0`, `bestEnd = 0`.
2. Loop `i` from `0` to `N - 1`:
   - Initialize `sum = 0`.
   - Loop `j` from `i` to `N - 1`:
     - `sum += A[j]`.
     - If `sum > overall_max`, update `overall_max = sum`, `bestStart = i`, `bestEnd = j`.
3. Copy `A[bestStart ... bestEnd]` into a result array and return it.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(int[] A) {
        int n = A.length;
        int overallMax = A[0];
        int bestStart = 0, bestEnd = 0;

        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += A[j];
                if (sum > overallMax) {
                    overallMax = sum;
                    bestStart = i;
                    bestEnd = j;
                }
            }
        }

        int[] res = new int[bestEnd - bestStart + 1];
        for (int i = bestStart; i <= bestEnd; i++) {
            res[i - bestStart] = A[i];
        }
        return res;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, -10]`
- `i = 0, j = 3`: `sum = 10` $\rightarrow$ `bestStart = 0, bestEnd = 3` $\rightarrow$ `[1, 2, 3, 4]`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^6$.
- **Space Complexity:** $O(K)$ for the output subarray of length $K$ ($O(1)$ auxiliary).

## Optimal
### Intuition
Initialize `curr_max = overall_max = A[0]` and `start = bestStart = bestEnd = 0`. Scan `i` from `1` to `n - 1`: if `curr_max > 0`, add `A[i]`; otherwise start fresh at `i` (`curr_max = A[i]`, `start = i`). Update `overall_max`, `bestStart`, and `bestEnd` whenever `curr_max > overall_max`, then slice `A[bestStart ... bestEnd]`.

### Approach
1. Initialize `curr_max = A[0]`, `overall_max = A[0]`, `start = 0`, `bestStart = 0`, `bestEnd = 0`.
2. Loop `i` from `1` to `n - 1`:
   - If `curr_max > 0`, `curr_max += A[i]`.
   - Else `curr_max = A[i]` and `start = i`.
   - If `curr_max > overall_max`:
     - `overall_max = curr_max;`
     - `bestStart = start;`
     - `bestEnd = i;`
3. Allocate `int[] result = new int[bestEnd - bestStart + 1]`, copy `A[bestStart ... bestEnd]`, and return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A) {
        int n = A.length;

        int curr_max = A[0];
        int overall_max = A[0];

        int start = 0;
        int bestStart = 0;
        int bestEnd = 0;

        for (int i = 1; i < n; i++) {
            if (curr_max > 0) {
                curr_max += A[i];
            } else {
                curr_max = A[i];
                start = i;
            }

            if (curr_max > overall_max) {
                overall_max = curr_max;
                bestStart = start;
                bestEnd = i;
            }
        }

        int[] result = new int[bestEnd - bestStart + 1];

        int j = 0;
        for (int i = bestStart; i <= bestEnd; i++) {
            result[j] = A[i];
            j++;
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`
| `i` | `A[i]` | `curr_max` | `start` | `overall_max` | `[bestStart, bestEnd]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `-2` | `-2` | `0` | `-2` | `[0, 0]` |
| `1` | `1` | `1` (reset) | `1` | `1` | `[1, 1]` |
| `2` | `-3` | `-2` | `1` | `1` | `[1, 1]` |
| `3` | `4` | `4` (reset) | `3` | `4` | `[3, 3]` |
| `4` | `-1` | `3` | `3` | `4` | `[3, 3]` |
| `5` | `2` | `5` | `3` | `5` | `[3, 5]` |
| `6` | `1` | `6` | `3` | `6` | `[3, 6]` |
| `7` | `-5` | `1` | `3` | `6` | `[3, 6]` |
| `8` | `4` | `5` | `3` | `6` | `[3, 6]` |

Result: `A[3..6]` = `[4, -1, 2, 1]`.

### Complexity
- **Time Complexity:** $O(N)$ — one pass for Kadane's algorithm plus one pass to copy the subarray.
- **Space Complexity:** $O(K)$ — where $K = \text{bestEnd} - \text{bestStart} + 1$ is the output length ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `[-7]` skips the loop and returns `[-7]`.
- **Boundary Indices (`0`, `N - 1`):** Subarrays starting at `0` or ending at `N - 1` are captured accurately.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-negative array `[-5, -2, -9]` resets `curr_max` at every element and returns the single least-negative element `[-2]`; all-zero array `[0, 0, 0]` returns `[0]`.

## Key Learnings
- Seeding `curr_max = overall_max = A[0]` and resetting when `curr_max <= 0` handles all-negative arrays seamlessly while tracking exact subarray boundaries `[bestStart, bestEnd]`.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Flip]]
- [[Max Sum Contiguous Subarray]]

## When to Apply This Pattern
- Extracting the actual contiguous subarray (not just the scalar sum) that maximizes subarray sum in $O(N)$ time.

