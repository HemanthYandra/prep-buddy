---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Assignment
pattern: Two Pointers (Opposite Ends)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Reverse in a Range

## Problem Statement
Given an integer array `A` of size $N$ and two indices `B` and `C` (`0 <= B <= C <= N - 1`), reverse the elements of `A` within the inclusive range `[B, C]` in place and return `A`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4]`, `B = 2`, `C = 3`
- **Output:** `[1, 2, 4, 3]`
- **Explanation:** Reversing subarray `A[2 .. 3]` (`[3, 4]`) yields `[4, 3]`, giving `[1, 2, 4, 3]`.

**Example 2:**
- **Input:** `A = [2, 5, 6]`, `B = 0`, `C = 2`
- **Output:** `[6, 5, 2]`
- **Explanation:** Reversing `[0, 2]` reverses the entire array.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^9$, $0 \le B \le C \le N - 1$.
- **Key Observations:**
  - Only elements inside `[B, C]` move; elements outside `[B, C]` stay untouched.
  - Swapping symmetric endpoints `A[B]` and `A[C]` while moving `B++` and `C--` until `B >= C` reverses the range in $\lfloor \frac{C - B + 1}{2} \rfloor$ swaps using $O(1)$ space.

## Pattern Recognition
- **Why this pattern fits:** In-place reversal of a contiguous segment is the fundamental building block of opposite-end two-pointer algorithms (and directly powers [[Rotate Array Right by K]]).

## Brute Force
### Intuition
Copy the slice `A[B .. C]` into an auxiliary array in reverse order, then write it back into `A[B .. C]`.

### Approach
1. Allocate `int[] temp = new int[C - B + 1]`.
2. Fill `temp[k] = A[C - k]` for `k = 0 .. C - B`.
3. Copy `temp` back into `A[B .. C]` and return `A`.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(int[] A, int B, int C) {
        int len = C - B + 1;
        int[] temp = new int[len];

        for (int k = 0; k < len; k++) {
            temp[k] = A[C - k];
        }
        for (int k = 0; k < len; k++) {
            A[B + k] = temp[k];
        }
        return A;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4]`, `B = 2`, `C = 3`
- `temp = [4, 3]`
- Write back into `A[2..3]` $\rightarrow$ `[1, 2, 4, 3]`.

### Complexity
- **Time Complexity:** $O(C - B + 1)$.
- **Space Complexity:** $O(C - B + 1)$ extra memory.

## Optimal
### Intuition
Move two pointers inward from `B` and `C` simultaneously, swapping `A[B]` and `A[C]` at each step until `B >= C`.

### Approach
1. While `B < C`:
   - Swap `A[B]` and `A[C]` using a temporary variable `temp`.
   - Increment `B` (`B++`) and decrement `C` (`C--`).
2. Return `A`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A, int B, int C) {
        while (B < C) {
            int temp = A[B];
            A[B] = A[C];
            A[C] = temp;
            B++;
            C--;
        }
        return A;
    }
}
```

### Dry Run
Input: `A = [2, 5, 6]`, `B = 0`, `C = 2`
| Step | `B` | `C` | `B < C`? | Action / Array State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | Yes | Swap `A[0]` and `A[2]` $\rightarrow$ `[6, 5, 2]` |
| 2 | `1` | `1` | No | Loop exits $\rightarrow$ return `[6, 5, 2]` |

### Complexity
- **Time Complexity:** $O(C - B + 1)$ (at most $O(N)$ when reversing the whole array).
- **Space Complexity:** $O(1)$ — in-place swap.

## Edge Cases
- **Empty / Minimum Input (`B == C` or `N = 1`):** `B < C` is immediately false, leaving `A` unchanged.
- **Boundary Indices (`B = 0`, `C = N - 1`):** Reverses the full array without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely index swaps; works identically for odd-length (`B == C` at middle) and even-length (`B > C` after middle pair) subarrays.

## Key Learnings
- Use strict `while (B < C)` rather than `B <= C` to avoid a redundant self-swap on the middle element of an odd-length range.

## Related Problems
- [[Rotate Array Right by K]]
- [[Concept - Intro to Arrays]]

## When to Apply This Pattern
- Reversing a whole array/string or a subsegment `[L, R]` in place, or as a subroutine inside rotation and palindrome algorithms.

