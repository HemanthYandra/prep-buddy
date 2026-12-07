---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Homework
pattern: Fixed-Size Sliding Window
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Minimum Swaps

## Problem Statement
Given an integer array `A` of size $N$ and an integer `B`, find and return the **minimum number of swaps** (between any two elements, not necessarily adjacent) required to bring **all elements less than or equal to `B` together** in one contiguous block.

## Examples
**Example 1:**
- **Input:** `A = [1, 12, 10, 3, 14, 10, 5]`, `B = 8`
- **Output:** `2`
- **Explanation:** There are `K = 3` elements `<= 8` (`1, 3, 5`). A window of length `3` has at least `2` "bad" elements (`> 8`), so `2` swaps suffice (e.g., swapping `12` with `3` and `10` with `5`).

**Example 2:**
- **Input:** `A = [5, 17, 100, 11]`, `B = 20`
- **Output:** `1`
- **Explanation:** `K = 3` elements `<= 20` (`5, 17, 11`). Window `[5, 17, 100]` has `1` bad element (`100`), requiring `1` swap (`100` with `11`).

## Constraints and Observations
- **Constraints:** $1 \le \text{length}(A) \le 10^5$, $-10^9 \le A[i], B \le 10^9$.
- **Key Observations:**
  - Let `K` be the total count of "good" elements (`A[i] <= B`) in `A`. When all good elements are grouped together, they occupy **some contiguous subarray of length `K`**.
  - For any candidate window of length `K`, the number of swaps needed to fill that window entirely with good elements equals the count of **"bad" elements (`A[j] > B`)** currently inside that window (each bad element inside is swapped 1-for-1 with a good element outside).
  - Therefore, the problem reduces to finding a fixed-size window of length `K` with the **minimum number of bad elements**.

## Pattern Recognition
- **Why this pattern fits:** Counting total qualifying elements (`K`) fixes the target contiguous block size, turning a global rearrangement problem into `Pattern - Fixed-Size Sliding Window` over bad-element counts.

## Brute Force
### Intuition
Count `K` (elements `<= B`), then for every window of length `K` count how many elements exceed `B`, returning the minimum count.

### Approach
1. Count `K = count(A[i] <= B)`. If `K <= 1`, return `0`.
2. Initialize `minSwaps = K`.
3. For `s` from `0` to `N - K`:
   - Count `bad` elements (`A[j] > B`) in `A[s .. s + K - 1]`.
   - `minSwaps = Math.min(minSwaps, bad)`.
4. Return `minSwaps`.

### Java Code
```java
public class Solution {
    public static int solveBrute(int[] A, int B) {
        int n = A.length;
        int k = 0;
        for (int x : A) {
            if (x <= B) k++;
        }
        if (k <= 1) return 0;

        int minSwaps = k;
        for (int s = 0; s <= n - k; s++) {
            int bad = 0;
            for (int j = s; j < s + k; j++) {
                if (A[j] > B) bad++;
            }
            minSwaps = Math.min(minSwaps, bad);
        }
        return minSwaps;
    }
}
```

### Dry Run
Input: `A = [1, 12, 10, 3, 14, 10, 5]`, `B = 8` (`k = 3`)
- `[1, 12, 10]` has `2` bad elements (`12, 10`); no length-3 window has fewer than `2` bad elements $\rightarrow$ `2`.

### Complexity
- **Time Complexity:** $O(N \cdot K)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Count `K` good elements (`A[i] <= B`). Build the first window `[0, K - 1]` counting `bad` elements (`A[i] > B`), set `minSwaps = bad`, and slide the window across the array incrementing `bad` when `A[e] > B` enters and decrementing `bad` when `A[s - 1] > B` leaves.

### Approach
1. Count `K` elements where `A[i] <= B`. If `K == 0`, return `0`.
2. Count `bad` elements (`A[i] > B`) in the first window `[0, K - 1]` and set `minSwaps = bad`.
3. Set `s = 1` and `e = K`.
4. While `e < A.length`:
   - If `A[e] > B`, `bad++`.
   - If `A[s - 1] > B`, `bad--`.
   - `minSwaps = Math.min(minSwaps, bad)`.
   - Increment `s` and `e`.
5. Return `minSwaps`.

### Java Code
```java
public class Solution {
    public static int solve(int[] A, int B) {
        // Count the number of elements
        // less than or equal to B.
        int K = 0;
        for (int i = 0; i < A.length; i++) {
            if (A[i] <= B) {
                K++;
            }
        }

        // If there are no such elements,
        // no swaps are required.
        if (K == 0) {
            return 0;
        }

        // Step 1: Build the first window of size K
        // and count the bad elements in it.
        int i = 0;
        int bad = 0;
        while (i < K) {
            if (A[i] > B) {
                bad++;
            }
            i++;
        }

        // Step 2: Initialize the minimum swaps
        // using the bad count of the first window.
        int minSwaps = bad;

        // Step 3: Slide the window one element
        // at a time and update the bad count.
        int s = 1;
        int e = K;
        while (e < A.length) {
            if (A[e] > B) {
                bad++;
            }
            if (A[s - 1] > B) {
                bad--;
            }

            minSwaps = Math.min(minSwaps, bad);

            s++;
            e++;
        }

        return minSwaps;
    }
}
```

### Dry Run
Input: `A = [1, 12, 10, 3, 14, 10, 5]`, `B = 8` (`K = 3`)
| Step | Window `[s, e]` | Elements | `bad` (`> 8`) | `minSwaps` |
| :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 2]` | `[1, 12, 10]` | `2` | `2` |
| 1 | `[1, 3]` | `[12, 10, 3]` | `2` | `2` |
| 2 | `[2, 4]` | `[10, 3, 14]` | `2` | `2` |
| 3 | `[3, 5]` | `[3, 14, 10]` | `2` | `2` |
| 4 | `[4, 6]` | `[14, 10, 5]` | `2` | `2` |

### Complexity
- **Time Complexity:** $O(N)$ — one pass to count `K` + one pass to slide the window of size `K`.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`K == 0` or `K == 1` or `N = 1`):** `K == 0` returns `0` immediately; `K == 1` has `bad == 0` in the window containing that single element and returns `0`.
- **Boundary Indices (`K == N`):** All elements satisfy `A[i] <= B`, so `bad == 0` and `0` swaps are returned.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Comparisons `A[i] <= B` and `A[i] > B` avoid arithmetic altogether, so $-10^9 \le A[i], B \le 10^9$ cannot overflow.

## Key Learnings
- Whenever a problem asks for the minimum swaps to group all elements matching a condition together, count the total matching elements `K` first—that count gives you the **fixed window size** for a sliding window.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Longest Consecutive Ones (Swap One 0)]]
- [[Pattern - Fixed-Size Sliding Window]]

## When to Apply This Pattern
- Minimum swaps to group all elements `<= B` (or all `1`s in a binary array) into a contiguous subarray.

