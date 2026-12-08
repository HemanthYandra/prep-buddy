---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Homework
pattern: Single-Pass Linear Scan
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Linear Search - Multiple Occurrences

## Problem Statement
Given an integer array `A` and an integer `B`, find and return the total number of occurrences of `B` in `A`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 2]`, `B = 2`
- **Output:** `2`
- **Explanation:** `2` appears at indices `1` and `2`, so the count is `2`.

**Example 2:**
- **Input:** `A = [1, 2, 1]`, `B = 3`
- **Output:** `0`
- **Explanation:** `3` does not appear anywhere in `A`.

## Constraints and Observations
- **Constraints:** $1 \le A.\text{length} \le 10^5$, $1 \le A[i] \le 10^9$, $1 \le B \le 10^9$.
- **Key Observations:**
  - Since `A` is unsorted and every element could potentially equal `B`, every element must be inspected at least once.
  - A single pass incrementing a counter whenever `A[i] == B` achieves the optimal $\Omega(N)$ lower bound.

## Pattern Recognition
- **Why this pattern fits:** Frequency counting of a single target value over an unsorted 1D array is a direct linear-scan predicate count.

## Optimal
### Intuition
Initialize `count = 0`, iterate over every element in `A`, increment `count` whenever `A[i] == B`, and return `count`.

### Approach
1. Initialize `int count = 0`.
2. Loop `i` from `0` to `A.length - 1`:
   - If `A[i] == B`, increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A, int B) {
        int count = 0;

        for (int i = 0; i < A.length; i++) {
            if (A[i] == B) {
                count++;
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [1, 2, 2]`, `B = 2`
| Step | `i` | `A[i]` | `A[i] == 2`? | `count` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `1` | No | `0` |
| 2 | `1` | `2` | Yes | `1` |
| 3 | `2` | `2` | Yes | `2` |

### Complexity
- **Time Complexity:** $O(N)$ — inspects every element once.
- **Space Complexity:** $O(1)$ — single counter variable.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Returns `1` if `A[0] == B`, else `0`.
- **Boundary Indices (`0`, `N - 1`):** Matches at first or last index are counted properly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max count is $N \le 10^5$, well within `int`; works when all elements equal `B` (returns `N`) or none equal `B` (returns `0`).

## Key Learnings
- For a single frequency query on an unsorted array, linear scan ($O(N)$ time, $O(1)$ space) beats building a `HashMap` ($O(N)$ space) or sorting ($O(N \log N)$ time).

## Related Problems
- [[Concept - Intro to Arrays]]
- [[Count of Elements]]

## When to Apply This Pattern
- One-off target search or predicate counting in an unsorted array.

