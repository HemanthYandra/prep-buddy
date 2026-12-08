---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Assignment
pattern: Two Pointers (Sorted Array)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Good Pair

## Problem Statement
Given an integer array `A` and an integer `B`, determine whether there exists a **good pair** `(i, j)` such that `i != j` and `A[i] + A[j] == B`. Return `1` if such a pair exists, otherwise return `0`.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4]`, `B = 7`
- **Output:** `1`
- **Explanation:** `A[2] + A[3] = 3 + 4 = 7`.

**Example 2:**
- **Input:** `A = [1, 2, 4]`, `B = 4`
- **Output:** `0`
- **Explanation:** No two distinct indices sum to `4`.

**Example 3:**
- **Input:** `A = [1, 2, 2]`, `B = 4`
- **Output:** `1`
- **Explanation:** `A[1] + A[2] = 2 + 2 = 4`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^4$, $1 \le A[i] \le 10^9$, $1 \le B \le 10^9$.
- **Key Observations:**
  - A pair requires two distinct indices (`i != j`), so an element cannot be paired with itself, though duplicate values at different indices (like `[1, 2, 2]`, `B = 4`) are valid.
  - Because $A[i] \le 10^9$, `A[i] + A[j]` can reach $2 \times 10^9$ (and up to $2 \times 10^9$ is near `Integer.MAX_VALUE`), so casting `(long) A[i] + A[j]` prevents overflow.
  - Sorting `A` allows a converging two-pointer scan (`i = 0`, `j = N - 1`) in $O(N \log N)$ time and $O(1)$ extra space (or $O(N)$ time / $O(N)$ space with a `HashSet`).

## Pattern Recognition
- **Why this pattern fits:** Finding a target two-sum in a 1D array maps directly to either sorting + two pointers ($O(N \log N)$ time, $O(1)$ auxiliary space) or a single-pass `HashSet` lookup ($O(N)$ time, $O(N)$ space).

## Brute Force
### Intuition
Check every unordered pair `(i, j)` with `0 <= i < j < N` and return `1` as soon as `(long) A[i] + A[j] == B`.

### Approach
1. Loop `i` from `0` to `N - 2`:
   - Loop `j` from `i + 1` to `N - 1`:
     - If `(long) A[i] + A[j] == B`, return `1`.
2. Return `0`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A, int B) {
        int n = A.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = i + 1; j < n; j++) {
                if ((long) A[i] + A[j] == B) {
                    return 1;
                }
            }
        }
        return 0;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4]`, `B = 7`
| Step | `(i, j)` | `A[i] + A[j]` | Match `B = 7`? |
| :--- | :--- | :--- | :--- |
| 1 | `(0, 1)` | `3` | No |
| 2 | `(2, 3)` | `7` | Yes $\rightarrow$ return `1` |

### Complexity
- **Time Complexity:** $O(N^2)$ — checks $\frac{N(N - 1)}{2}$ pairs.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sort `A` in ascending order and place pointers at both ends (`i = 0`, `j = A.length - 1`). If `sum == B`, return `1`; if `sum < B`, advance `i++` to increase the sum; otherwise decrement `j--` to decrease the sum.

### Approach
1. Sort `A` using `Arrays.sort(A)`.
2. Initialize `i = 0` and `j = A.length - 1`.
3. While `i < j`:
   - Compute `long sum = (long) A[i] + A[j]`.
   - If `sum == B`, return `1`.
   - Else if `sum < B`, increment `i`.
   - Else decrement `j`.
4. Return `0` if the pointers meet without finding a match.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int solve(int[] A, int B) {
        Arrays.sort(A);
        int i = 0;
        int j = A.length - 1;

        while (i < j) {
            long sum = (long) A[i] + A[j];

            if (sum == B) {
                return 1;
            } else if (sum < B) {
                i++;
            } else {
                j--;
            }
        }
        return 0;
    }
}
```

### Dry Run
Input: `A = [1, 2, 2]`, `B = 4`
| Step | `i` | `j` | `A[i] + A[j]` | Action |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | `1 + 2 = 3 < 4` | `i++` $\rightarrow$ `i = 1` |
| 2 | `1` | `2` | `2 + 2 = 4 == 4` | Return `1` |

### Complexity
- **Time Complexity:** $O(N \log N)$ — dominated by `Arrays.sort(A)`, followed by an $O(N)$ two-pointer scan.
- **Space Complexity:** $O(1)$ auxiliary space (excluding Java's dual-pivot quicksort stack space).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `i < j` (`0 < 0`) is false, safely returning `0` since no distinct pair exists.
- **Boundary Indices (`0`, `N - 1`):** Strictly maintaining `i < j` guarantees `i != j`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `(long) A[i] + A[j]` avoids integer overflow when elements are near $10^9$; duplicate elements at distinct indices (`[2, 2]`, `B = 4`) are matched accurately.

## Key Learnings
- Cast to `long` when adding two `int` values that can each be up to $10^9$, and enforce `i < j` so an element is never paired with itself.

## Related Problems
- [[Concept - Intro to Arrays]]

## When to Apply This Pattern
- Two-sum existence or pair-counting queries where mutating/sorting the input array is permitted and $O(1)$ extra space is preferred.

