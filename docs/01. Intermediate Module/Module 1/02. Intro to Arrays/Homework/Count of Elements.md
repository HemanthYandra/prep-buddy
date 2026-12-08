---
track: Intermediate
module: Intermediate Module 1
topic: Intro to Arrays
source: Homework
pattern: Max Frequency / Complementary Counting
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Count of Elements

## Problem Statement
Given an integer array `A` of size $N$, count and return the number of elements that have **at least one element strictly greater than themselves** in the array.

## Examples
**Example 1:**
- **Input:** `A = [3, 1, 2]`
- **Output:** `2`
- **Explanation:** The maximum element is `3`. Both `1` and `2` have `3 > A[i]`, so the count is `2`.

**Example 2:**
- **Input:** `A = [5, 5, 3]`
- **Output:** `1`
- **Explanation:** The maximum element is `5` (appearing twice). Only `3` has a strictly greater element (`5`), so the count is `1`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^3$, $1 \le A[i] \le 10^9$.
- **Key Observations:**
  - Every element in `A` **except** the maximum element(s) has at least one element strictly greater than itself (namely `max(A)`).
  - Elements equal to `max(A)` have **no** element strictly greater than themselves.
  - Therefore, $\text{answer} = N - \text{count}(\max(A))$.

## Pattern Recognition
- **Why this pattern fits:** Complementary counting around the global maximum avoids comparing every pair $(i, j)$ ($O(N^2)$) and solves the problem in $O(N)$ time and $O(1)$ space.

## Brute Force
### Intuition
For each element `A[i]`, scan the array to check if there exists any `A[j] > A[i]`; if found, increment the answer and move to `i + 1`.

### Approach
1. Initialize `ans = 0`.
2. For `i` from `0` to `N - 1`:
   - Loop `j` from `0` to `N - 1`:
     - If `A[j] > A[i]`, increment `ans` and `break`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        int ans = 0;

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (A[j] > A[i]) {
                    ans++;
                    break;
                }
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = [5, 5, 3]`
- `i = 0 (5)`: no element `> 5`
- `i = 1 (5)`: no element `> 5`
- `i = 2 (3)`: `5 > 3` $\rightarrow$ `ans = 1`.

### Complexity
- **Time Complexity:** $O(N^2)$ — nested scan for each element.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Find the maximum value `max` in `A`, count how many times `max` appears (`count`), and return `N - count`. (Note: Both `max` and `count` can even be tracked in a single pass by resetting `count = 1` whenever a strictly larger `A[i] > max` is found.)

### Approach
1. Initialize `max = Integer.MIN_VALUE` and `N = A.length`.
2. Scan `A` to find the maximum element `max`.
3. Initialize `count = 0` and scan `A` again to count elements equal to `max`.
4. Return `N - count`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A) {
        int max = Integer.MIN_VALUE;
        int N = A.length;

        for (int i = 0; i < N; i++) {
            if (A[i] > max) {
                max = A[i];
            }
        }

        int count = 0;
        for (int i = 0; i < N; i++) {
            if (A[i] == max) {
                count++;
            }
        }

        return N - count;
    }
}
```

### Dry Run
Input: `A = [5, 5, 3]` ($N = 3$)
| Step | Phase | State |
| :--- | :--- | :--- |
| 1 | Find `max` | `max = 5` |
| 2 | Count occurrences of `max` | `count = 2` (indices `0` and `1`) |
| 3 | Subtract from `N` | `3 - 2 = 1` |

### Complexity
- **Time Complexity:** $O(N)$ — two linear scans over `A`.
- **Space Complexity:** $O(1)$ — constant extra variables.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `count = 1`, returns `1 - 1 = 0`.
- **Boundary Indices (`0`, `N - 1`):** Maxima at the start, middle, or end are counted accurately.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** When all elements are equal (e.g., `[4, 4, 4]`), `count == N` and `N - N = 0` is returned.

## Key Learnings
- Complementary counting (`total - count(invalid)`) often simplifies order-based array conditions into an $O(N)$ extrema check.

## Related Problems
- [[Concept - Intro to Arrays]]
- [[Linear Search - Multiple Occurrences]]
- [[Max Min of an Array]]

## When to Apply This Pattern
- Counting elements strictly less than the global maximum (or strictly greater than the global minimum via `N - count(min)`).

