---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Homework
pattern: Prefix Sum (Parity Shift on Removal)
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Special Index

## Problem Statement
Given an integer array `A` of size $N$, count and return the number of **special indices**—indices `i` such that removing `A[i]` makes the sum of elements at even indices equal to the sum of elements at odd indices in the resulting array.

## Examples
**Example 1:**
- **Input:** `A = [2, 1, 6, 4]`
- **Output:** `1`
- **Explanation:** Removing `A[1] = 1` produces `[2, 6, 4]`: even-indexed sum (`2 + 4 = 6`) equals odd-indexed sum (`6`).

**Example 2:**
- **Input:** `A = [1, 1, 1]`
- **Output:** `3`
- **Explanation:** Removing any element produces `[1, 1]`, where even-indexed sum (`1`) equals odd-indexed sum (`1`).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^5 \le A[i] \le 10^5$, $\sum |A[i]| \le 10^9$.
- **Key Observations:**
  - When `A[i]` is removed:
    - Elements in `[0, i - 1]` **keep their original parity**.
    - Elements in `[i + 1, N - 1]` shift left by 1 position, so **odd indices become even** and **even indices become odd**.
  - Using `prefixSumEven` and `prefixSumOdd`:
    - $\text{evenSum} = \text{even}[0 .. i - 1] + \text{odd}[i + 1 .. N - 1]$
    - $\text{oddSum} = \text{odd}[0 .. i - 1] + \text{even}[i + 1 .. N - 1]$

## Pattern Recognition
- **Why this pattern fits:** Precomputing both parity prefix arrays (`prefixSumEven` and `prefixSumOdd`) lets us evaluate the post-deletion even and odd sums for every candidate index `i` in $O(1)$ time, reducing $O(N^2)$ to $O(N)$.

## Brute Force
### Intuition
For each index `i`, construct the $(N - 1)$-element array without `A[i]` and sum its even-indexed and odd-indexed elements directly.

### Approach
1. Initialize `count = 0`.
2. For `i` from `0` to `N - 1`:
   - Walk `j = 0 .. N - 1` (`j != i`) tracking shifted index `idx`: add `A[j]` to `evenSum` if `idx % 2 == 0`, else to `oddSum`.
   - If `evenSum == oddSum`, increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int countSpecialBrute(int[] A) {
        int n = A.length;
        int count = 0;

        for (int i = 0; i < n; i++) {
            long evenSum = 0;
            long oddSum = 0;
            int idx = 0;
            for (int j = 0; j < n; j++) {
                if (j == i) continue;
                if (idx % 2 == 0) evenSum += A[j];
                else oddSum += A[j];
                idx++;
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
Input: `A = [2, 1, 6, 4]`
- Remove `i = 1 (1)` $\rightarrow$ `[2, 6, 4]`: `evenSum = 2 + 4 = 6`, `oddSum = 6` $\rightarrow$ match (`count = 1`).

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Build `prefixSumEven` and `prefixSumOdd` in $O(N)$, then test each index `i` in $O(1)$ by combining the unshifted prefix `[0 .. i - 1]` with the parity-flipped suffix `[i + 1 .. N - 1]`.

### Approach
1. Build `prefixSumEven` (`buildEvenPrefixSum`) and `prefixSumOdd` (`buildOddPrefixSum`).
2. Initialize `count = 0` and `N = A.length`.
3. Loop `i` from `0` to `N - 1`:
   - If `i == 0`:
     - `evenSum = prefixSumOdd[N - 1] - prefixSumOdd[0]`
     - `oddSum = prefixSumEven[N - 1] - prefixSumEven[0]`
   - Else:
     - `evenSum = prefixSumEven[i - 1] + (prefixSumOdd[N - 1] - prefixSumOdd[i])`
     - `oddSum = prefixSumOdd[i - 1] + (prefixSumEven[N - 1] - prefixSumEven[i])`
   - If `evenSum == oddSum`, increment `count`.
4. Return `count`.

### Java Code
```java
public class Solution {
    public static int countSpecialIndices(int[] A) {
        int[] prefixSumEven = buildEvenPrefixSum(A);
        int[] prefixSumOdd = buildOddPrefixSum(A);

        int count = 0;
        int N = A.length;

        for (int i = 0; i < N; i++) {
            int evenSum;
            int oddSum;

            if (i == 0) {
                evenSum = prefixSumOdd[N - 1] - prefixSumOdd[i];
                oddSum = prefixSumEven[N - 1] - prefixSumEven[i];
            } else {
                evenSum = prefixSumEven[i - 1]
                        + (prefixSumOdd[N - 1] - prefixSumOdd[i]);
                oddSum = prefixSumOdd[i - 1]
                        + (prefixSumEven[N - 1] - prefixSumEven[i]);
            }

            if (evenSum == oddSum)
                count++;
        }

        return count;
    }

    public static int[] buildEvenPrefixSum(int[] A) {
        int[] evenPrefix = new int[A.length];
        evenPrefix[0] = A[0];

        for (int i = 1; i < A.length; i++) {
            if (i % 2 == 0) {
                evenPrefix[i] = evenPrefix[i - 1] + A[i];
            } else {
                evenPrefix[i] = evenPrefix[i - 1];
            }
        }
        return evenPrefix;
    }

    public static int[] buildOddPrefixSum(int[] A) {
        int[] oddPrefix = new int[A.length];
        oddPrefix[0] = 0;

        for (int i = 1; i < A.length; i++) {
            if (i % 2 != 0) {
                oddPrefix[i] = oddPrefix[i - 1] + A[i];
            } else {
                oddPrefix[i] = oddPrefix[i - 1];
            }
        }
        return oddPrefix;
    }
}
```

### Dry Run
Input: `A = [2, 1, 6, 4]` (`prefixSumEven = [2, 2, 8, 8]`, `prefixSumOdd = [0, 1, 1, 5]`)
| Step | `i` | `evenSum` | `oddSum` | Special? |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `5 - 0 = 5` | `8 - 2 = 6` | No |
| 2 | `1` | `2 + (5 - 1) = 6` | `0 + (8 - 2) = 6` | Yes (`count = 1`) |
| 3 | `2` | `2 + (5 - 1) = 6` | `1 + (8 - 8) = 1` | No |
| 4 | `3` | `8 + (5 - 5) = 8` | `1 + (8 - 8) = 1` | No |

### Complexity
- **Time Complexity:** $O(N)$ — two prefix builds + one linear evaluation pass.
- **Space Complexity:** $O(N)$ — for `prefixSumEven` and `prefixSumOdd`.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Removing the sole element leaves an empty array where `evenSum = 0` and `oddSum = 0`, returning `1`.
- **Boundary Indices (`i = 0`, `i = N - 1`):** `i == 0` has an empty left prefix (handled explicitly); `i == N - 1` has an empty right suffix (`prefix[N - 1] - prefix[N - 1] = 0`).
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative values and zero-sum balances work cleanly.

## Key Learnings
- Removing one element from an array leaves left-side index parities intact while **inverting** right-side index parities (`even <-> odd`).

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Sum of Even Indexed Elements in a Range]]
- [[Sum of Odd Indexed Elements in a Range]]

## When to Apply This Pattern
- Single-element deletion queries where removing `A[i]` shifts subsequent indices by `-1`.

