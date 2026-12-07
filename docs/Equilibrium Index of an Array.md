---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Prefix Sum (Running Left/Right Sum)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Equilibrium Index of an Array

## Problem Statement
Given an integer array `A` of size $N$, find and return the smallest **equilibrium index** of `A`—an index `i` such that the sum of elements at lower indices (`0 .. i - 1`) equals the sum of elements at higher indices (`i + 1 .. N - 1`). If no such index exists, return `-1`.

## Examples
**Example 1:**
- **Input:** `A = [-7, 1, 5, 2, -4, 3, 0]`
- **Output:** `3`
- **Explanation:** Left sum of index `3` is `-7 + 1 + 5 = -1`; right sum is `-4 + 3 + 0 = -1`.

**Example 2:**
- **Input:** `A = [1, 2, 3]`
- **Output:** `-1`
- **Explanation:** No index has equal left and right sums.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$.
- **Key Observations:**
  - At any index `i`, $\text{leftSum} + A[i] + \text{rightSum} = \text{totalSum}$, so $\text{rightSum} = \text{totalSum} - \text{leftSum} - A[i]$.
  - Computing `totalSum` in one pass and maintaining a running `leftSum` in a second pass achieves $O(N)$ time and $O(1)$ space without allocating a prefix-sum array.
  - Because $N \le 10^5$ and $|A[i]| \le 10^5$, `totalSum` can reach $\pm 10^{10}$, so `long` is used for `totalSum`, `leftSum`, and `rightSum`.

## Pattern Recognition
- **Why this pattern fits:** Partitioning an array at index `i` into prefix (`0 .. i - 1`) and suffix (`i + 1 .. N - 1`) sums using total sum minus running prefix sum is a classic $O(1)$-space prefix-sum optimization.

## Brute Force
### Intuition
For each index `i` from `0` to `N - 1`, sum all elements strictly to the left of `i` and all elements strictly to the right of `i`, returning `i` on the first match.

### Approach
1. For `i` from `0` to `N - 1`:
   - Compute `leftSum` over `0 .. i - 1` and `rightSum` over `i + 1 .. N - 1`.
   - If `leftSum == rightSum`, return `i`.
2. Return `-1`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        for (int i = 0; i < n; i++) {
            long leftSum = 0;
            for (int j = 0; j < i; j++) {
                leftSum += A[j];
            }
            long rightSum = 0;
            for (int j = i + 1; j < n; j++) {
                rightSum += A[j];
            }
            if (leftSum == rightSum) {
                return i;
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `A = [-7, 1, 5, 2, -4, 3, 0]`
- `i = 0`: `left = 0`, `right = 7`
- `i = 3`: `left = -1`, `right = -1` $\rightarrow$ return `3`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Calculate `totalSum` in a first pass, then scan left-to-right maintaining `leftSum`. At index `i`, derive `rightSum = totalSum - leftSum - A[i]` and return `i` immediately when `leftSum == rightSum`.

### Approach
1. Compute `long totalSum = 0` by summing all elements of `A`.
2. Initialize `long leftSum = 0`.
3. Loop `i` from `0` to `A.length - 1`:
   - Compute `long rightSum = totalSum - leftSum - A[i]`.
   - If `leftSum == rightSum`, return `i`.
   - Add `A[i]` to `leftSum`.
4. Return `-1`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        long totalSum = 0;
        for (int i = 0; i < A.length; i++) {
            totalSum = totalSum + A[i];
        }

        long leftSum = 0;
        for (int i = 0; i < A.length; i++) {
            long rightSum = totalSum - leftSum - A[i];
            if (leftSum == rightSum)
                return i;
            leftSum = leftSum + A[i];
        }

        return -1;
    }
}
```

### Dry Run
Input: `A = [-7, 1, 5, 2, -4, 3, 0]` (`totalSum = 0`)
| Step | `i` | `A[i]` | `leftSum` | `rightSum = 0 - leftSum - A[i]` | Match? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `-7` | `0` | `7` | No |
| 2 | `1` | `1` | `-7` | `6` | No |
| 3 | `2` | `5` | `-6` | `1` | No |
| 4 | `3` | `2` | `-1` | `-1` | Yes $\rightarrow$ return `3` |

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes over `A`.
- **Space Complexity:** $O(1)$ — scalar `long` accumulators.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `leftSum = 0`, `rightSum = A[0] - 0 - A[0] = 0` $\rightarrow$ returns `0`.
- **Boundary Indices (`0`, `N - 1`):** Index `0` has `leftSum = 0`; index `N - 1` has `rightSum = 0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `long` prevents overflow on `totalSum`; multiple equilibrium indices (e.g., `[0, 0, 0]`) naturally return the smallest index (`0`).

## Key Learnings
- Whenever a single-pass pivot condition needs both prefix and suffix sums, compute `totalSum` first and derive `rightSum = totalSum - leftSum - A[i]` in $O(1)$ space.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Equilibrium Index]]
- [[Special Index]]

## When to Apply This Pattern
- Pivot-index problems comparing left-subarray and right-subarray sums.