---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Assignment
pattern: Variable-Size Sliding Window
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Maximum Subarray Easy

## Problem Statement
Given an integer array `C` of size `A` containing positive integers and a limit `B`, find and return the **maximum contiguous subarray sum** that does not exceed `B` (`sum <= B`). If no valid subarray exists, return `0`.

## Examples
**Example 1:**
- **Input:** `A = 5`, `B = 12`, `C = [2, 1, 3, 4, 5]`
- **Output:** `12`
- **Explanation:** Subarray `[3, 4, 5]` has sum $3 + 4 + 5 = 12 \le 12$, which is the maximum possible valid sum.

**Example 2:**
- **Input:** `A = 3`, `B = 1`, `C = [2, 2, 2]`
- **Output:** `0`
- **Explanation:** Every single element exceeds `B = 1`, so no valid non-empty subarray exists; return `0`.

## Constraints and Observations
- **Constraints:** $1 \le A \le 10^3$, $1 \le B \le 10^9$, $1 \le C[i] \le 10^6$.
- **Key Observations:**
  - Because all elements `C[i]` are **strictly positive** ($C[i] \ge 1$), expanding the window right (`e++`) strictly increases `sum`, and shrinking from the left (`s++`) strictly decreases `sum`.
  - This monotonicity guarantees that a two-pointer variable-size sliding window finds the optimal subarray in $O(N)$ time and $O(1)$ space.
  - Note: If $A$ and $C[i]$ can grow larger in general variants ($A \le 10^5, C[i] \le 10^9$), promote `sum` and `maxSum` to `long` to avoid intermediate overflow when adding `C[e]` before shrinking.

## Pattern Recognition
- **Why this pattern fits:** Maximizing a contiguous subarray sum under an upper-bound constraint (`sum <= B`) on an array of non-negative numbers is the canonical variable-size sliding window (`two pointers`) pattern.

## Brute Force
### Intuition
Check every contiguous subarray `[i, j]` (`0 <= i <= j < A`), compute its sum, and update `maxSum` whenever `sum <= B`.

### Approach
1. Initialize `maxSum = 0`.
2. For `i` from `0` to `A - 1`:
   - Initialize `long sum = 0`.
   - For `j` from `i` to `A - 1`:
     - `sum += C[j];`
     - If `sum <= B`, update `maxSum = Math.max(maxSum, (int) sum)`; else `break` (since `C[j] > 0`).
3. Return `maxSum`.

### Java Code
```java
public class Solution {
    public static int maxSubarrayBrute(int A, int B, int[] C) {
        int maxSum = 0;
        for (int i = 0; i < A; i++) {
            long sum = 0;
            for (int j = i; j < A; j++) {
                sum += C[j];
                if (sum <= B) {
                    maxSum = Math.max(maxSum, (int) sum);
                } else {
                    break;
                }
            }
        }
        return maxSum;
    }
}
```

### Dry Run
Input: `A = 5`, `B = 12`, `C = [2, 1, 3, 4, 5]`
- `i = 0`: `2, 3, 6, 10` (`15 > 12` break) $\rightarrow$ `maxSum = 10`
- `i = 2`: `3, 7, 12` $\rightarrow$ `maxSum = 12`.

### Complexity
- **Time Complexity:** $O(A^2)$ worst case.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Maintain a window `[s, e]` with running `sum`. Expand `e` right by adding `C[e]`; while `sum > B && s <= e`, shrink from the left (`sum -= C[s]; s++;`). Once `sum <= B`, update `maxSum = Math.max(maxSum, sum)`.

### Approach
1. Guard empty input (`A == 0`) by returning `0`.
2. Initialize `sum = 0`, `maxSum = 0`, `s = 0`, `e = 0`.
3. While `e < A`:
   - Add `C[e]` to `sum`.
   - While `sum > B && s <= e`: subtract `C[s]` from `sum` and increment `s`.
   - If `sum <= B`, update `maxSum = Math.max(maxSum, sum)`.
   - Increment `e`.
4. Return `maxSum`.

### Java Code
```java
public class Solution {
    public static int maxSubarray(int A, int B, int[] C) {
        if (A == 0) {
            return 0;
        }

        int sum = 0;
        int maxSum = 0;
        int s = 0;
        int e = 0;

        while (e < A) {
            sum += C[e];

            while (sum > B && s <= e) {
                sum -= C[s];
                s++;
            }

            if (sum <= B) {
                maxSum = Math.max(maxSum, sum);
            }

            e++;
        }

        return maxSum;
    }
}
```

### Dry Run
Input: `A = 5`, `B = 12`, `C = [2, 1, 3, 4, 5]`
| Step | `e` | `C[e]` | Shrink (`sum > 12`) | Valid Window `[s, e]` | `sum` | `maxSum` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | None | `[0, 0]` | `2` | `2` |
| 2 | `1` | `1` | None | `[0, 1]` | `3` | `3` |
| 3 | `2` | `3` | None | `[0, 2]` | `6` | `6` |
| 4 | `3` | `4` | None | `[0, 3]` | `10` | `10` |
| 5 | `4` | `5` | `15 -> 13 (s=1) -> 12 (s=2)` | `[2, 4]` | `12` | `12` |

### Complexity
- **Time Complexity:** $O(A)$ — each pointer `s` and `e` advances at most `A` times.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`A = 0` or `A = 1`):** `A = 0` returns `0`; `A = 1` returns `C[0]` if `C[0] <= B`, else `0`.
- **Boundary Indices (`C[i] > B` for all `i`):** Inner `while` shrinks `s` past `e` (`sum = 0`), leaving `maxSum = 0`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Variable sliding window relies on **non-negative elements**; if negative numbers are present, shrinking from the left is not monotonic and prefix sums + TreeSet/binary search must be used instead.

## Key Learnings
- Variable-size sliding window (`expand e`, `shrink s while invalid`) works in $O(N)$ **only when all elements are non-negative**, guaranteeing monotonic window sums.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Counting Subarrays Easy]]
- [[Good Subarrays Easy]]

## When to Apply This Pattern
- Finding the maximum-sum or longest contiguous subarray with sum `<= B` on an array of non-negative integers.

