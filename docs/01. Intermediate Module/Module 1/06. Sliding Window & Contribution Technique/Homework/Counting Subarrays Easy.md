---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Homework
pattern: Variable-Size Sliding Window
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Counting Subarrays Easy

## Problem Statement
Given an array `A` of $N$ non-negative integers and a non-negative integer `B`, count and return the total number of **contiguous subarrays** whose sum is **strictly less than `B`** (`sum < B`).

## Examples
**Example 1:**
- **Input:** `A = [2, 5, 6]`, `B = 10`
- **Output:** `4`
- **Explanation:** Valid subarrays with sum `< 10` are `[2] (2)`, `[5] (5)`, `[6] (6)`, and `[2, 5] (7)` — total `4`.

**Example 2:**
- **Input:** `A = [1, 11, 2, 3, 15]`, `B = 10`
- **Output:** `4`
- **Explanation:** Valid subarrays with sum `< 10` are `[1] (1)`, `[2] (2)`, `[3] (3)`, and `[2, 3] (5)` — total `4`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 5 \times 10^3$, $1 \le A[i] \le 1000$, $1 \le B \le 10^7$.
- **Key Observations:**
  - Since all elements are non-negative, once `[s, e]` has `sum < B`, **every suffix subarray** ending at `e` (`[s, e]`, `[s + 1, e]`, ..., `[e, e]`) also has sum `< B`.
  - There are exactly `e - s + 1` such subarrays ending at `e`, so we add `(e - s + 1)` to `result` in $O(1)$ per right endpoint `e`.
  - Note: Guard `while (sum >= B && s <= e)` if `B == 0` is ever possible so `s` never overshoots `e + 1`.

## Pattern Recognition
- **Why this pattern fits:** Counting all subarrays with sum strictly less than `B` on non-negative integers uses the variable-size sliding window trick `result += (e - s + 1)` to count all valid subarrays ending at `e` at once.

## Brute Force
### Intuition
Enumerate every subarray `[i, j]` (`0 <= i <= j < N`), maintain its running sum, and increment `count` whenever `sum < B`.

### Approach
1. Initialize `count = 0`.
2. For `i` from `0` to `N - 1`:
   - Initialize `sum = 0`.
   - For `j` from `i` to `N - 1`:
     - `sum += A[j];`
     - If `sum < B`, `count++`; else `break`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int countSubarraysBrute(int[] A, int B) {
        int n = A.length;
        int count = 0;

        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += A[j];
                if (sum < B) {
                    count++;
                } else {
                    break;
                }
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [2, 5, 6]`, `B = 10`
- `i = 0`: `[2] (2 < 10)`, `[2, 5] (7 < 10)`, `[2, 5, 6] (13 >= 10)` $\rightarrow$ `2`
- `i = 1`: `[5] (5 < 10)`, `[5, 6] (11 >= 10)` $\rightarrow$ `1`
- `i = 2`: `[6] (6 < 10)` $\rightarrow$ `1` $\rightarrow$ Total `4`.

### Complexity
- **Time Complexity:** $O(N^2)$ worst case.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Expand `e` right while maintaining the shortest valid window `[s, e]` with `sum < B` (shrinking `s` whenever `sum >= B`). At each step, add `e - s + 1` to `result` to count all valid subarrays ending at index `e`.

### Approach
1. Guard empty input (`A.length == 0`) by returning `0`.
2. Initialize `sum = 0`, `result = 0`, `s = 0`, `e = 0`.
3. While `e < A.length`:
   - Add `A[e]` to `sum`.
   - While `sum >= B`: subtract `A[s]` from `sum` and increment `s`.
   - Add `(e - s + 1)` to `result`.
   - Increment `e`.
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int countSubarrays(int[] A, int B) {
        if (A.length == 0) {
            return 0;
        }

        int sum = 0;
        int result = 0;
        int s = 0;
        int e = 0;

        while (e < A.length) {
            sum += A[e];

            while (sum >= B) {
                sum -= A[s];
                s++;
            }

            result += (e - s + 1);
            e++;
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [2, 5, 6]`, `B = 10`
| Step | `e` | `A[e]` | Shrink (`sum >= 10`) | Valid Window `[s, e]` | Added `(e - s + 1)` | `result` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | None (`sum = 2`) | `[0, 0]` | `1` (`[2]`) | `1` |
| 2 | `1` | `5` | None (`sum = 7`) | `[0, 1]` | `2` (`[2, 5], [5]`) | `3` |
| 3 | `2` | `6` | `13 -> 11 (s=1) -> 6 (s=2)` | `[2, 2]` | `1` (`[6]`) | `4` |

### Complexity
- **Time Complexity:** $O(N)$ — each element enters and leaves the window at most once.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[5]` with `B = 10` adds `1 - 0 = 1`.
- **Boundary Indices (`A[i] >= B`):** Shrinks `s` to `e + 1` (`sum = 0`), adding `e - (e + 1) + 1 = 0` subarrays for that position.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** When all elements are small so every subarray is valid, `result` reaches $\frac{N(N+1)}{2}$ (`1.25 \times 10^7` for $N = 5000$, safely within `int`; use `long` if $N \le 10^5$).

## Key Learnings
- In a valid non-negative window `[s, e]`, the count of valid subarrays **ending at `e`** is always `e - s + 1`—summing this across all `e` counts all valid subarrays in $O(N)$ without double-counting.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Maximum Subarray Easy]]
- [[Good Subarrays Easy]]

## When to Apply This Pattern
- Counting contiguous subarrays with sum `< B` or `<= B` (and `< K` vs `<= K` difference for exact sum `== K`) on non-negative arrays.

