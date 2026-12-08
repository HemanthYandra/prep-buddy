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

# Range Increment Query

## Problem Statement
Given an integer array `A` of size $N$ initialized with all `0`s and a list of $Q$ queries where each query gives `(s, v)` (`0 <= s < N`), add value `v` to every element in `A[s .. N - 1]`. After processing all queries, return the final array.

## Examples
**Example 1:**
- **Input:** `N = 7`, queries `(s, v)`: `(1, 3)`, `(4, -2)`, `(3, 1)`
- **Output:** `[0, 3, 3, 4, 2, 2, 2]`
- **Explanation:** After marking `+3` at index `1`, `-2` at index `4`, and `+1` at index `3` into `[0, 3, 0, 1, -2, 0, 0]`, taking the prefix sum yields `[0, 3, 3, 4, 2, 2, 2]`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le Q \le 10^5$, $-10^6 \le v \le 10^6$, $0 \le s < N$.
- **Key Observations:**
  - $N \times Q$ up to $10^{10}$ causes TLE if each query loops from `s` to `N - 1`.
  - Adding `v` to `A[s .. N - 1]` is equivalent to placing `+v` at index `s` and then computing a prefix sum across `0 .. N - 1`, because prefix sum carries `diff[s]` forward to every index `i >= s`.

## Pattern Recognition
- **Why this pattern fits:** Multiple suffix increments (`[s, N - 1]`) over a static array collapse from $O(N \cdot Q)$ to $O(N + Q)$ by marking `s` and taking a prefix sum.

## Brute Force
### Intuition
For each query `(s, v)`, loop `i` from `s` to `N - 1` and add `v` to `ans[i]`.

### Approach
1. Allocate `long[] ans = new long[N]` (initialized to `0`).
2. For each query `(s, v)`:
   - Loop `i` from `s` to `N - 1`: `ans[i] += v`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static long[] rangeIncrementBrute(int N, int[][] queries) {
        long[] ans = new long[N];
        for (int[] q : queries) {
            int s = q[0];
            long v = q[1];
            for (int i = s; i < N; i++) {
                ans[i] += v;
            }
        }
        return ans;
    }
}
```

### Dry Run
| Step | Query `(s, v)` | Array After Query |
| :--- | :--- | :--- |
| 1 | `(1, 3)` | `[0, 3, 3, 3, 3, 3, 3]` |
| 2 | `(4, -2)` | `[0, 3, 3, 3, 1, 1, 1]` |
| 3 | `(3, 1)` | `[0, 3, 3, 4, 2, 2, 2]` |

### Complexity
- **Time Complexity:** $O(N \cdot Q)$ (TLE for $N, Q = 10^5$).
- **Space Complexity:** $O(N)$ for the result array ($O(1)$ auxiliary).

## Optimal
### Intuition
Accumulate `+v` at `ans[s]` for every query in $O(Q)$, then run a single prefix-sum pass `ans[i] = ans[i - 1] + ans[i]` for `i = 1 .. N - 1` in $O(N)$ so every index `>= s` receives `v`.

### Approach
1. Allocate `long[] ans = new long[N]`.
2. For each query `(s, v)` in `queries`:
   - `ans[s] += v;`
3. Loop `i` from `1` to `N - 1`:
   - `ans[i] = ans[i - 1] + ans[i];`
4. Return `ans`.

### Java Code
```java
public class Solution {
    public static long[] rangeIncrementOptimal(int N, int[][] queries) {
        long[] ans = new long[N];

        for (int[] q : queries) {
            int s = q[0];
            long v = q[1];
            ans[s] += v;
        }

        for (int i = 1; i < N; i++) {
            ans[i] = ans[i - 1] + ans[i];
        }

        return ans;
    }
}
```

### Dry Run
Input: `N = 7`, queries `(1, 3)`, `(4, -2)`, `(3, 1)`
| Step | Action | Array State |
| :--- | :--- | :--- |
| After queries | `+3` at `1`, `-2` at `4`, `+1` at `3` | `[0, 3, 0, 1, -2, 0, 0]` |
| Prefix sum | `ans[i] += ans[i - 1]` for `i = 1..6` | `[0, 3, 3, 4, 2, 2, 2]` |

### Complexity
- **Time Complexity:** $O(N + Q)$ — $O(Q)$ query marks + $O(N)$ prefix sum.
- **Space Complexity:** $O(N)$ for the output array ($O(1)$ auxiliary).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Query `(0, v)` sets `ans[0] = v`; prefix loop `1 .. 0` does not run, returning `[v]`.
- **Boundary Indices (`s = 0` or `s = N - 1`):** `s = 0` affects the entire array; `s = N - 1` affects only the last index.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative `v` and multiple queries at the same `s` sum cleanly in `long[]`.

## Key Learnings
- A suffix increment `[s, N - 1]` is the inverse of prefix-sum differencing: marking `s` and taking a prefix sum distributes the delta across the suffix in $O(1)$ per query.

## Related Problems
- [[Continuous Sum Query]]
- [[Concept - Prefix Sum & Carry Forward]]

## When to Apply This Pattern
- Batch suffix-range increment queries `[s, N - 1]` where all updates are applied before reading the final array.

