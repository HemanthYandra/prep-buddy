---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Carry Forward (Suffix Max)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Leaders in an Array

## Problem Statement
Given an integer array `A` containing $N$ distinct integers, find and return all **leaders** in the array. An element is a leader if it is **strictly greater** than all elements to its right (the rightmost element is always a leader).

## Examples
**Example 1:**
- **Input:** `A = [16, 17, 4, 3, 5, 2]`
- **Output:** `[17, 5, 2]`
- **Explanation:** `2` is rightmost (leader), `5 > 2` (leader), `3 < 5`, `4 < 5`, `17 > 5` (leader), `16 < 17`.

**Example 2:**
- **Input:** `A = [5, 4]`
- **Output:** `[5, 4]`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^8$, elements are distinct.
- **Key Observations:**
  - Checking every element to the right of `A[i]` takes $O(N^2)$ time.
  - Scanning from **right to left** (`n - 1` down to `0`) and carrying forward `maxFromRight` lets us test whether `A[i]` is strictly greater than all elements to its right in $O(1)$ via `A[i] > maxFromRight`.
  - Collecting leaders right-to-left and reversing them into `result` preserves their original left-to-right order.

## Pattern Recognition
- **Why this pattern fits:** Carrying forward a suffix maximum from right to left reduces suffix comparisons from $O(N^2)$ to $O(N)$ (`Pattern - Carry Forward`).

## Brute Force
### Intuition
For each index `i`, scan all elements `j > i` to verify `A[i] > A[j]`.

### Approach
1. For `i` from `0` to `N - 1`:
   - Assume `isLeader = true`.
   - Loop `j` from `i + 1` to `N - 1`: if `A[j] >= A[i]`, set `isLeader = false` and break.
   - If `isLeader`, record `A[i]`.
2. Return collected leaders.

### Java Code
```java
import java.util.ArrayList;

public class Solution {
    public static int[] solveBrute(int[] A) {
        int n = A.length;
        ArrayList<Integer> list = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            boolean isLeader = true;
            for (int j = i + 1; j < n; j++) {
                if (A[j] >= A[i]) {
                    isLeader = false;
                    break;
                }
            }
            if (isLeader) {
                list.add(A[i]);
            }
        }
        int[] res = new int[list.size()];
        for (int i = 0; i < list.size(); i++) {
            res[i] = list.get(i);
        }
        return res;
    }
}
```

### Dry Run
Input: `A = [16, 17, 4, 3, 5, 2]`
- `17` has no element `> 17` to its right; `5` has only `2` to its right; `2` is rightmost $\rightarrow$ `[17, 5, 2]`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(N)$ for output.

## Optimal
### Intuition
Seed `maxFromRight = A[n - 1]` as the first leader, scan `i` from `n - 2` down to `0`, record `A[i]` whenever `A[i] > maxFromRight` (updating `maxFromRight = A[i]`), and reverse the collected leaders into `result`.

### Approach
1. Guard empty input `A`.
2. Allocate `int[] leaders = new int[n]`, set `count = 0`, `maxFromRight = A[n - 1]`, and `leaders[count++] = maxFromRight`.
3. Loop `i` from `n - 2` down to `0`:
   - If `A[i] > maxFromRight`:
     - `maxFromRight = A[i];`
     - `leaders[count++] = A[i];`
4. Allocate `int[] result = new int[count]` and copy `leaders` in reverse order (`result[i] = leaders[count - 1 - i]`).
5. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int[] A) {
        if (A.length == 0) {
            return new int[0];
        }

        int n = A.length;
        int[] leaders = new int[n];
        int count = 0;

        // The rightmost element is always a leader.
        int maxFromRight = A[n - 1];
        leaders[count++] = maxFromRight;

        // Traverse the array from right to left.
        for (int i = n - 2; i >= 0; i--) {
            if (A[i] > maxFromRight) {
                maxFromRight = A[i];
                leaders[count++] = A[i];
            }
        }

        int[] result = new int[count];
        for (int i = 0; i < count; i++) {
            result[i] = leaders[count - 1 - i];
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [16, 17, 4, 3, 5, 2]`
| Step | `i` | `A[i]` | `maxFromRight` | Leader? | `leaders[0..count-1]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Init | `5` | `2` | `2` | Yes (rightmost) | `[2]` |
| 1 | `4` | `5` | `5` | Yes (`5 > 2`) | `[2, 5]` |
| 2 | `3` | `3` | `5` | No | `[2, 5]` |
| 3 | `2` | `4` | `5` | No | `[2, 5]` |
| 4 | `1` | `17` | `17` | Yes (`17 > 5`) | `[2, 5, 17]` |
| 5 | `0` | `16` | `17` | No | `[2, 5, 17]` |

Reversed into `result`: `[17, 5, 2]`.

### Complexity
- **Time Complexity:** $O(N)$ — one right-to-left scan + one reversal pass of length `count <= N`.
- **Space Complexity:** $O(N)$ — for the temporary `leaders` buffer and `result` array.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns `int[0]` when empty; `[x]` returns `[x]`.
- **Boundary Indices (`0`, `N - 1`):** Strictly increasing array `[1, 2, 3]` returns `[3]`; strictly decreasing `[3, 2, 1]` returns `[3, 2, 1]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Strict inequality (`A[i] > maxFromRight`) ensures equal elements to the right disqualify `A[i]` from being a leader.

## Key Learnings
- Whenever a property depends on "all elements to the right" (or left), carry forward a running suffix (or prefix) extremum.

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[Leaders in an Array]]

## When to Apply This Pattern
- Finding suffix maxima/minima or elements dominating all subsequent elements in an array.

