---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Carry Forward (Prefix Min)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Best Time to Buy and Sell Stocks I

## Problem Statement
Given an array `A` where `A[i]` is the price of a stock on day `i`, find and return the **maximum profit** achievable from **at most one transaction** (buying one share on day `i` and selling it on day `j` with `i < j`). If no profit is possible, return `0`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2]`
- **Output:** `1`
- **Explanation:** Buy on day `0` at `1`, sell on day `1` at `2` $\rightarrow$ profit `2 - 1 = 1`.

**Example 2:**
- **Input:** `A = [1, 4, 5, 2, 4]`
- **Output:** `4`
- **Explanation:** Buy on day `0` at `1`, sell on day `2` at `5` $\rightarrow$ profit `5 - 1 = 4`.

## Constraints and Observations
- **Constraints:** $0 \le A.\text{size}() \le 700{,}000$, $1 \le A[i] \le 10^7$.
- **Key Observations:**
  - If we sell on day `i`, the maximum profit achievable on that sell day comes from buying at the **minimum price seen across days `0 .. i - 1`** (`minPrice`).
  - Carrying `minPrice` forward left-to-right computes the best profit in a single $O(N)$ pass and $O(1)$ space.
  - Because $0 \le A.\text{size}()$, an empty array (`A.length == 0`) must return `0` safely.

## Pattern Recognition
- **Why this pattern fits:** Carrying forward the running prefix minimum (`minPrice`) reduces all `(buy, sell)` pairs (`i < j`) from $O(N^2)$ to a single $O(N)$ pass (`Pattern - Carry Forward`).

## Brute Force
### Intuition
Try every pair of days `(i, j)` with `0 <= i < j < N` and track the maximum `A[j] - A[i]`.

### Approach
1. Initialize `maxProfit = 0`.
2. For `i` from `0` to `N - 2`:
   - For `j` from `i + 1` to `N - 1`:
     - `maxProfit = Math.max(maxProfit, A[j] - A[i])`.
3. Return `maxProfit`.

### Java Code
```java
public class Solution {
    public static int maxProfitBrute(final int[] A) {
        int n = A.length;
        int maxProfit = 0;
        for (int i = 0; i < n - 1; i++) {
            for (int j = i + 1; j < n; j++) {
                if (A[j] - A[i] > maxProfit) {
                    maxProfit = A[j] - A[i];
                }
            }
        }
        return maxProfit;
    }
}
```

### Dry Run
Input: `A = [1, 4, 5, 2, 4]`
- Buy at `0 (1)`, sell at `2 (5)` $\rightarrow$ `5 - 1 = 4`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 700{,}000$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Seed `minPrice = A[0]` and `maxProfit = 0`. Scan `i` from `1` to `A.length - 1`: update `minPrice = Math.min(minPrice, A[i])`, compute today's potential profit `A[i] - minPrice`, and update `maxProfit`.

### Approach
1. If `A.length == 0`, return `0`.
2. Initialize `minPrice = A[0]` and `maxProfit = 0`.
3. Loop `i` from `1` to `A.length - 1`:
   - If `A[i] < minPrice`, update `minPrice = A[i]`.
   - Compute `profit = A[i] - minPrice`.
   - If `profit > maxProfit`, update `maxProfit = profit`.
4. Return `maxProfit`.

### Java Code
```java
public class Solution {
    public static int maxProfit(final int[] A) {
        if (A.length == 0) {
            return 0;
        }

        int minPrice = A[0];
        int maxProfit = 0;

        for (int i = 1; i < A.length; i++) {
            if (A[i] < minPrice) {
                minPrice = A[i];
            }

            int profit = A[i] - minPrice;
            if (profit > maxProfit) {
                maxProfit = profit;
            }
        }

        return maxProfit;
    }
}
```

### Dry Run
Input: `A = [1, 4, 5, 2, 4]`
| Step | `i` | `A[i]` | `minPrice` | `profit = A[i] - minPrice` | `maxProfit` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Init | `0` | `1` | `1` | — | `0` |
| 1 | `1` | `4` | `1` | `3` | `3` |
| 2 | `2` | `5` | `1` | `4` | `4` |
| 3 | `3` | `2` | `1` | `1` | `4` |
| 4 | `4` | `4` | `1` | `3` | `4` |

### Complexity
- **Time Complexity:** $O(N)$ — single pass across `A`.
- **Space Complexity:** $O(1)$ — two scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0` immediately; `N = 1` skips the loop and returns `0`.
- **Boundary Indices (`0`, `N - 1`):** Strictly decreasing prices (e.g., `[9, 7, 4, 1]`) yield `profit = 0` at every step and return `0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max price difference is $< 10^7$, safely within `int`; duplicate prices yield `0`.

## Key Learnings
- For any maximum-difference problem `max(A[j] - A[i])` with `i < j`, carry forward the running prefix minimum (`minPrice`).

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Max Sum Contiguous Subarray]]

## When to Apply This Pattern
- Maximizing `A[j] - A[i]` subject to `i < j` (single-transaction stock profit, maximum gain over time).

