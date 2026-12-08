---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Lecture
pattern: Difference Array & Prefix Sum
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Continuous Sum Query

## Problem Statement
Given an integer array `A` of size $N$ initialized with all `0`s and $Q$ queries where each query gives `(s, e, v)` (`0 <= s <= e < N`), add `v` to every element in `A[s .. e]`. After all queries are processed, return the final array.

## Examples
**Example 1:**
- **Input:** `N = 8`, queries `(s, e, v)`: `(1, 4, 3)`, `(0, 5, -1)`, `(2, 2, 4)`, `(4, 6, 3)`
- **Output:** `[-1, 2, 6, 2, 5, 2, 3, 0]`
- **Explanation:** Each query adds `v` across `[s, e]`. Marking `+v` at `s` and `-v` at `e + 1` (when `e + 1 < N`) and taking a prefix sum produces `[-1, 2, 6, 2, 5, 2, 3, 0]`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le Q \le 10^5$, $-10^6 \le v \le 10^6$, $0 \le s \le e < N$.
- **Key Observations:**
  - Unlike suffix queries (`[s, N - 1]`), a bounded range `[s, e]` should **stop** receiving `+v` after index `e`.
  - Adding `+v` at `s` starts the contribution from `s` onward, and subtracting `v` at `e + 1` (when `e + 1 < N`) cancels `+v` for all indices `> e` once the prefix sum runs.

## Pattern Recognition
- **Why this pattern fits:** Bounded range increments `[s, e]` across many queries are answered in $O(N + Q)$ using a difference array + prefix sum.

## Brute Force
### Intuition
For each query `(s, e, v)`, iterate `i` from `s` to `e` and add `v` to `ans[i]`.

### Approach
1. Allocate `long[] ans = new long[N]`.
2. For each query `(s, e, v)`:
   - Loop `i` from `s` to `e`: `ans[i] += v`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static long[] continuousSumBrute(int N, int[][] queries) {
        long[] ans = new long[N];
        for (int[] q : queries) {
            int s = q[0];
            int e = q[1];
            long v = q[2];
            for (int i = s; i <= e; i++) {
                ans[i] += v;
            }
        }
        return ans;
    }
}
```

### Dry Run
| Step | Query `(s, e, v)` | Effect |
| :--- | :--- | :--- |
| 1 | `(1, 4, 3)` | Adds `+3` to indices `1..4` |
| 2 | `(2, 2, 4)` | Adds `+4` to index `2` |

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ (TLE for $N, Q = 10^5$).
- **Space Complexity:** $O(N)$ for the result array ($O(1)$ auxiliary).

## Optimal
### Intuition
For each query `(s, e, v)`, add `v` at `ans[s]` and subtract `v` at `ans[e + 1]` if `e + 1 < N`. Then compute the prefix sum across `1 .. N - 1` so every index gets the net sum of active range increments.

### Approach
1. Allocate `long[] ans = new long[N]`.
2. For each query `(s, e, v)` in `queries`:
   - `ans[s] += v;`
   - If `e + 1 < N`, `ans[e + 1] -= v;`.
3. Loop `i` from `1` to `N - 1`:
   - `ans[i] = ans[i - 1] + ans[i];`
4. Return `ans`.

### Java Code
```java
public class Solution {
    public static long[] continuousSumOptimal(int N, int[][] queries) {
        long[] ans = new long[N];

        for (int[] q : queries) {
            int s = q[0];
            int e = q[1];
            long v = q[2];

            ans[s] += v;
            if (e + 1 < N) {
                ans[e + 1] -= v;
            }
        }

        for (int i = 1; i < N; i++) {
            ans[i] = ans[i - 1] + ans[i];
        }

        return ans;
    }
}
```

### Dry Run
Input: `N = 8`, queries `(1, 4, 3)`, `(0, 5, -1)`, `(2, 2, 4)`, `(4, 6, 3)`
| Step | Action | Array State |
| :--- | :--- | :--- |
| After queries | Marks applied at `s` and `e + 1` (`< 8`) | `[-1, 3, 4, 0, 2, 1, 0, -3]` |
| Prefix sum | `ans[i] += ans[i - 1]` for `i = 1..7` | `[-1, 2, 6, 2, 5, 2, 3, 0]` |

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(Q)$ boundary updates + $O(N)$ prefix sum.
- **Space Complexity:** $O(N)$ for the output array ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Query `(0, 0, v)` sets `ans[0] += v`, `e + 1 == 1` is not `< N`, returning `[v]`.
- **Boundary Indices (`e == N - 1`):** `e + 1 < N` is false, preventing `ArrayIndexOutOfBoundsException`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Single-element ranges (`s == e`), negative increments, and large sums are handled safely with `long[]`.

## Key Learnings
- Always check `e + 1 < N` before writing `ans[e + 1] -= v` so right-boundary queries never go out of bounds.

## Related Problems
- [[Range Increment Query]]
- [[Concept - Prefix Sum & Carry Forward]]

## When to Apply This Pattern
- Applying offline range-add updates `[s, e]` across $Q$ queries before querying or returning the resulting array.

