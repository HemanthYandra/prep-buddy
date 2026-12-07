---
module: Intermediate Module 1
topic: Lab Session on Prefix Sum & Carry Forward
pattern: Carry Forward
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Leaders in an Array

## Problem Statement
Given an array `A` of $N$ distinct integers, return all **leaders** in left-to-right order. An element `A[i]` is a leader if it is **strictly greater** than every element to its right (`A[i + 1 .. N - 1]`). The rightmost element is always a leader.

## Examples
- **Input:** `A = [16, 17, 4, 3, 5, 2]`
- **Output:** `[17, 5, 2]`
- **Explanation:** `2` has nothing to its right; `5 > 2`; `17 > max(4, 3, 5, 2) = 5`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $1 \le A[i] \le 10^8$.
- **Key Observations:**
  - `A[i]` is strictly greater than all elements to its right **if and only if** `A[i] > max(A[i + 1 .. N - 1])`.
  - Scanning from **right to left** lets us carry forward `maxFromRight` in $O(1)$ space.
  - Because scanning right-to-left discovers leaders in reverse order, reverse the collected list at the end if left-to-right order is required.

## Pattern Recognition
- **Why Carry Forward fits:** The condition depends solely on the suffix maximum `max(A[i + 1 .. N - 1])`, which updates incrementally as `i` moves from `N - 2` down to `0`.

## Brute Force
### Intuition
For every index `i`, scan all elements `j > i` to verify that none is greater than or equal to `A[i]`.

### Approach
1. Initialize an empty `leaders` list.
2. For `i` from `0` to `n - 1`:
   - Assume `isLeader = true`.
   - For `j` from `i + 1` to `n - 1`:
     - If `A[j] >= A[i]`, set `isLeader = false` and `break`.
   - If `isLeader`, add `A[i]` to `leaders`.
3. Return `leaders`.

### Java Code
```java
import java.util.ArrayList;

public class Solution {
    public static ArrayList<Integer> findLeadersBrute(int[] A) {
        int n = A.length;
        ArrayList<Integer> leaders = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            boolean isLeader = true;
            for (int j = i + 1; j < n; j++) {
                if (A[j] >= A[i]) {
                    isLeader = false;
                    break;
                }
            }
            if (isLeader) {
                leaders.add(A[i]);
            }
        }
        return leaders;
    }
}
```

### Dry Run
Input: `A = [16, 17, 4, 3, 5, 2]`
- `i = 0 (16)`: `17 > 16` $\rightarrow$ false
- `i = 1 (17)`: beats `4, 3, 5, 2` $\rightarrow$ add `17`
- `i = 4 (5)`: beats `2` $\rightarrow$ add `5`
- `i = 5 (2)`: rightmost $\rightarrow$ add `2`

### Complexity
- **Time Complexity:** $O(N^2)$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$ auxiliary (excluding output list).

## Optimal
### Intuition
Start from the rightmost element (always a leader), record `maxFromRight = A[n - 1]`, and scan leftwards. Whenever `A[i] > maxFromRight`, `A[i]` is a new leader and updates `maxFromRight`.

### Approach
1. Add `A[n - 1]` to `leaders` and set `maxFromRight = A[n - 1]`.
2. Loop `i` from `n - 2` down to `0`:
   - If `A[i] > maxFromRight`:
     - Add `A[i]` to `leaders`.
     - Update `maxFromRight = A[i]`.
3. Reverse `leaders` in place so the output matches left-to-right order.
4. Return `leaders`.

### Java Code
```java
import java.util.ArrayList;
import java.util.Collections;

public class Solution {
    public static ArrayList<Integer> findLeadersOptimal(int[] A) {
        int n = A.length;
        ArrayList<Integer> leaders = new ArrayList<>();

        int maxFromRight = A[n - 1];
        leaders.add(maxFromRight);

        for (int i = n - 2; i >= 0; i--) {
            if (A[i] > maxFromRight) {
                leaders.add(A[i]);
                maxFromRight = A[i];
            }
        }

        Collections.reverse(leaders);
        return leaders;
    }
}
```

### Dry Run
Input: `A = [16, 17, 4, 3, 5, 2]`
| `i` | `A[i]` | `maxFromRight` | `A[i] > maxFromRight`? | `leaders` (before reverse) |
| :--- | :--- | :--- | :--- | :--- |
| `5` | `2` | `2` | Rightmost default | `[2]` |
| `4` | `5` | `5` | Yes (`5 > 2`) | `[2, 5]` |
| `3` | `3` | `5` | No (`3 <= 5`) | `[2, 5]` |
| `2` | `4` | `5` | No (`4 <= 5`) | `[2, 5]` |
| `1` | `17` | `17` | Yes (`17 > 5`) | `[2, 5, 17]` |
| `0` | `16` | `17` | No (`16 <= 17`) | `[2, 5, 17]` |

After `Collections.reverse(leaders)` $\rightarrow$ `[17, 5, 2]`.

### Complexity
- **Time Complexity:** $O(N)$ — single backward scan plus reversal of at most $N$ elements.
- **Space Complexity:** $O(1)$ auxiliary (output list excluded).

## Edge Cases
- **Strictly decreasing array (`[10, 8, 6, 4, 2]`):** Every element is a leader (all $N$ returned).
- **Strictly increasing array (`[1, 2, 3, 4]`):** Only the last element `[4]` is a leader.
- **Duplicate elements:** Using strict inequality `A[i] > maxFromRight` ensures an element equal to the suffix max is not falsely marked as a leader.

## Key Learnings
- Whenever a property compares `A[i]` against all elements to its right, scanning **right-to-left** converts a suffix check into a single running variable.

## Related Problems
- [[AG Pairs]]
- [[Smallest Subarray with Min and Max]]

## When to Apply This Pattern
- Suffix-max or suffix-min dominance problems where an element's validity depends on everything after it.

