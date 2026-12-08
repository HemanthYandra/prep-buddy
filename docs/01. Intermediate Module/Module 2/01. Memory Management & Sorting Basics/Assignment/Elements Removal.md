---
track: Intermediate
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
source: Assignment
pattern: Greedy Sorting + Contribution Technique
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Elements Removal

## Problem Statement
Given an integer array `A` of size $N$, you can remove **any single element** from the array in one operation. The **cost** of each operation is the **sum of all elements currently present in the array before the removal**. Find and return the **minimum total cost** required to remove all elements from the array.

## Examples
**Example 1:**
- **Input:** `A = [2, 1]`
- **Output:** `4`
- **Explanation:**
  - Remove `2`: cost = `2 + 1 = 3`, remaining `[1]`.
  - Remove `1`: cost = `1`, remaining `[]`.
  - Total cost = `3 + 1 = 4`.

**Example 2:**
- **Input:** `A = [5]`
- **Output:** `5`

## Constraints and Observations
- **Constraints:** $0 \le N \le 1000$, $1 \le A[i] \le 10^3$.
- **Key Observations:**
  - If we remove elements in order $x_0, x_1, \dots, x_{N-1}$, then $x_0$ is counted in `1` removal, $x_1$ is counted in `2` removals, and in general $x_i$ contributes $(i + 1) \cdot x_i$ to the total cost.
  - By the rearrangement inequality, to **minimize** $\sum_{i=0}^{N-1} (i + 1) \cdot x_i$, we must pair smaller multipliers $(i + 1)$ with **larger values**—meaning we should sort `A` in **descending order** and remove the largest element first.
  - Negating elements (`A[i] = -A[i]`), calling `Arrays.sort(A)`, and restoring signs during the accumulation pass sorts primitive `int[]` in descending order in $O(N \log N)$ time and $O(1)$ auxiliary space. (Watch out if `Integer.MIN_VALUE` could ever appear in `A`, since `-Integer.MIN_VALUE` overflows `int`; here $1 \le A[i] \le 10^3$, so negation is completely safe.)

## Pattern Recognition
- **Why this pattern fits:** Minimizing a weighted sum of deletion steps where earlier-removed items are summed fewer times is a classic greedy sorting + contribution-counting problem.

## Brute Force
### Intuition
Try all $N!$ permutations of removal orders, simulating the remaining array sum at each step and taking the minimum total cost.

### Approach
1. Generate all permutations of indices `0 .. N - 1`.
2. For each permutation, simulate removing elements one by one while summing remaining elements.
3. Return the minimum cost across all permutations.

### Java Code
```java
public class Solution {
    private static int bestCost;

    public static int minCostBrute(int[] A) {
        if (A.length == 0) return 0;
        bestCost = Integer.MAX_VALUE;
        boolean[] used = new boolean[A.length];
        permute(A, used, 0, 0);
        return bestCost;
    }

    private static void permute(int[] A, boolean[] used, int step, int currentCost) {
        if (step == A.length) {
            bestCost = Math.min(bestCost, currentCost);
            return;
        }
        int remainingSum = 0;
        for (int i = 0; i < A.length; i++) {
            if (!used[i]) remainingSum += A[i];
        }
        for (int i = 0; i < A.length; i++) {
            if (!used[i]) {
                used[i] = true;
                permute(A, used, step + 1, currentCost + remainingSum);
                used[i] = false;
            }
        }
    }
}
```

### Dry Run
Input: `A = [2, 1]`
- Order `[2, 1]` $\rightarrow$ cost `(2 + 1) + 1 = 4`
- Order `[1, 2]` $\rightarrow$ cost `(1 + 2) + 2 = 5` $\rightarrow$ minimum is `4`.

### Complexity
- **Time Complexity:** $O(N! \cdot N)$ — factorial explosion.
- **Space Complexity:** $O(N)$ recursion stack.

## Optimal
### Intuition
Sort `A` in descending order so the largest elements are removed earliest and counted the fewest times. At 0-based index `i`, element `A[i]` stays in the array for `i + 1` steps, contributing `(long) A[i] * (i + 1)` to `totalCost`.

### Approach
1. Guard empty array (`A.length == 0`) by returning `0`.
2. Negate every element in `A` (`A[i] = -A[i]`) and sort in ascending order using `Arrays.sort(A)`.
3. Initialize `long totalCost = 0`.
4. Loop `i` from `0` to `A.length - 1`:
   - Restore `A[i] = -A[i]`.
   - Accumulate `totalCost += (long) A[i] * (i + 1)`.
5. Return `(int) totalCost`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int minCost(int[] A) {
        if (A.length == 0) {
            return 0;
        }

        // Negate all elements
        for (int i = 0; i < A.length; i++) {
            A[i] = -A[i];
        }

        // Sort in ascending order
        Arrays.sort(A);

        // Restore original values in descending order and accumulate cost
        long totalCost = 0;

        for (int i = 0; i < A.length; i++) {
            A[i] = -A[i];
            totalCost += (long) A[i] * (i + 1);
        }

        return (int) totalCost;
    }
}
```

### Dry Run
Input: `A = [4, 6, 1]`
| Step | Phase / `i` | `A[i]` (Restored) | Multiplier `(i + 1)` | Contribution | `totalCost` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sort | Negated + Sorted | `[-6, -4, -1]` | — | — | `0` |
| 1 | `0` | `6` | `1` | `6 * 1 = 6` | `6` |
| 2 | `1` | `4` | `2` | `4 * 2 = 8` | `14` |
| 3 | `2` | `1` | `3` | `1 * 3 = 3` | `17` |

### Complexity
- **Time Complexity:** $O(N \log N)$ — dominated by `Arrays.sort(A)`.
- **Space Complexity:** $O(1)$ auxiliary space (in-place sign-flip sort).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[5]` returns `5 * 1 = 5`.
- **Boundary Indices (`0`, `N - 1`):** Largest element gets multiplier `1`; smallest element gets multiplier `N`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max cost for $N = 1000, A[i] = 1000$ is $1000 \times \frac{1000 \times 1001}{2} \approx 5 \times 10^8$, safely within `int`; duplicate/all-equal elements work identically.

## Key Learnings
- Each element's total contribution equals its value multiplied by how many removal rounds it survives (`i + 1` in descending order); to sort primitive `int[]` descending in $O(1)$ extra space when values are bounded away from `Integer.MIN_VALUE`, negate $\rightarrow$ `Arrays.sort()` $\rightarrow$ restore signs while accumulating.

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]
- [[Sum of All Subarrays]]

## When to Apply This Pattern
- Greedy scheduling/removal cost problems where earlier actions reduce future recurring costs on remaining elements.

