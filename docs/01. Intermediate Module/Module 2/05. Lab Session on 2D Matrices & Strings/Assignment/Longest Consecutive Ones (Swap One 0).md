---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
pattern: Sliding Window & Expand Around Zero
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Longest Consecutive Ones (Swap One 0)

## Problem Statement
Given a binary string `A` of length $N$ consisting of `'0'`s and `'1'`s, you may **swap** at most one `'0'` with an existing `'1'`. Return the maximum length of a contiguous segment of `'1'`s that can be formed.

## Examples
- **Input:** `A = "110111011"`
- **Output:** `6`
- **Explanation:** Total `'1'`s is `7`. Around index `2` (`'0'`), there are `l = 2` ones on the left and `r = 3` ones on the right; swapping index `2` with a `'1'` from index `7` or `8` yields `min(2 + 3 + 1, 7) = 6` consecutive `'1'`s.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $A[i] \in \{'0', '1'\}$.
- **Key Observations:**
  - Unlike replacement, a swap **moves** an existing `'1'` into the `'0'` slot, so the total count of `'1'`s across the entire string (`totalOnes`) never increases.
  - Thus, for any `'0'` expanded with `l + r + 1` or any sliding window `[left .. right]` with at most one `'0'`, the resulting consecutive `'1'` length cannot exceed `totalOnes`:
    $$\text{candidate} = \min(l + r + 1,\; \text{totalOnes}) \quad \text{or} \quad \min(\text{windowSize},\; \text{totalOnes})$$
  - Both **Expand Around Every Zero** and **Sliding Window** achieve $O(N)$ time and $O(1)$ space.

## Pattern Recognition
- **Why Sliding Window / Expand Around Zero fits:** Both merge adjacent `'1'` runs across at most one `'0'` in $O(N)$ time and $O(1)$ space while capping the merged run at `totalOnes`.

## Brute Force
### Intuition
Try every pair `(i, j)` where `arr[i] == '0'` and `arr[j] == '1'`, swap them, scan the entire array for the longest run of `'1'`s, update `maxLen`, and swap back.

### Approach
1. Compute `totalOnes` and initial longest run of `'1'`s.
2. For each `i` (`0 .. n - 1`) with `arr[i] == '0'`:
   - For each `j` (`0 .. n - 1`) with `arr[j] == '1'`:
     - Swap `arr[i]` and `arr[j]`, scan `0 .. n - 1` for longest `'1'` run, update `maxLen`, and swap back.
3. Return `maxLen`.

### Java Code
```java
public class Solution {
    public static int solveBrute(String A) {
        int n = A.length();
        char[] arr = A.toCharArray();
        int maxLen = 0;
        int count = 0;

        for (int i = 0; i < n; i++) {
            if (arr[i] == '1') {
                count++;
                maxLen = Math.max(maxLen, count);
            } else {
                count = 0;
            }
        }

        for (int i = 0; i < n; i++) {
            if (arr[i] == '0') {
                for (int j = 0; j < n; j++) {
                    if (arr[j] == '1') {
                        char tmp = arr[i];
                        arr[i] = arr[j];
                        arr[j] = tmp;

                        count = 0;
                        for (int k = 0; k < n; k++) {
                            if (arr[k] == '1') {
                                count++;
                                maxLen = Math.max(maxLen, count);
                            } else {
                                count = 0;
                            }
                        }

                        tmp = arr[i];
                        arr[i] = arr[j];
                        arr[j] = tmp;
                    }
                }
            }
        }
        return maxLen;
    }
}
```

### Dry Run
Input: `A = "101"` (`totalOnes = 2`)
- Swap index `1` (`'0'`) and index `2` (`'1'`) $\rightarrow$ `"110"`, max run `2` (`min(3, 2) = 2`).

### Complexity
- **Time Complexity:** $O(N^3)$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(N)$.

## Better
### Intuition
Precompute `leftRun[i]` and `rightRun[i]` around every index `i`, find the longest existing run of `'1'`s, and for each `'0'` evaluate `Math.min(leftRun[i] + rightRun[i] + 1, totalOnes)`.

### Approach
1. Count `totalOnes` and find the longest existing run of `'1'`s in `maxLen`.
2. Build `leftRun` and `rightRun` arrays of size `n`.
3. For each `'0'` at `i`, update `maxLen = Math.max(maxLen, Math.min(leftRun[i] + rightRun[i] + 1, totalOnes))`.
4. Return `maxLen`.

### Java Code
```java
public class Solution {
    public static int solveBetter(String A) {
        int n = A.length();
        int totalOnes = 0;
        int maxLen = 0;
        int count = 0;

        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '1') {
                totalOnes++;
                count++;
                maxLen = Math.max(maxLen, count);
            } else {
                count = 0;
            }
        }
        if (totalOnes == n) return n;

        int[] leftRun = new int[n];
        int[] rightRun = new int[n];
        for (int i = 1; i < n; i++) {
            if (A.charAt(i - 1) == '1') leftRun[i] = leftRun[i - 1] + 1;
        }
        for (int i = n - 2; i >= 0; i--) {
            if (A.charAt(i + 1) == '1') rightRun[i] = rightRun[i + 1] + 1;
        }

        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '0') {
                int candidate = Math.min(leftRun[i] + rightRun[i] + 1, totalOnes);
                maxLen = Math.max(maxLen, candidate);
            }
        }
        return maxLen;
    }
}
```

### Dry Run
Input: `A = "110111011"` (`totalOnes = 7`)
- At `i = 2`: `min(2 + 3 + 1, 7) = 6`.

