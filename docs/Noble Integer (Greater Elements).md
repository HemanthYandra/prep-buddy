---
track: Intermediate
module: Intermediate Module 2
topic: Contest 1
source: Contest
pattern: Sorting & Carry Forward
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Noble Integer (Greater Elements)

## Problem Statement
Given an integer array `A` of size $N$, determine whether there exists an integer `p` in `A` such that the number of integers in `A` **strictly greater** than `p` is equal to `p`. Return `1` if any such integer exists, otherwise return `-1`.

## Examples
**Example 1:**
- **Input:** `A = [3, 2, 1, 3]`
- **Output:** `1`
- **Explanation:** For `p = 2`, there are two elements strictly greater than `2` (`3` and `3`), so `2` satisfies the condition.

**Example 2:**
- **Input:** `A = [1, 1, 3, 3]`
- **Output:** `-1`
- **Explanation:** `3` has `0` strictly greater elements; `1` has `2` strictly greater elements. No element satisfies the condition.

## Constraints and Observations
- **Constraints:** $1 \le N \le 2 \times 10^5$, $-10^8 \le A[i] \le 10^8$.
- **Key Observations:**
  - Compare with [[Noble Integers]] (which counts *strictly smaller* elements): here we count **strictly greater** elements, and return `1` / `-1` (existence) rather than a count.
  - **Ascending Sort + Right-to-Left Scan:**
    - After sorting `A` ascending, `A[N - 1]` has `0` elements strictly greater than it, so it is noble iff `A[N - 1] == 0`.
    - Scanning right-to-left (`i` from `N - 2` down to `0`), whenever `A[i] != A[i + 1]`, every element at indices `i + 1 .. N - 1` is strictly greater than `A[i]`, giving `greaterCount = N - 1 - i`. Duplicate values share the previous `greaterCount`.
  - **Descending Sort + Left-to-Right Scan (Alternative):**
    - Sorting `A` descending (via sign-flip `A[i] *= -1`, `Arrays.sort(A)`, `A[i] *= -1`) places strictly greater elements to the left of each value's first occurrence, so `count = i` whenever `A[i] != A[i - 1]`.

## Pattern Recognition
- **Why Sorting & Carry Forward fits:** Sorting orders elements monotonically so the suffix length `N - 1 - i` (or prefix index `i` in descending order) gives the strictly-greater count at every distinct boundary in $O(1)$ per element.

## Brute Force
### Intuition
For every element `A[i]`, count how many elements `A[j]` are strictly greater than `A[i]` in a nested loop; if `count == A[i]`, return `1`.

### Approach
1. For `i` from `0` to `n - 1`:
   - Initialize `count = 0`.
   - For `j` from `0` to `n - 1`:
     - If `A[j] > A[i]`, `count++`.
   - If `count == A[i]`, return `1`.
2. Return `-1`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A) {
        int n = A.length;
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) {
                if (A[j] > A[i]) {
                    count++;
                }
            }
            if (count == A[i]) {
                return 1;
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `A = [5, 3, 1, -1, 2, 2, 3]`
- `5`: `0` greater; `3`: `1` greater; `2`: `3` greater (`3, 3, 5`); `1`: `5` greater; `-1`: `6` greater $\rightarrow$ none match, returns `-1`.

### Complexity
- **Time Complexity:** $O(N^2)$ (TLE for $N = 2 \times 10^5$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Sort `A` ascending, check `A[n - 1] == 0`, and scan right-to-left updating `greaterCount = n - 1 - i` only when `A[i] != A[i + 1]`. (Alternatively, sort descending via sign inversion and track `count = i` on `A[i] != A[i - 1]`.)

### Approach
1. Guard empty array (`A.length == 0`) by returning `-1`.
2. Sort `A` in ascending order using `Arrays.sort(A)`.
3. Let `n = A.length`; if `A[n - 1] == 0`, return `1`.
4. Initialize `greaterCount = 0`.
5. Loop `i` from `n - 2` down to `0`:
   - If `A[i] != A[i + 1]`, set `greaterCount = n - 1 - i`.
   - If `A[i] == greaterCount`, return `1`.
6. Return `-1`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    // Approach 1: Ascending Sort + Right-to-Left Scan
    public static int solveOptimal(int[] A) {
        if (A.length == 0) {
            return -1;
        }

        Arrays.sort(A);
        int n = A.length;

        if (A[n - 1] == 0) {
            return 1;
        }

        int greaterCount = 0;
        for (int i = n - 2; i >= 0; i--) {
            if (A[i] != A[i + 1]) {
                greaterCount = n - 1 - i;
            }
            if (A[i] == greaterCount) {
                return 1;
            }
        }
        return -1;
    }

    // Approach 2: Descending Sort (Sign-Flip) + Left-to-Right Scan
    public static int solveDescending(int[] A) {
        if (A.length == 0) {
            return -1;
        }

        for (int i = 0; i < A.length; i++) {
            A[i] = A[i] * -1;
        }
        Arrays.sort(A);
        for (int i = 0; i < A.length; i++) {
            A[i] = A[i] * -1;
        }

        if (A[0] == 0) {
            return 1;
        }

        int count = 0;
        for (int i = 1; i < A.length; i++) {
            if (A[i] != A[i - 1]) {
                count = i;
            }
            if (A[i] == count) {
                return 1;
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `A = [3, 2, 1, 3]` $\rightarrow$ sorted `[1, 2, 3, 3]`, $N = 4$
| `i` | `A[i]` | `A[i] != A[i+1]`? | `greaterCount` | `A[i] == greaterCount`? | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `3` | `3` | Base check | `0` | `3 == 0` (No) | Continue |
| `2` | `3` | No (`3 == 3`) | `0` | `3 == 0` (No) | Continue |
| `1` | `2` | Yes (`2 != 3`) | `4 - 1 - 1 = 2` | **`2 == 2` (Yes)** | **Return `1`** |

### Complexity
- **Time Complexity:** $O(N \log N)$ — dominated by `Arrays.sort(A)` followed by an $O(N)$ linear scan.
- **Space Complexity:** $O(1)$ auxiliary (excluding sorting workspace).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `-1`; `[0]` returns `1`; `[5]` returns `-1`.
- **Maximum element is `0` with duplicates (`[-5, -2, 0, 0]`):** `A[n - 1] == 0` catches this immediately and returns `1`.
- **All elements equal and non-zero (`[2, 2, 2]`):** `greaterCount` stays `0`, returns `-1`.

## Key Learnings
- Distinguish clearly between "elements **greater** than `p`" (`greaterCount = N - 1 - i` scanning right-to-left, returning `1` / `-1`) and "elements **smaller** than `p`" (`smallerCount = i` scanning left-to-right, returning total count).

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]
- [[Noble Integers]]
- [[Noble Integers (Duplicates Allowed)]]

## When to Apply This Pattern
- Rank or greater-than-count queries on static arrays with potential duplicate values.

