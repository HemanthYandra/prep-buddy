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

# Subarray with Given Sum and Length

## Problem Statement
Given an integer array `A` of size $N$, an integer `B` (window length), and an integer `C` (target sum), return `1` if there exists a contiguous subarray of length `B` whose elements sum to `C`, otherwise return `0`.

## Examples
**Example 1:**
- **Input:** `A = [4, 3, 2, 6, 1]`, `B = 3`, `C = 11`
- **Output:** `1`
- **Explanation:** The subarray `[3, 2, 6]` has length `3` and sum $3 + 2 + 6 = 11$.

**Example 2:**
- **Input:** `A = [4, 2, 2, 5, 1]`, `B = 4`, `C = 6`
- **Output:** `0`
- **Explanation:** No contiguous subarray of length `4` sums to `6`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^4$, $1 \le B \le N$, $1 \le C \le 10^9$.
- **Key Observations:**
  - Every candidate subarray has a **fixed length `B`**, so there are $N - B + 1$ windows (`[0, B - 1]`, `[1, B]`, ..., `[N - B, N - 1]`).
  - Moving from window `[s - 1, e - 1]` to `[s, e]` drops `A[s - 1]` and adds `A[e]`, updating `sum` in $O(1)$ time instead of re-summing `B` elements ($O(N \cdot B)$).
  - Note: If $A[i]$ can ever reach $10^9$, declare `long sum = 0` to prevent 32-bit `int` overflow across large windows.

## Pattern Recognition
- **Why this pattern fits:** Checking a sum condition across all contiguous subarrays of fixed length `B` maps directly to `Pattern - Fixed-Size Sliding Window`.

## Brute Force
### Intuition
For every starting index `s` from `0` to `N - B`, sum the `B` elements `A[s .. s + B - 1]` and check if the sum equals `C`.

### Approach
1. Loop `s` from `0` to `N - B`:
   - Initialize `long sum = 0`.
   - Loop `j` from `s` to `s + B - 1`: `sum += A[j]`.
   - If `sum == C`, return `1`.
2. Return `0`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A, int B, int C) {
        int n = A.length;
        if (n == 0 || B <= 0 || B > n) {
            return 0;
        }

        for (int s = 0; s <= n - B; s++) {
            long sum = 0;
            for (int j = s; j < s + B; j++) {
                sum += A[j];
            }
            if (sum == C) {
                return 1;
            }
        }
        return 0;
    }
}
```

### Dry Run
Input: `A = [4, 3, 2, 6, 1]`, `B = 3`, `C = 11`
- `s = 0`: `4 + 3 + 2 = 9 != 11`
- `s = 1`: `3 + 2 + 6 = 11 == 11` $\rightarrow$ return `1`.

### Complexity
- **Time Complexity:** $O(N \cdot B)$ — TLE when $N = 10^5$ and $B \approx \frac{N}{2}$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Compute the sum of the initial window `[0, B - 1]`. If it equals `C`, return `1`. Otherwise slide `(s, e)` one step at a time (`s = 1, e = B` up to `e < A.length`), updating `sum = sum - A[s - 1] + A[e]` and checking `sum == C`.

### Approach
1. Guard invalid input (`A.length == 0 || B <= 0 || B > A.length`) by returning `0`.
2. Accumulate the first window `[0, B - 1]` into `sum`; if `sum == C`, return `1`.
3. Initialize `s = 1` and `e = B`.
4. While `e < A.length`:
   - `sum = sum - A[s - 1] + A[e];`
   - If `sum == C`, return `1`.
   - Increment `s` and `e`.
5. Return `0`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A, int B, int C) {
        // An empty array or an invalid window size
        // cannot contain a valid subarray.
        if (A.length == 0 || B <= 0 || B > A.length) {
            return 0;
        }

        // Stores the sum of the current window.
        int sum = 0;

        // Step 1: Build the first window
        int i = 0;
        while (i < B) {
            sum += A[i];
            i++;
        }

        // Step 2: Check the first window.
        if (sum == C) {
            return 1;
        }

        // Step 3: Slide the window.
        int s = 1;
        int e = B;
        while (e < A.length) {
            sum = sum - A[s - 1] + A[e];

            // Check the current window.
            if (sum == C) {
                return 1;
            }

            s++;
            e++;
        }

        // No valid subarray found.
        return 0;
    }
}
```

### Dry Run
Input: `A = [4, 3, 2, 6, 1]`, `B = 3`, `C = 11`
| Step | Window `[s, e]` | Update | `sum` | `sum == 11`? |
| :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 2]` | `4 + 3 + 2` | `9` | No |
| 1 | `[1, 3]` | `9 - A[0](4) + A[3](6)` | `11` | Yes $\rightarrow$ return `1` |

### Complexity
- **Time Complexity:** $O(N)$ — each element enters and leaves the window at most once.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `B > N` or `B <= 0`):** Guard clause returns `0` immediately without out-of-bounds access.
- **Boundary Indices (`B = 1`, `B = N`):** When `B == N`, Step 2 checks the entire array and the `while (e < A.length)` loop skips cleanly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative values work seamlessly; promote `sum` to `long` if element magnitudes can exceed $10^5$.

## Key Learnings
- Always check the initial window `[0, B - 1]` **before** entering the slide loop so a match at index `0` is never skipped.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Max Sum Subarray of Size K]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Searching for a target sum, average, or count across all contiguous subarrays of fixed length `B`.

