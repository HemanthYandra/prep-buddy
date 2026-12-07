---
track: Intermediate
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
source: Homework
pattern: Sorting + Consecutive Difference Check
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Arithmetic Progression?

## Problem Statement
Given an integer array `A` of size $N$, determine and return `1` if the elements of `A` can be **rearranged** to form an **arithmetic progression** (a sequence where the difference between every pair of consecutive elements is constant); otherwise return `0`.

## Examples
**Example 1:**
- **Input:** `A = [3, 5, 1]`
- **Output:** `1`
- **Explanation:** Sorted/rearranged order `[1, 3, 5]` has consecutive differences $3 - 1 = 2$ and $5 - 3 = 2$.

**Example 2:**
- **Input:** `A = [2, 4, 1]`
- **Output:** `0`
- **Explanation:** Sorted order `[1, 2, 4]` has differences $2 - 1 = 1$ and $4 - 2 = 2$; no permutation has equal step differences.

## Constraints and Observations
- **Constraints:** $2 \le N \le 10^5$, $-10^9 \le A[i] \le 10^9$.
- **Key Observations:**
  - In any arithmetic progression, consecutive differences are monotonic/constant, so the **only** possible sorted order that forms an AP is ascending sorted order.
  - Any array of length $\le 2$ trivially forms an AP (`return 1`), as there is at most one consecutive difference.
  - **Overflow Watch:** Because $-10^9 \le A[i] \le 10^9$, `A[1] - A[0]` or `A[i] - A[i - 1]` (e.g., $10^9 - (-10^9) = 2 \times 10^9$) can approach or exceed `Integer.MAX_VALUE` ($\approx 2.14 \times 10^9$), so using `long` for `commonDifference` and step differences prevents 32-bit `int` overflow.

## Pattern Recognition
- **Why this pattern fits:** Sorting places elements into the unique candidate AP order in $O(N \log N)$ time, allowing a single linear scan to verify constant consecutive differences.

## Brute Force
### Intuition
Generate all $N!$ permutations of `A` and check whether any permutation has equal differences between every adjacent pair.

### Approach
1. Generate each permutation of `A`.
2. For a permutation, compute `d = perm[1] - perm[0]` and check if `perm[i] - perm[i - 1] == d` for all `i >= 2`.
3. Return `1` if any valid permutation is found, else `0`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        if (n <= 2) return 1;
        return checkPermutations(A, 0) ? 1 : 0;
    }

    private static boolean checkPermutations(int[] arr, int idx) {
        if (idx == arr.length) {
            long diff = (long) arr[1] - arr[0];
            for (int i = 2; i < arr.length; i++) {
                if ((long) arr[i] - arr[i - 1] != diff) {
                    return false;
                }
            }
            return true;
        }
        for (int i = idx; i < arr.length; i++) {
            swap(arr, idx, i);
            if (checkPermutations(arr, idx + 1)) return true;
            swap(arr, idx, i);
        }
        return false;
    }

    private static void swap(int[] arr, int i, int j) {
        int t = arr[i];
        arr[i] = arr[j];
        arr[j] = t;
    }
}
```

### Dry Run
Input: `A = [3, 5, 1]`
- Permutation `[1, 3, 5]` has differences `2, 2` $\rightarrow$ returns `1`.

### Complexity
- **Time Complexity:** $O(N! \cdot N)$ — factorial explosion.
- **Space Complexity:** $O(N)$ recursion stack.

## Optimal
### Intuition
If `A.length <= 2`, return `1`. Otherwise sort `A` ascending, record `commonDifference = A[1] - A[0]`, and verify that `A[i] - A[i - 1] == commonDifference` for every `i` from `2` to `A.length - 1`.

### Approach
1. If `A.length <= 2`, return `1`.
2. Sort `A` using `Arrays.sort(A)`.
3. Set `int commonDifference = A[1] - A[0]` (use `long` if differences can exceed `Integer.MAX_VALUE`).
4. Loop `i` from `2` to `A.length - 1`:
   - If `A[i] - A[i - 1] != commonDifference`, return `0`.
5. Return `1`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int solve(int[] A) {
        // An array with one or two elements
        // always forms an arithmetic progression.
        if (A.length <= 2) {
            return 1;
        }

        // Step 1: Sort the array.
        Arrays.sort(A);

        // Stores the common difference.
        int commonDifference = A[1] - A[0];

        // Step 2: Check the difference between
        // every pair of consecutive elements.
        for (int i = 2; i < A.length; i++) {
            // If any difference is different,
            // an arithmetic progression is impossible.
            if (A[i] - A[i - 1] != commonDifference) {
                return 0;
            }
        }

        // All consecutive differences are equal.
        return 1;
    }
}
```

### Dry Run
Input: `A = [3, 5, 1]` $\rightarrow$ Sorted: `[1, 3, 5]`, `commonDifference = 3 - 1 = 2`
| Step (`i`) | Pair `(A[i - 1], A[i])` | Difference | Matches `2`? |
| :--- | :--- | :--- | :--- |
| `2` | `(3, 5)` | `5 - 3 = 2` | Yes |

Loop ends $\rightarrow$ returns `1`.

### Complexity
- **Time Complexity:** $O(N \log N)$ — dominated by `Arrays.sort(A)`, followed by an $O(N)$ check.
- **Space Complexity:** $O(1)$ auxiliary space (excluding sorting stack).

## Edge Cases
- **Empty / Minimum Input (`N = 2`):** Immediately returns `1` since any two numbers form a valid AP.
- **Boundary Indices (`0`, `N - 1`):** `commonDifference` uses `(0, 1)`, and the loop checks up to `N - 1`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-equal arrays (`[4, 4, 4]`) have `commonDifference = 0` and return `1`; negative numbers work cleanly, though if `A[i]` spans full `-10^9 .. 10^9`, compute differences in `long` to avoid 32-bit `int` overflow.

## Key Learnings
- Sorting reduces AP rearrangement existence to a single sorted sequence check, and computing differences in `long` guards against overflow when values span $\pm 10^9$.

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]

## When to Apply This Pattern
- Checking whether an unsorted collection can form a constant-step progression after ordering.