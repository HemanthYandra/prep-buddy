---
module: Intermediate Module 2
topic: Contest 1
pattern: Fixed-Size Sliding Window
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# SuperStream Engineers

## Problem Statement
Given an integer array `A` of size $N$ representing acknowledgment times (in milliseconds) for consecutive packets, and two integers `B` and `C`, determine whether there exists a contiguous subarray of length `B` whose average acknowledgment time ($\lfloor \text{sum} / B \rfloor$) is less than or equal to `C`. Return `1` if such a subarray exists, otherwise return `0`.

## Examples
- **Input:** `A = [30, 25, 40, 35, 20, 45, 55, 22, 18, 15]`, `B = 3`, `C = 30`
- **Output:** `1`
- **Explanation:** The last window `[22, 18, 15]` has sum `55` and average $\lfloor 55 / 3 \rfloor = 18 \le 30$.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^9$, $1 \le B \le N$, $1 \le C \le 10^9$.
- **Key Observations:**
  - For non-negative integers `sum` and positive `B`, $\lfloor \text{sum} / B \rfloor \le C \iff \text{sum} \le B \times C$ (or `sum / B <= C` using integer division on `long sum`).
  - **Critical Overflow Observation:** With $B = 10^5$ and $A[i] = 10^9$, `sum` can reach **$10^{14}$**, and `B * C` can also reach **$10^{14}$**—both exceed `Integer.MAX_VALUE` ($\approx 2.14 \times 10^9$). Using `int sum` or `B * C` without `(long)` causes silent overflow on large test cases!

## Pattern Recognition
- **Why Fixed-Size Sliding Window fits:** We are checking a condition across all contiguous subarrays of fixed size `B` (`N - B + 1` windows), updating `sum` in $O(1)$ per step.

## Brute Force
### Intuition
For every valid starting index `i` (`0 .. N - B`), sum the next `B` elements in an inner loop and check if `sum / B <= C`.

### Approach
1. For `i` from `0` to `n - B`:
   - Sum `A[j]` for `j` from `i` to `i + B - 1` into `long sum`.
   - If `sum / B <= C`, return `1`.
2. Return `0`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A, int B, int C) {
        int n = A.length;
        long threshold = (long) B * C;

        for (int i = 0; i <= n - B; i++) {
            long sum = 0;
            for (int j = i; j < i + B; j++) {
                sum += A[j];
            }
            if (sum <= threshold) {
                return 1;
            }
        }
        return 0;
    }
}
```

### Dry Run
Input: `A = [30, 25, 40, 20]`, `B = 2`, `C = 28` (`threshold = 56`)
- `i = 0`: `30 + 25 = 55 <= 56` $\rightarrow$ returns `1`.

### Complexity
- **Time Complexity:** $O(N \cdot B)$ (TLE when $N = 10^5, B = 5 \times 10^4$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Compute the `long` sum of the first window `[0 .. B - 1]`. Check `sum <= (long) B * C`, then slide the window one position at a time (`sum = sum - A[s - 1] + A[e]`), checking the threshold at each step.

### Approach
1. Compute `long threshold = (long) B * C` and `long sum = 0`.
2. Sum the first `B` elements (`0` to `B - 1`); if `sum <= threshold`, return `1`.
3. Set `s = 1`, `e = B`.
4. While `e < n`:
   - `sum = sum - A[s - 1] + A[e];`
   - If `sum <= threshold`, return `1`.
   - `s++`, `e++`.
5. Return `0`.

### Java Code
```java
public class Solution {
    public static int solveOptimal(int[] A, int B, int C) {
        int n = A.length;
        long threshold = (long) B * C;
        long sum = 0;

        for (int i = 0; i < B; i++) {
            sum += A[i];
        }
        if (sum <= threshold) {
            return 1;
        }

        int s = 1;
        int e = B;
        while (e < n) {
            sum = sum - A[s - 1] + A[e];
            if (sum <= threshold) {
                return 1;
            }
            s++;
            e++;
        }
        return 0;
    }
}
```

### Dry Run
Input: `A = [30, 25, 40, 35, 20, 45, 55, 22, 18, 15]`, `B = 3`, `C = 30` (`threshold = 90`)
| Window `[s..e]` | Elements | `sum` | `sum <= 90`? |
| :--- | :--- | :--- | :--- |
| `[0..2]` | `30, 25, 40` | `95` | No |
| `[1..3]` | `25, 40, 35` | `100` | No |
| `[2..4]` | `40, 35, 20` | `95` | No |
| `[3..5]` | `35, 20, 45` | `100` | No |
| `[4..6]` | `20, 45, 55` | `120` | No |
| `[5..7]` | `45, 55, 22` | `122` | No |
| `[6..8]` | `55, 22, 18` | `95` | No |
| `[7..9]` | `22, 18, 15` | `55` | **Yes $\rightarrow$ return `1`** |

### Complexity
- **Time Complexity:** $O(N)$ — single pass across all elements.
- **Space Complexity:** $O(1)$.

## Edge Cases
- **Large constraint overflow (`N = B = 10^5, A[i] = 10^9`):** `long sum` and `(long) B * C` prevent 32-bit `int` overflow (the exact reason a correct-looking solution fails on huge test cases).
- **`B == 1` or `B == N`:** Checked cleanly by the initial window loop.

## Key Learnings
- Always multiply `B * C` with `(long) B * C` when checking sliding-window average thresholds, and keep the window `sum` in a `long`.

## Related Problems
- [[Max Subarray Sum of Length K]]

## When to Apply This Pattern
- Checking any threshold or target condition across fixed-length contiguous windows in $O(N)$ time and $O(1)$ space.

