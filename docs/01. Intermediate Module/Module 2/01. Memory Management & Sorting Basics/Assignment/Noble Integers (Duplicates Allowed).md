---
track: Intermediate
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
source: Assignment
pattern: Sort + First-Occurrence Rank Tracking
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Noble Integers (Duplicates Allowed)

## Problem Statement
Given an integer array `A` of size $N$ (which **may contain duplicate elements**), find and return the **count of noble integers** in `A`. An element `A[i]` is a **noble integer** if the number of elements **strictly smaller** than `A[i]` equals `A[i]` (equal elements are not counted).

## Examples
**Example 1:**
- **Input:** `A = [3, 3, 1, 0]`
- **Output:** `2`
- **Explanation:** Sorted: `[0, 1, 3, 3]`.
  - `0` has `0` smaller elements $\rightarrow$ noble.
  - `1` has `1` smaller element (`0`) $\rightarrow$ noble.
  - Both `3`s have `2` strictly smaller elements (`0, 1`), not `3` $\rightarrow$ not noble.
  - Total = `2`.

**Example 2:**
- **Input:** `A = [2, 2, 0]`
- **Output:** `1`
- **Explanation:** Sorted: `[0, 2, 2]`. Only `0` is noble (`2` has only `1` strictly smaller element).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$, duplicates allowed.
- **Key Observations:**
  - When duplicates exist in a sorted array (e.g., `[0, 2, 2]`), index `i` overcounts strictly smaller elements for later copies (`A[2] = 2` has index `2`, even though only `1` element `0` is strictly smaller than `2`).
  - The number of elements **strictly smaller** than `A[i]` is the index `i` of the **first occurrence** of `A[i]`'s value!
  - Maintaining `smallerCount` and updating `smallerCount = i` **only when `A[i] != A[i - 1]`** gives the exact count of strictly smaller elements for every duplicate copy as well.

## Pattern Recognition
- **Why this pattern fits:** Sorting + carrying forward the first-occurrence index (`if (A[i] != A[i - 1]) smallerCount = i`) handles tie-breaking cleanly in $O(N \log N)$ time and $O(1)$ space.

## Brute Force
### Intuition
For each index `i`, scan the array to count how many elements `A[j]` satisfy `A[j] < A[i]` (strict inequality), and increment `nobleCount` if `smaller == A[i]`.

### Approach
1. Initialize `nobleCount = 0`.
2. For `i` from `0` to `N - 1`:
   - Count `j` in `0 .. N - 1` where `A[j] < A[i]`.
   - If `smaller == A[i]`, increment `nobleCount`.
3. Return `nobleCount`.

### Java Code
```java
public class Solution {
    public static int findCountBrute(int[] A) {
        int n = A.length;
        int nobleCount = 0;

        for (int i = 0; i < n; i++) {
            int smaller = 0;
            for (int j = 0; j < n; j++) {
                if (A[j] < A[i]) {
                    smaller++;
                }
            }
            if (smaller == A[i]) {
                nobleCount++;
            }
        }
        return nobleCount;
    }
}
```

### Dry Run
Input: `A = [2, 2, 0]`
- `2`: 1 strictly smaller (`0`) $\neq 2$; `0`: 0 strictly smaller $= 0$ $\rightarrow$ `1`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sort `A` in ascending order. Track `smallerCount = 0` (exact for `A[0]`), and as `i` advances from `1` to `A.length - 1`, update `smallerCount = i` whenever `A[i] != A[i - 1]`. Whenever `A[i] == smallerCount`, increment `nobleCount`.

### Approach
1. Guard empty array (`A.length == 0`) by returning `0`.
2. Sort `A` using `Arrays.sort(A)`.
3. Initialize `smallerCount = 0` and `nobleCount = 0`.
4. Check `A[0]`: if `A[0] == 0`, increment `nobleCount`.
5. Loop `i` from `1` to `A.length - 1`:
   - If `A[i] != A[i - 1]`, update `smallerCount = i`.
   - If `A[i] == smallerCount`, increment `nobleCount`.
6. Return `nobleCount`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int findCount(int[] A) {
        if (A.length == 0) {
            return 0;
        }

        Arrays.sort(A);

        int smallerCount = 0;
        int nobleCount = 0;

        if (A[0] == 0) {
            nobleCount++;
        }

        for (int i = 1; i < A.length; i++) {
            if (A[i] != A[i - 1]) {
                smallerCount = i;
            }

            if (A[i] == smallerCount) {
                nobleCount++;
            }
        }

        return nobleCount;
    }
}
```

### Dry Run
Input: `A = [3, 3, 1, 0]` $\rightarrow$ Sorted: `[0, 1, 3, 3]`
| Step (`i`) | `A[i]` | `A[i] != A[i - 1]`? | `smallerCount` | `A[i] == smallerCount`? | `nobleCount` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `0` | (Init) | `0` | Yes | `1` |
| `1` | `1` | Yes (`1 != 0`) | `1` | Yes | `2` |
| `2` | `3` | Yes (`3 != 1`) | `2` | No | `2` |
| `3` | `3` | No (`3 == 3`) | `2` | No | `2` |

### Complexity
- **Time Complexity:** $O(N \log N)$ — sorting dominates, followed by an $O(N)$ linear pass.
- **Space Complexity:** $O(1)$ auxiliary space.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[0]` returns `1`.
- **Boundary Indices (`0`, `N - 1`):** `A[0]` is checked separately before starting the loop at `i = 1`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-zero array `[0, 0, 0]` keeps `smallerCount = 0` for every element and returns `3` (all three `0`s have `0` strictly smaller elements); all-positive equal array `[2, 2, 2]` keeps `smallerCount = 0` and returns `0`.

## Key Learnings
- In a sorted array with duplicates, `i` is the count of elements **strictly smaller** than `A[i]` **only at the first occurrence** of a value (`A[i] != A[i - 1]`); carry that rank forward across duplicate runs.

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]
- [[Noble Integers]]
- [[Noble Integer (Greater Elements)]]

## When to Apply This Pattern
- Rank/tie-handling problems on sorted arrays where equal values share the same strict-less-than (or strict-greater-than) count.