### Complexity
- **Time Complexity:** $O(N)$.
- **Space Complexity:** $O(N)$.

## Optimal
### Approach A: Expand Around Every Zero ($O(N)$ Time, $O(1)$ Space)
#### Intuition
Count `totalOnes` first. For every `'0'` at index `i`, count consecutive `'1'`s immediately to its left (`l`) and immediately to its right (`r`). Swapping this `'0'` with an available `'1'` bridges both runs into `l + r + 1` consecutive `'1'`s, capped by `totalOnes` because no new `'1'` is created.

#### Approach
1. Count `totalOnes` across `A`.
2. If `totalOnes == n`, return `n`; if `totalOnes == 0`, return `0`.
3. Initialize `maxLen = 0`.
4. Loop `i` from `0` to `n - 1`:
   - If `A.charAt(i) == '0'`:
     - Count consecutive `'1'`s immediately left of `i` into `l`.
     - Count consecutive `'1'`s immediately right of `i` into `r`.
     - Compute `currentLen = Math.min(l + r + 1, totalOnes)`.
     - Update `maxLen = Math.max(maxLen, currentLen)`.
5. Return `maxLen`.

#### Java Code
```java
public class Solution {
    public static int solveExpandAroundZero(String A) {
        int n = A.length();

        int totalOnes = 0;
        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '1') {
                totalOnes++;
            }
        }

        if (totalOnes == n) {
            return n;
        }
        if (totalOnes == 0) {
            return 0;
        }

        int maxLen = 0;
        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '0') {
                int l = 0;
                int j = i - 1;
                while (j >= 0 && A.charAt(j) == '1') {
                    l++;
                    j--;
                }

                int r = 0;
                j = i + 1;
                while (j < n && A.charAt(j) == '1') {
                    r++;
                    j++;
                }

                int currentLen = Math.min(l + r + 1, totalOnes);
                maxLen = Math.max(maxLen, currentLen);
            }
        }
        return maxLen;
    }
}
```

#### Dry Run
Input: `A = "110111011"` (`totalOnes = 7`)
| Zero Index `i` | Left `1`s (`l`) | Right `1`s (`r`) | `min(l + r + 1, totalOnes)` | `maxLen` |
| :--- | :--- | :--- | :--- | :--- |
| `2` | `2` | `3` | `min(6, 7) = 6` | `6` |
| `6` | `3` | `2` | `min(6, 7) = 6` | `6` |

#### Complexity
- **Time Complexity:** $O(N)$ — counting `totalOnes` takes $O(N)$, and each maximal group of consecutive `'1'`s is traversed at most twice across all inner `while` loops.
- **Space Complexity:** $O(1)$.

---

### Approach B: Sliding Window ($O(N)$ Time, $O(1)$ Space)
#### Intuition
Count `totalOnes` first, then slide `[left .. right]` keeping `zeroCount <= 1` and updating `maxLen = Math.max(maxLen, Math.min(right - left + 1, totalOnes))`.

#### Approach
1. Count `totalOnes` in `A`; if `totalOnes == 0`, return `0`.
2. Initialize `left = 0`, `zeroCount = 0`, `maxLen = 0`.
3. For `right` from `0` to `n - 1`:
   - If `A.charAt(right) == '0'`, `zeroCount++`.
   - While `zeroCount > 1`: if `A.charAt(left) == '0'`, `zeroCount--`; `left++`.
   - Update `maxLen = Math.max(maxLen, Math.min(right - left + 1, totalOnes))`.
4. Return `maxLen`.

#### Java Code
```java
public class Solution {
    public static int solveSlidingWindow(String A) {
        int n = A.length();
        int totalOnes = 0;
        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '1') {
                totalOnes++;
            }
        }
        if (totalOnes == 0) return 0;

        int left = 0;
        int zeroCount = 0;
        int maxLen = 0;

        for (int right = 0; right < n; right++) {
            if (A.charAt(right) == '0') {
                zeroCount++;
            }
            while (zeroCount > 1) {
                if (A.charAt(left) == '0') {
                    zeroCount--;
                }
                left++;
            }
            int windowSize = right - left + 1;
            maxLen = Math.max(maxLen, Math.min(windowSize, totalOnes));
        }
        return maxLen;
    }
}
```

#### Dry Run
Input: `A = "11011"` (`totalOnes = 4`)
- Full window `[0..4]` has size `5` and `1` zero $\rightarrow$ `min(5, 4) = 4` (since only `4` ones exist in total).

#### Complexity
- **Time Complexity:** $O(N)$.
- **Space Complexity:** $O(1)$.

## Edge Cases
- **All `'0'`s (`"000"`):** `totalOnes == 0` $\rightarrow$ returns `0` (no `'1'` available to swap).
- **All `'1'`s (`"111"`):** `totalOnes == n` $\rightarrow$ returns `3`.
- **Single `'0'` surrounded by `'1'`s (`"11011"`):** Total `'1'`s is `4`, so swapping one `'0'` with an end `'1'` still yields at most `4` consecutive `'1'`s.

## Key Learnings
- Swapping preserves the total pool of `'1'`s (`totalOnes`), so `Math.min(l + r + 1, totalOnes)` (or `Math.min(windowSize, totalOnes)`) prevents overcounting when a `'1'` must be borrowed from elsewhere.

## Related Problems
- [[Longest Consecutive Ones (Replace One 0)]]

## When to Apply This Pattern
- Sliding-window or run-merging problems where moving/swapping elements keeps total item count bounded.