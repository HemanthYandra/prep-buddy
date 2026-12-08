---
module: Intermediate Module 1
topic: Lab Session on Prefix Sum & Carry Forward
pattern: Prefix Sum
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Special Index

## Problem Statement
Given an integer array `A` of size $N$, count the number of **special indices**. An index `i` is special if, after removing `A[i]` from the array, the sum of elements at **even indices** in the resulting array equals the sum of elements at **odd indices**.

## Examples
- **Input:** `A = [4, 3, 2, 7, 6, -2]`
- **Output:** `2`
- **Explanation:**
  - Removing `i = 0` leaves `[3, 2, 7, 6, -2]`: even-index sum $= 3 + 7 + (-2) = 8$, odd-index sum $= 2 + 6 = 8$ (Special).
  - Removing `i = 2` leaves `[4, 3, 7, 6, -2]`: even-index sum $= 4 + 7 + (-2) = 9$, odd-index sum $= 3 + 6 = 9$ (Special).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$.
- **Key Observations:**
  - When index `i` is deleted, elements at indices `0 .. i - 1` keep their original parity.
  - Every element to the right of `i` (`i + 1 .. N - 1`) shifts **one position left**, so its index parity **flips**: originally odd indices become even, and originally even indices become odd.

```mermaid
flowchart LR
    L["Indices 0 .. i-1 (Parity Unchanged)"] --> X["Removed A[i]"] --> R["Indices i+1 .. N-1 (Even <-> Odd Parity Flips)"]
```

## Pattern Recognition
- **Why Prefix Sum fits:** Maintaining two prefix arrays—`pse` (even-indexed sum) and `pso` (odd-indexed sum)—lets us query the left unchanged sums and the right parity-flipped sums in $O(1)$ for each candidate removal index `i`.

## Brute Force
### Intuition
For every index `i`, construct the $(N - 1)$-length array without `A[i]` (or simulate skipping `i`) and sum its new even and odd positions.

### Approach
1. Initialize `count = 0`.
2. For each `i` from `0` to `n - 1`:
   - Traverse the array skipping `i`, keeping a `newIdx` counter starting at `0`.
   - Accumulate `evenSum` when `newIdx % 2 == 0` and `oddSum` otherwise.
   - If `evenSum == oddSum`, increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int countSpecialIndicesBrute(int[] A) {
        int n = A.length;
        int count = 0;

        for (int skip = 0; skip < n; skip++) {
            long evenSum = 0;
            long oddSum = 0;
            int newIdx = 0;
            for (int j = 0; j < n; j++) {
                if (j == skip) continue;
                if (newIdx % 2 == 0) {
                    evenSum += A[j];
                } else {
                    oddSum += A[j];
                }
                newIdx++;
            }
            if (evenSum == oddSum) {
                count++;
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [4, 1, 3, 7, 10]`, `skip = 2`
- Remaining array: `[4, 1, 7, 10]`
- `evenSum = 4 + 7 = 11`, `oddSum = 1 + 10 = 11` $\rightarrow$ Special (`count = 1`).

### Complexity
- **Time Complexity:** $O(N^2)$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Precompute `pse[]` and `pso[]` on the original array. Removing index `i` yields:
$$\text{newEven} = pse[i - 1] + (pso[N - 1] - pso[i])$$
$$\text{newOdd} = pso[i - 1] + (pse[N - 1] - pse[i])$$
(treating `pse[-1] = 0` and `pso[-1] = 0` when `i == 0`).

### Approach
1. Build `pse` and `pso` of size `n` in one pass.
2. Initialize `count = 0`.
3. Loop `i` from `0` to `n - 1`:
   - `evenBefore = (i > 0) ? pse[i - 1] : 0`
   - `oddBefore = (i > 0) ? pso[i - 1] : 0`
   - `newEven = evenBefore + (pso[n - 1] - pso[i])`
   - `newOdd = oddBefore + (pse[n - 1] - pse[i])`
   - If `newEven == newOdd`, increment `count`.
4. Return `count`.

### Java Code
```java
public class Solution {
    public static int countSpecialIndicesOptimal(int[] A) {
        int n = A.length;
        long[] pse = new long[n];
        long[] pso = new long[n];

        pse[0] = A[0];
        pso[0] = 0;

        for (int i = 1; i < n; i++) {
            if (i % 2 == 0) {
                pse[i] = pse[i - 1] + A[i];
                pso[i] = pso[i - 1];
            } else {
                pso[i] = pso[i - 1] + A[i];
                pse[i] = pse[i - 1];
            }
        }

        int count = 0;
        for (int i = 0; i < n; i++) {
            long evenBefore = (i > 0) ? pse[i - 1] : 0;
            long oddBefore = (i > 0) ? pso[i - 1] : 0;

            long newEven = evenBefore + (pso[n - 1] - pso[i]);
            long newOdd = oddBefore + (pse[n - 1] - pse[i]);

            if (newEven == newOdd) {
                count++;
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [2, 3, 1, 4, 0, -1, 2, -2, 10, 8]`, checking `i = 3` (`A[3] = 4`):
- `pse[2] = 3`, `pso[2] = 3`
- `pse[3] = 3`, `pso[3] = 7`
- `pse[9] = 15`, `pso[9] = 12`
- `newEven = 3 + (12 - 7) = 8`
- `newOdd = 3 + (15 - 3) = 15`
- $8 \neq 15 \implies$ `i = 3` is not special.

### Complexity
- **Time Complexity:** $O(N)$ — one pass to build prefix arrays and one pass to test every index.
- **Space Complexity:** $O(N)$ — for `pse` and `pso`.

## Edge Cases
- `i == 0`: `evenBefore = 0`, `oddBefore = 0` avoids `i - 1` underflow.
- `i == n - 1`: `pso[n - 1] - pso[n - 1] = 0`, so the formula works uniformly without special-casing the last index.
- `N == 1`: removing the sole element leaves an empty array (`newEven = 0`, `newOdd = 0`), returning `1`.

## Key Learnings
- Deletion at index `i` splits an array into an unaffected prefix `0 .. i - 1` and a shifted suffix `i + 1 .. N - 1`, allowing two prefix arrays to simulate every single-element removal in $O(1)$ per query.

## Related Problems
- [[Equilibrium Index]]

## When to Apply This Pattern
- Whenever you need to evaluate the effect of removing or modifying each single element `A[i]` across an entire array in $O(N)$ total time.

