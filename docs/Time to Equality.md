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

# Time to Equality

## Problem Statement
Given an integer array `A` of size $N$, in one second you can increment **one element** by `1`. Find and return the **minimum time (in seconds)** required to make all elements of the array equal.

## Examples
**Example 1:**
- **Input:** `A = [2, 4, 1, 3, 2]`
- **Output:** `8`
- **Explanation:** The minimum target value we can increment every element up to is `max(A) = 4`:
  - `(4 - 2) + (4 - 4) + (4 - 1) + (4 - 3) + (4 - 2) = 2 + 0 + 3 + 1 + 2 = 8`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^6$, $1 \le A[i] \le 1000$.
- **Key Observations:**
  - Since elements can **only increase** (`+1` per second), the smallest common target value all elements can reach is the maximum element `max` of the array.
  - The total operations needed is $\sum_{i=0}^{N-1} (\text{max} - A[i]) = N \cdot \text{max} - \sum_{i=0}^{N-1} A[i]$.
  - Using `long` for `sum` and `(long) N * max - sum` avoids intermediate overflow during multiplication (`10^6 * 1000 = 10^9`), and both `max` and `sum` can be computed in a single pass.

## Pattern Recognition
- **Why this pattern fits:** Reducing the problem to finding the global maximum and total sum collapses a two-pass difference summation into a single $O(N)$ scan with $O(1)$ space.

## Brute Force
### Intuition
Find the maximum element `max` in one pass, then in a second pass sum `max - A[i]` for every element.

### Approach
1. Scan `A` to find `max`.
2. Scan `A` again, accumulating `totalSeconds += (max - A[i])`.
3. Return `(int) totalSeconds`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int max = Integer.MIN_VALUE;
        for (int x : A) {
            if (x > max) {
                max = x;
            }
        }

        long totalSeconds = 0;
        for (int x : A) {
            totalSeconds += (max - x);
        }
        return (int) totalSeconds;
    }
}
```

### Dry Run
Input: `A = [2, 4, 1, 3, 2]`
- Pass 1: `max = 4`
- Pass 2: `totalSeconds = 2 + 0 + 3 + 1 + 2 = 8`.

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes over `A`.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Compute both `max` and `sum` simultaneously in a single pass, then evaluate `(long) N * max - sum` directly.

### Approach
1. Initialize `N = A.length`, `max = Integer.MIN_VALUE`, and `long sum = 0`.
2. Loop `i` from `0` to `N - 1`:
   - If `A[i] > max`, set `max = A[i]`.
   - Add `A[i]` to `sum`.
3. Compute `long result = (long) N * max - sum` and return `(int) result`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int N = A.length;
        int max = Integer.MIN_VALUE;
        long sum = 0;

        for (int i = 0; i < N; i++) {
            if (A[i] > max) {
                max = A[i];
            }
            sum = sum + A[i];
        }

        long result = (long) N * max - sum;
        return (int) result;
    }
}
```

### Dry Run
Input: `A = [2, 4, 1, 3, 2]` ($N = 5$)
| Step | `i` | `A[i]` | `max` | `sum` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `2` | `2` | `2` |
| 2 | `1` | `4` | `4` | `6` |
| 3 | `2` | `1` | `4` | `7` |
| 4 | `3` | `3` | `4` | `10` |
| 5 | `4` | `2` | `4` | `12` |

Result: `5 * 4 - 12 = 20 - 12 = 8`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear scan.
- **Space Complexity:** $O(1)$ — constant extra variables.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `max = A[0]`, `sum = A[0]`, returns `1 * A[0] - A[0] = 0`.
- **Boundary Indices (`0`, `N - 1`):** Maximum at either endpoint is tracked properly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-equal elements (e.g., `[5, 5, 5]`) return `15 - 15 = 0`; casting `(long) N * max` prevents intermediate overflow when $N = 10^6$ and `max = 1000`.

## Key Learnings
- Algebraic simplification ($\sum (\text{max} - A[i]) = N \cdot \text{max} - \sum A[i]$) turns a two-pass loop into a single pass, and casting `(long) N * max` protects against intermediate multiplication overflow.

## Related Problems
- [[Concept - Intro to Arrays]]
- [[Max Min of an Array]]

## When to Apply This Pattern
- Equalization problems where elements can only be incremented (target = `max`) or only decremented (target = `min`).

