---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
source: Homework
pattern: Fix Middle Element (Left × Right Count)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Count Increasing Triplets

## Problem Statement
Given an integer array `A` of size $N$, count and return the number of triplets `(i, j, k)` such that $0 \le i < j < k < N$ and $A[i] < A[j] < A[k]$.

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 4, 3]`
- **Output:** `2`
- **Explanation:** Valid triplets `(i, j, k)` are `(0, 1, 2) -> [1, 2, 4]` and `(0, 1, 3) -> [1, 2, 3]`, giving a total count of `2`.

**Example 2:**
- **Input:** `A = [2, 1, 2, 3]`
- **Output:** `1`
- **Explanation:** Only `(1, 2, 3) -> [1, 2, 3]` satisfies $A[i] < A[j] < A[k]$.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^3$, $1 \le A[i] \le 10^9$.
- **Key Observations:**
  - Checking all triplets `(i, j, k)` takes $O(N^3)$ ($\approx 10^9$ operations for $N = 10^3$, which risks TLE).
  - By **fixing the middle index `j`** (`1 <= j <= N - 2`), any valid left index `i < j` with `A[i] < A[j]` pairs independently with any valid right index `k > j` with `A[k] > A[j]`.
  - Thus, index `j` contributes `leftCount * rightCount` triplets, reducing the time complexity from $O(N^3)$ to $O(N^2)$ ($\le 10^6$ operations) in $O(1)$ space.

## Pattern Recognition
- **Why this pattern fits:** Whenever a 3-element condition (`i < j < k`) decouples into independent prefix (`i < j`) and suffix (`k > j`) conditions around `j`, fixing the middle element `j` multiplies valid left and right counts in $O(N^2)$.

## Brute Force
### Intuition
Enumerate every triplet `(i, j, k)` with `0 <= i < j < k < N` and increment `count` whenever `A[i] < A[j] && A[j] < A[k]`.

### Approach
1. Initialize `count = 0`.
2. Loop `i` from `0` to `N - 3`:
   - Loop `j` from `i + 1` to `N - 2`:
     - If `A[i] < A[j]`:
       - Loop `k` from `j + 1` to `N - 1`:
         - If `A[j] < A[k]`, increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        int count = 0;

        for (int i = 0; i < n - 2; i++) {
            for (int j = i + 1; j < n - 1; j++) {
                if (A[i] < A[j]) {
                    for (int k = j + 1; k < n; k++) {
                        if (A[j] < A[k]) {
                            count++;
                        }
                    }
                }
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `A = [1, 2, 4, 3]`
- `(0, 1, 2)` (`1 < 2 < 4`) $\rightarrow$ `1`
- `(0, 1, 3)` (`1 < 2 < 3`) $\rightarrow$ `2`

### Complexity
- **Time Complexity:** $O(N^3)$ — three nested loops.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Iterate `j` from `1` to `n - 2` as the middle element. Count `leftCount` (elements in `0 .. j - 1` strictly less than `A[j]`) and `rightCount` (elements in `j + 1 .. n - 1` strictly greater than `A[j]`), and add `leftCount * rightCount` to `count`.

### Approach
1. Let `n = A.length` and initialize `count = 0`.
2. Loop `j` from `1` to `n - 2`:
   - Count `leftCount` of indices `i` in `0 .. j - 1` where `A[i] < A[j]`.
   - Count `rightCount` of indices `k` in `j + 1 .. n - 1` where `A[k] > A[j]`.
   - Add `leftCount * rightCount` to `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int n = A.length;
        int count = 0;

        for (int j = 1; j < n - 1; j++) {
            int leftCount = 0;
            for (int i = 0; i < j; i++) {
                if (A[i] < A[j]) {
                    leftCount++;
                }
            }

            int rightCount = 0;
            for (int k = j + 1; k < n; k++) {
                if (A[k] > A[j]) {
                    rightCount++;
                }
            }

            count += leftCount * rightCount;
        }

        return count;
    }
}
```

### Dry Run
Input: `A = [1, 2, 4, 3]` ($n = 4$)
| Step (`j`) | `A[j]` | `leftCount` (`< A[j]`) | `rightCount` (`> A[j]`) | `leftCount * rightCount` | `count` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1` | `2` | `1` (`{1}`) | `2` (`{4, 3}`) | `1 * 2 = 2` | `2` |
| `2` | `4` | `2` (`{1, 2}`) | `0` (`{}`) | `2 * 0 = 0` | `2` |

### Complexity
- **Time Complexity:** $O(N^2)$ — outer loop over `j` with two linear scans per step.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N < 3`):** Loop `j = 1; j < n - 1` does not execute, safely returning `0`.
- **Boundary Indices (`j = 0`, `j = N - 1`):** Endpoints cannot act as the middle element and are naturally excluded.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Strict inequalities (`<` and `>`) ensure duplicate or all-equal elements produce `0` triplets; max triplets for $N = 10^3$ is $\binom{1000}{3} \approx 1.66 \times 10^8$, well within 32-bit `int`.

## Key Learnings
- Fixing the **middle element** `j` in `i < j < k` problems decouples left and right conditions so their counts can be multiplied in $O(N^2)$ instead of $O(N^3)$.

## Related Problems
- [[Concept - 2D Matrices]]
- [[AG Pairs]]

## When to Apply This Pattern
- Counting or optimizing 3-element subsequences `(i, j, k)` (`i < j < k`) where `A[j]` acts as a pivot between left and right elements.

