---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Assignment
pattern: Contribution Technique
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Sum of All Subarrays

## Problem Statement
Given an integer array `A` of length $N$, find and return the **sum of the sums of all possible contiguous subarrays** of `A`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3]`
- **Output:** `20`
- **Explanation:** Subarrays are `[1] (1)`, `[2] (2)`, `[3] (3)`, `[1, 2] (3)`, `[2, 3] (5)`, `[1, 2, 3] (6)` $\rightarrow$ $1 + 2 + 3 + 3 + 5 + 6 = 20$.
  - Using Contribution Technique: $1 \cdot (1 \times 3) + 2 \cdot (2 \times 2) + 3 \cdot (3 \times 1) = 3 + 8 + 9 = 20$.

**Example 2:**
- **Input:** `A = [2, 1, 3]`
- **Output:** `19`
- **Explanation:** $2 \cdot (1 \times 3) + 1 \cdot (2 \times 2) + 3 \cdot (3 \times 1) = 6 + 4 + 9 = 19$.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^4$.
- **Key Observations:**
  - Instead of summing over all $\frac{N(N + 1)}{2}$ subarrays ($O(N^2)$ or $O(N^3)$), count **how many subarrays include `A[i]`**:
    - Valid start indices `s` satisfy $0 \le s \le i$ $\rightarrow$ $(i + 1)$ choices.
    - Valid end indices `e` satisfy $i \le e \le N - 1$ $\rightarrow$ $(N - i)$ choices.
  - Therefore, `A[i]` appears in $(i + 1) \times (N - i)$ subarrays, contributing `A[i] * (i + 1) * (N - i)` to the grand total.
  - **Overflow Watch:** For $N = 10^5$, `(i + 1) * (n - i)` reaches $2.5 \times 10^9$, which overflows 32-bit `int` *before* multiplying by `A[i]` if `(i + 1)` is not cast to `long` first (`(long) A[i] * (i + 1) * (n - i)`).

## Pattern Recognition
- **Why this pattern fits:** Inverting the summation order from "sum each subarray" to "sum each element's contribution across all subarrays containing it" drops complexity from $O(N^2)$ to $O(N)$ (`Pattern - Contribution Technique`).

## Brute Force
### Intuition
Generate every subarray `[s, e]` (`0 <= s <= e < N`), compute its sum, and add it to `total`.

### Approach
1. Initialize `long total = 0`.
2. For `s` from `0` to `N - 1`:
   - Initialize `long subSum = 0`.
   - For `e` from `s` to `N - 1`:
     - `subSum += A[e];`
     - `total += subSum;`
3. Return `total`.

### Java Code
```java
public class Solution {
    public static long solveBrute(int[] A) {
        int n = A.length;
        long total = 0;

        for (int s = 0; s < n; s++) {
            long subSum = 0;
            for (int e = s; e < n; e++) {
                subSum += A[e];
                total += subSum;
            }
        }
        return total;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3]`
- `s = 0`: `1 + 3 + 6 = 10`
- `s = 1`: `2 + 5 = 7`
- `s = 2`: `3` $\rightarrow$ `10 + 7 + 3 = 20`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
For each index `i` from `0` to `n - 1`, multiply `A[i]` by the number of subarrays containing `i`, which is `(i + 1) * (n - i)`, and accumulate into `long sum`.

### Approach
1. Let `n = A.length` and initialize `long sum = 0`.
2. Loop `i` from `0` to `n - 1`:
   - Compute `long contribution = (long) A[i] * (i + 1) * (n - i);`
   - Add `contribution` to `sum`.
3. Return `sum`.

### Java Code
```java
public class Solution {
    public static long solve(int[] A) {
        int n = A.length;
        long sum = 0;
        for (int i = 0; i < n; i++) {
            long contribution = (long) A[i] * (i + 1) * (n - i);
            sum += contribution;
        }
        return sum;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3]` ($n = 3$)
| Step | `i` | `A[i]` | Starts `(i + 1)` | Ends `(n - i)` | `contribution` | `sum` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `1` | `1` | `3` | `1 * 1 * 3 = 3` | `3` |
| 2 | `1` | `2` | `2` | `2` | `2 * 2 * 2 = 8` | `11` |
| 3 | `2` | `3` | `3` | `1` | `3 * 3 * 1 = 9` | `20` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass.
- **Space Complexity:** $O(1)$ — constant extra variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[7]` returns `7 * 1 * 1 = 7`.
- **Boundary Indices (`0`, `N - 1`):** Endpoints appear in $1 \times N = N$ subarrays each.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Avoid parenthesizing `((i + 1) * (n - i))` before widening to `long`, because for $N = 10^5$ and $i = 50{,}000$, `50001 * 50000 = 2.5 \times 10^9` overflows 32-bit `int` before multiplying by `(long) A[i]`. Writing `(long) A[i] * (i + 1) * (n - i)` promotes left-to-right in 64-bit `long`.

## Key Learnings
- Always promote the leftmost operand to `long` (`(long) A[i] * (i + 1) * (n - i)`) without grouping `int * int` inside parentheses, so intermediate products never overflow 32-bit `int`.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Sum of All Subarray Sums]]
- [[Pattern - Contribution Technique]]

## When to Apply This Pattern
- Summing a value across all subarrays or submatrices where each element's frequency of inclusion can be counted combinatorially.

