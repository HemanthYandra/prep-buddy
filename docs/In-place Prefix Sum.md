---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Prefix Sum (In-Place)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# In-place Prefix Sum

## Problem Statement
Given an integer array `A` of size $N$, construct the prefix sum of `A` **in-place** (modifying `A` directly so `A[i]` stores the sum of `A[0 .. i]`) and return `A`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4, 5]`
- **Output:** `[1, 3, 6, 10, 15]`
- **Explanation:** Running sums are `1`, `1+2=3`, `3+3=6`, `6+4=10`, `10+5=15`.

**Example 2:**
- **Input:** `A = [4, 3, 2]`
- **Output:** `[4, 7, 9]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^3$.
- **Key Observations:**
  - `A[0]` is already its own prefix sum.
  - Iterating left-to-right from `i = 1` to `N - 1`, `A[i - 1]` already holds the finalized sum of `0 .. i - 1`, so `A[i] = A[i - 1] + A[i]` updates `A` in-place with zero extra space.
  - Max sum is $10^5 \times 10^3 = 10^8$, which fits safely inside `int[]`.

## Pattern Recognition
- **Why this pattern fits:** Transforming an array into its running cumulative sum in $O(N)$ time and $O(1)$ auxiliary space is the core building block of prefix-sum algorithms.

## Optimal
### Intuition
Leave `A[0]` unchanged and scan `i` from `1` to `A.length - 1`, adding the already-updated `A[i - 1]` into `A[i]`.

### Approach
1. Loop `i` from `1` to `A.length - 1`:
   - `A[i] = A[i - 1] + A[i];`
2. Return `A`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A) {
        for (int i = 1; i < A.length; i++) {
            A[i] = A[i - 1] + A[i];
        }
        return A;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`
| Step | `i` | Update `A[i] = A[i - 1] + A[i]` | Array State |
| :--- | :--- | :--- | :--- |
| 1 | `1` | `1 + 2 = 3` | `[1, 3, 3, 4, 5]` |
| 2 | `2` | `3 + 3 = 6` | `[1, 3, 6, 4, 5]` |
| 3 | `3` | `6 + 4 = 10` | `[1, 3, 6, 10, 5]` |
| 4 | `4` | `10 + 5 = 15` | `[1, 3, 6, 10, 15]` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass.
- **Space Complexity:** $O(1)$ — modifies `A` in place without allocating a second array.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Loop `i = 1; i < A.length` does not execute, returning `A` untouched.
- **Boundary Indices (`0`, `N - 1`):** `A[0]` is preserved; `A[N - 1]` holds the total sum.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max prefix sum is $10^8$, safely within 32-bit `int`.

## Key Learnings
- When mutating the input array is permitted, in-place prefix sum drops auxiliary space from $O(N)$ to $O(1)$.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Range Sum Query]]

## When to Apply This Pattern
- Preprocessing an array for range-sum queries when input mutation is allowed and values fit within `int`.