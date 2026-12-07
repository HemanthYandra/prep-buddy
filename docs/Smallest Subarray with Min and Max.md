---
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
pattern: Carry Forward
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Smallest Subarray with Min and Max

## Problem Statement
Given an array `A` of $N$ integers, return the length of the smallest contiguous subarray that contains **both** the global minimum element and the global maximum element of the array.

## Examples
- **Input:** `A = [2, 2, 6, 4, 5, 1, 5, 2, 6, 4, 1]`
- **Output:** `3`
- **Explanation:** Global min is `1` and global max is `6`. The shortest subarray containing both is `[6, 4, 1]` from index `8` to `10`, of length $10 - 8 + 1 = 3$.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$.
- **Key Observations:**
  - Any minimal valid subarray has `minVal` at one endpoint and `maxVal` at the other endpoint—extra copies inside only lengthen it.
  - Therefore, the optimal subarray is always formed by an **adjacent occurrence** of `minVal` and `maxVal` in the scan order.
  - Carrying forward the most recent index of `minVal` (`lastMin`) and `maxVal` (`lastMax`) lets us compute the shortest distance in one linear pass.

## Pattern Recognition
- **Why Carry Forward fits:** At index `i`, if `A[i]` is `minVal`, the closest preceding `maxVal` is at `lastMax` (giving length `i - lastMax + 1`), and vice versa.

## Brute Force
### Intuition
Enumerate every subarray `[s, e]`, track the subarray's minimum and maximum, and update the shortest length whenever both match the array's global `minVal` and `maxVal`.

### Approach
1. Find global `minVal` and `maxVal` in one pass.
2. For every start index `s` from `0` to `n - 1`:
   - Maintain running `subMin` and `subMax` as `e` advances from `s` to `n - 1`.
   - When `subMin == minVal && subMax == maxVal`, update `ans = Math.min(ans, e - s + 1)`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static int smallestSubarrayBrute(int[] A) {
        int n = A.length;
        int minVal = Integer.MAX_VALUE;
        int maxVal = Integer.MIN_VALUE;

        for (int x : A) {
            minVal = Math.min(minVal, x);
            maxVal = Math.max(maxVal, x);
        }

        int ans = n;
        for (int s = 0; s < n; s++) {
            int subMin = Integer.MAX_VALUE;
            int subMax = Integer.MIN_VALUE;
            for (int e = s; e < n; e++) {
                subMin = Math.min(subMin, A[e]);
                subMax = Math.max(subMax, A[e]);
                if (subMin == minVal && subMax == maxVal) {
                    ans = Math.min(ans, e - s + 1);
                    break;
                }
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = [1, 3, 2]` (`minVal = 1`, `maxVal = 3`)
- `s = 0, e = 0`: `[1]` (only min)
- `s = 0, e = 1`: `[1, 3]` (has both `1` and `3`, length `2`) $\rightarrow$ `ans = 2`.

### Complexity
- **Time Complexity:** $O(N^2)$ (or $O(N^3)$ if each subarray is re-scanned from scratch).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Find `minVal` and `maxVal` first, then scan once while carrying forward `lastMin` and `lastMax`. Every time we hit `minVal` or `maxVal`, pair it with the latest seen opposite extremum.

### Approach
1. Compute global `minVal` and `maxVal` in one pass.
2. Initialize `lastMin = -1`, `lastMax = -1`, and `ans = Integer.MAX_VALUE`.
3. Loop `i` from `0` to `n - 1`:
   - If `A[i] == minVal`: set `lastMin = i`; if `lastMax != -1`, update `ans = Math.min(ans, i - lastMax + 1)`.
   - If `A[i] == maxVal`: set `lastMax = i`; if `lastMin != -1`, update `ans = Math.min(ans, i - lastMin + 1)`.
4. Return `ans`.

### Java Code
```java
public class Solution {
    public static int smallestSubarrayOptimal(int[] A) {
        int n = A.length;
        int minVal = Integer.MAX_VALUE;
        int maxVal = Integer.MIN_VALUE;

        for (int i = 0; i < n; i++) {
            minVal = Math.min(minVal, A[i]);
            maxVal = Math.max(maxVal, A[i]);
        }

        int lastMin = -1;
        int lastMax = -1;
        int ans = Integer.MAX_VALUE;

        for (int i = 0; i < n; i++) {
            if (A[i] == minVal) {
                lastMin = i;
                if (lastMax != -1) {
                    ans = Math.min(ans, i - lastMax + 1);
                }
            }
            if (A[i] == maxVal) {
                lastMax = i;
                if (lastMin != -1) {
                    ans = Math.min(ans, i - lastMin + 1);
                }
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = [4, 3, 2, 1, 5, 6, 1, 6]` (`minVal = 1`, `maxVal = 6`)
| `i` | `A[i]` | `lastMin` | `lastMax` | `ans` |
| :--- | :--- | :--- | :--- | :--- |
| `0..2` | `4, 3, 2` | `-1` | `-1` | `INT_MAX` |
| `3` | `1` | `3` | `-1` | `INT_MAX` |
| `4` | `5` | `3` | `-1` | `INT_MAX` |
| `5` | `6` | `3` | `5` | `5 - 3 + 1 = 3` |
| `6` | `1` | `6` | `5` | `6 - 5 + 1 = 2` |
| `7` | `6` | `6` | `7` | `7 - 6 + 1 = 2` |

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes over the array.
- **Space Complexity:** $O(1)$ — only integer tracking variables used.

## Edge Cases
- **All elements equal (e.g., `[5, 5, 5]`):** `minVal == maxVal == 5`. Using two independent `if` statements (not `else if`) sets `lastMin = 0`, then immediately matches `lastMax = 0` with `lastMin != -1`, returning `0 - 0 + 1 = 1`.
- **Single-element array (`[7]`):** Returns `1`.

## Key Learnings
- Keeping the two `if` checks independent (`if (A[i] == minVal)` and `if (A[i] == maxVal)`) naturally handles the `minVal == maxVal` edge case without extra branching.

## Related Problems
- [[AG Pairs]]
- [[Leaders in an Array]]

## When to Apply This Pattern
- Whenever you need the closest distance between two target properties/values in a linear sequence.

