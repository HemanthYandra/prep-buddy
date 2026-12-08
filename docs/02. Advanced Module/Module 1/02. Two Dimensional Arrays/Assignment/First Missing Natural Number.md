---
track: Advanced
module: Advanced Module 1
topic: Two Dimensional Arrays
source: Assignment
pattern: Pigeonhole Principle + Boolean Presence Array
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# First Missing Natural Number

## Problem Statement
Given an **unsorted integer array** `A` of length $N$ (which may contain negative numbers, `0`, duplicates, and positive integers), find and return the **first missing natural number** (the smallest positive integer $\ge 1$ absent from `A`).

## Examples
**Example 1:**
- **Input:** `A = [3, -2, 1, 2, 7]`
- **Output:** `4`
- **Explanation:** `1, 2, 3` are present; `4` is the smallest missing positive integer.

**Example 2:**
- **Input:** `A = [-9, 2, 6, 4, -8, 1, 3]`
- **Output:** `5`

**Example 3:**
- **Input:** `A = [-2, 4, -1, -6, 3, 7, 8, 4, -3]`
- **Output:** `1`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$.
- **Key Observations:**
  - **Pigeonhole Principle:** An array of length $N$ contains at most $N$ elements, so the first missing natural number is **guaranteed to lie in `[1, N + 1]`**.
  - Any value `A[i] < 1` or `A[i] > N` can never be the first missing natural number and can be safely ignored.
  - Using a boolean array `flag` of size `N + 1` (where `flag[k - 1]` records whether natural number `k` appeared), we mark `flag[A[i] - 1] = true` for every `1 <= A[i] <= N`, then return `i + 1` for the first `i` where `!flag[i]`.

## Pattern Recognition
- **Why this pattern fits:** Bounding candidate answers to `[1, N + 1]` via the Pigeonhole Principle enables direct index-mapped presence marking in $O(N)$ time (avoiding $O(N \log N)$ sorting).

## Brute Force
### Intuition
Test every natural number `candidate` from `1` to `N + 1` by scanning the entire array `A` to check if `candidate` exists.

### Approach
1. Loop `candidate` from `1` to `N + 1`:
   - Scan `A`; if `candidate` is not found, return `candidate`.
2. Return `N + 1`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        for (int candidate = 1; candidate <= n + 1; candidate++) {
            boolean found = false;
            for (int val : A) {
                if (val == candidate) {
                    found = true;
                    break;
                }
            }
            if (!found) return candidate;
        }
        return n + 1;
    }
}
```

### Dry Run
Input: `A = [3, -2, 1, 2, 7]`
- `1` found, `2` found, `3` found, `4` not found $\rightarrow$ returns `4`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Allocate `boolean[] flag = new boolean[n + 1]`. Scan `A` and for every element in `[1, n]`, set `flag[A[i] - 1] = true`. Then scan `flag` from index `0` upward and return `i + 1` at the first `false` entry.

### Approach
1. Let `n = A.length` and allocate `boolean[] flag = new boolean[n + 1]`.
2. Loop `i` from `0` to `n - 1`:
   - If `A[i] < 1 || A[i] > n`, `continue`.
   - Set `flag[A[i] - 1] = true`.
3. Loop `i` from `0` to `flag.length - 1`:
   - If `!flag[i]`, return `i + 1`.
4. Return `n + 1`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int n = A.length;

        boolean[] flag = new boolean[n + 1];

        for (int i = 0; i < n; i++) {
            if (A[i] < 1 || A[i] > n) {
                continue;
            }
            flag[A[i] - 1] = true;
        }

        for (int i = 0; i < flag.length; i++) {
            if (flag[i] == false) {
                return i + 1;
            }
        }

        return n + 1;
    }
}
```

### Dry Run
Input: `A = [3, -2, 1, 2, 7]` ($n = 5$, `flag` size `6`)
| Step | `A[i]` | Valid (`1..5`)? | Action | `flag[0..5]` |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `3` | Yes | `flag[2] = true` | `[F, F, T, F, F, F]` |
| `1` | `-2` | No | Skip | `[F, F, T, F, F, F]` |
| `2` | `1` | Yes | `flag[0] = true` | `[T, F, T, F, F, F]` |
| `3` | `2` | Yes | `flag[1] = true` | `[T, T, T, F, F, F]` |
| `4` | `7` | No (`> 5`) | Skip | `[T, T, T, F, F, F]` |

Scan `flag`: `flag[0]=T, flag[1]=T, flag[2]=T, flag[3]=F` $\rightarrow$ returns `3 + 1 = 4`.

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes of length $N$.
- **Space Complexity:** $O(N)$ — boolean presence array of size $N + 1$. *(Note: Cyclic sort / in-place index swap can achieve $O(1)$ space if mutating `A` is allowed.)*

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `[1]` marks `flag[0] = true`, hits `flag[1] == false`, and returns `2`; `[5]` or `[-1]` leaves `flag[0] == false` and returns `1`.
- **Boundary Indices (`1 .. N` all present, e.g., `[3, 1, 2]`):** `flag[0..2]` are `true`, `flag[3]` is `false` $\rightarrow$ returns `4` (`N + 1`).
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Filtering `A[i] < 1 || A[i] > n` before indexing `flag[A[i] - 1]` prevents negative or huge values (`-10^9`, `10^9`) from causing `ArrayIndexOutOfBoundsException`; duplicates idempotently set `flag[x - 1] = true`.

## Key Learnings
- By the Pigeonhole Principle, an unsorted length-$N$ array's first missing positive integer always lies in `[1, N + 1]`, allowing direct `O(1)` index mapping without sorting.

## Related Problems
- [[Concept - Two Dimensional Arrays]]
- [[Concept - One Dimensional Arrays]]

## When to Apply This Pattern
- Finding the smallest missing positive integer or missing numbers in a bounded range `1 .. N` in $O(N)$ time.