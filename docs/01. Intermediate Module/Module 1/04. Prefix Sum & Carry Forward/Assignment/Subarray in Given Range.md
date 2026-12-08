---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Array Slicing
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Subarray in Given Range

## Problem Statement
Given an integer array `A` of length $N$ and two indices `B` and `C` (`0 <= B <= C < N`), return the contiguous subarray from index `B` to index `C` (inclusive).

## Examples
**Example 1:**
- **Input:** `A = [4, 3, 2, 6]`, `B = 1`, `C = 3`
- **Output:** `[3, 2, 6]`
- **Explanation:** Elements from index `1` through `3` inclusive are `3, 2, 6`.

**Example 2:**
- **Input:** `A = [4, 2, 2]`, `B = 0`, `C = 1`
- **Output:** `[4, 2]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^9$, $0 \le B \le C < N$.
- **Key Observations:**
  - The inclusive range `[B, C]` contains `size = C - B + 1` elements.
  - Mapping index `i` (`B <= i <= C`) to `result[i - B]` copies the slice cleanly in a single pass.

## Pattern Recognition
- **Why this pattern fits:** Extracting a contiguous subsegment `[B, C]` is a direct linear copy of length `C - B + 1` (`Arrays.copyOfRange(A, B, C + 1)` under the hood).

## Optimal
### Intuition
Allocate `result` of size `C - B + 1`, copy `A[i]` into `result[i - B]` for every `i` from `B` to `C`, and return `result`.

### Approach
1. Guard empty input `A`.
2. Compute `size = C - B + 1` and allocate `int[] result = new int[size]`.
3. Loop `i` from `B` to `C`:
   - `result[i - B] = A[i];`
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A, int B, int C) {
        if (A.length == 0) {
            return new int[0];
        }

        int size = C - B + 1;
        int[] result = new int[size];

        for (int i = B; i <= C; i++) {
            result[i - B] = A[i];
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [4, 3, 2, 6]`, `B = 1`, `C = 3` (`size = 3 - 1 + 1 = 3`)
| Step | `i` | `i - B` | `result[i - B] = A[i]` | `result` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `1` | `0` | `3` | `[3, 0, 0]` |
| 2 | `2` | `1` | `2` | `[3, 2, 0]` |
| 3 | `3` | `2` | `6` | `[3, 2, 6]` |

### Complexity
- **Time Complexity:** $O(C - B + 1)$ (at most $O(N)$).
- **Space Complexity:** $O(C - B + 1)$ — for the returned subarray ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`B == C` or `N = 1`):** `size = 1`, copies `A[B]` into `result[0]` and returns `[A[B]]`.
- **Boundary Indices (`B = 0`, `C = N - 1`):** Copies the entire array without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely index-based copy; values do not affect correctness.

## Key Learnings
- The inclusive length of range `[B, C]` is always `C - B + 1`, and `i - B` normalizes indices `B .. C` to `0 .. C - B`.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Generate All Subarrays]]
- [[Reverse in a Range]]

## When to Apply This Pattern
- Extracting or cloning a contiguous subrange `[B, C]` of an array.

