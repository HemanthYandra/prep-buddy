---
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
pattern: Sliding Window & Expand Around Zero
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Longest Consecutive Ones (Replace One 0)

## Problem Statement
Given a binary string `A` (or binary array) of length $N$ consisting of `'0'`s and `'1'`s, you may replace **at most one** `'0'` with `'1'`. Return the maximum length of a contiguous segment of `'1'`s achievable.

## Examples
- **Input:** `A = "11011011"`
- **Output:** `5`
- **Explanation:** Replacing `'0'` at index `2` gives `"11111011"`, which has a run of `5` consecutive `'1'`s (`[0..4]`).

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $A[i] \in \{'0', '1'\}$.
- **Key Observations:**
  - Replacing at most one `'0'` is equivalent to finding the **longest contiguous window containing at most one `'0'`** (`zeroCount <= 1`).
  - Equivalently, for each `'0'` at index `i`, replacing it merges `l` consecutive `'1'`s immediately to its left and `r` consecutive `'1'`s immediately to its right into a run of length `l + r + 1`.
  - Both **Expand Around Every Zero** and **Sliding Window** achieve $O(N)$ time and $O(1)$ space.

## Pattern Recognition
- **Why Sliding Window / Expand Around Zero fits:** Both maintain a linear scan in $O(N)$ time and $O(1)$ auxiliary space by exploiting contiguous runs of `'1'`s.

## Brute Force
### Intuition
Compute the longest run of `'1'`s as-is, and then for every `'0'` index `i`, temporarily set `arr[i] = '1'`, scan the full array for the longest `'1'` run, update `maxLen`, and restore `arr[i] = '0'`.

### Approach
1. Convert `A` to `char[] arr` and find the initial longest run of `'1'`s.
2. For each `i` from `0` to `n - 1`:
   - If `arr[i] == '0'`: set `arr[i] = '1'`, scan `0 .. n - 1` for max consecutive `'1'`s, update `maxLen`, and restore `arr[i] = '0'`.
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
                arr[i] = '1';
                count = 0;
                for (int j = 0; j < n; j++) {
                    if (arr[j] == '1') {
                        count++;
                        maxLen = Math.max(maxLen, count);
                    } else {
                        count = 0;
                    }
                }
                arr[i] = '0';
            }
        }
        return maxLen;
    }
}
```

### Dry Run
Input: `A = "1101"`
- Initial max run: `2` (`"11"`).
- Flip index `2` (`'0' -> '1'`): `"1111"` $\rightarrow$ max run `4`.

### Complexity
- **Time Complexity:** $O(N^2)$ — up to $N$ zeros, each triggering an $O(N)$ scan.
- **Space Complexity:** $O(N)$ for `char[] arr`.

## Better
### Intuition
Precompute `leftRun[i]` (consecutive `'1'`s immediately left of `i`) and `rightRun[i]` (consecutive `'1'`s immediately right of `i`), then evaluate `leftRun[i] + rightRun[i] + 1` at every `'0'` in $O(1)$.

### Approach
1. Build `leftRun` (`0 .. n-1`) and `rightRun` (`n-1 .. 0`).
2. Compute initial longest `'1'` run in `maxLen`.
3. For each `'0'` at `i`, update `maxLen = Math.max(maxLen, leftRun[i] + rightRun[i] + 1)`.
4. Return `maxLen`.

### Java Code
```java
public class Solution {
    public static int solveBetter(String A) {
        int n = A.length();
        int[] leftRun = new int[n];
        int[] rightRun = new int[n];

        for (int i = 1; i < n; i++) {
            if (A.charAt(i - 1) == '1') {
                leftRun[i] = leftRun[i - 1] + 1;
            }
        }
        for (int i = n - 2; i >= 0; i--) {
            if (A.charAt(i + 1) == '1') {
                rightRun[i] = rightRun[i + 1] + 1;
            }
        }

        int maxLen = 0;
        int count = 0;
        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '1') {
                count++;
                maxLen = Math.max(maxLen, count);
            } else {
                count = 0;
                maxLen = Math.max(maxLen, leftRun[i] + rightRun[i] + 1);
            }
        }
        return maxLen;
    }
}
```

### Dry Run
Input: `A = "11011"`
- At `i = 2` (`'0'`): `leftRun[2] = 2`, `rightRun[2] = 2` $\rightarrow$ `2 + 2 + 1 = 5`.

### Complexity
- **Time Complexity:** $O(N)$.
- **Space Complexity:** $O(N)$ for `leftRun` and `rightRun`.

## Optimal
### Approach A: Expand Around Every Zero ($O(N)$ Time, $O(1)$ Space)
#### Intuition
Instead of storing `leftRun` and `rightRun` arrays, iterate through the string and, at every `'0'`, walk left (`j = i - 1`) to count consecutive `'1'`s (`l`) and walk right (`j = i + 1`) to count consecutive `'1'`s (`r`). Because each contiguous block of `'1'`s is bordered by at most two `'0'`s (one on its left, one on its right), each `'1'` is visited at most twice overall—guaranteeing $O(N)$ total time.

#### Approach
1. Scan `A` once to find the longest existing run of `'1'`s in `maxLen` (handles the case where no `'0'` exists).
2. Loop `i` from `0` to `n - 1`:
   - If `A.charAt(i) == '0'`:
     - Count consecutive `'1'`s immediately left of `i` into `l`.
     - Count consecutive `'1'`s immediately right of `i` into `r`.
     - Update `maxLen = Math.max(maxLen, l + r + 1)`.
3. Return `maxLen`.

#### Java Code
```java
public class Solution {
    public static int solveExpandAroundZero(String A) {
        int n = A.length();
        int maxLen = 0;
        int count = 0;

        // Longest run of 1s in the original string
        for (int i = 0; i < n; i++) {
            if (A.charAt(i) == '1') {
                count++;
                maxLen = Math.max(maxLen, count);
            } else {
                count = 0;
            }
        }

        // Expand left and right from every zero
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

                int currentLen = l + r + 1;
                maxLen = Math.max(maxLen, currentLen);
            }
        }
        return maxLen;
    }
}
```

#### Dry Run
Input: `A = "110111011"`
| Zero Index `i` | Left `1`s (`l`) | Right `1`s (`r`) | `currentLen = l + r + 1` | `maxLen` |
| :--- | :--- | :--- | :--- | :--- |
| `2` | `2` (`"11"`) | `3` (`"111"`) | `2 + 3 + 1 = 6` | `6` |
| `6` | `3` (`"111"`) | `2` (`"11"`) | `3 + 2 + 1 = 6` | `6` |

#### Complexity
- **Time Complexity:** $O(N)$ — each maximal block of `'1'`s is traversed at most twice (once from its left `'0'`, once from its right `'0'`).
- **Space Complexity:** $O(1)$.

---

### Approach B: Sliding Window ($O(N)$ Time, $O(1)$ Space)
#### Intuition
Maintain a contiguous window `[left .. right]` containing at most one `'0'`. Whenever `zeroCount > 1`, advance `left` until `zeroCount <= 1`, and update `maxLen` with `right - left + 1`.

#### Approach
1. Initialize `left = 0`, `zeroCount = 0`, `maxLen = 0`.
2. Loop `right` from `0` to `n - 1`:
   - If `A.charAt(right) == '0'`, `zeroCount++`.
   - While `zeroCount > 1`: if `A.charAt(left) == '0'`, `zeroCount--`; `left++`.
   - Update `maxLen = Math.max(maxLen, right - left + 1)`.
3. Return `maxLen`.

#### Java Code
```java
public class Solution {
    public static int solveSlidingWindow(String A) {
        int n = A.length();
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
            maxLen = Math.max(maxLen, right - left + 1);
        }
        return maxLen;
    }
}
```

#### Dry Run
Input: `A = "11011"`
| `right` | `A[right]` | `zeroCount` (after shrink) | `left` | Window Size | `maxLen` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `'1'` | `0` | `0` | `1` | `1` |
| `1` | `'1'` | `0` | `0` | `2` | `2` |
| `2` | `'0'` | `1` | `0` | `3` | `3` |
| `3` | `'1'` | `1` | `0` | `4` | `4` |
| `4` | `'1'` | `1` | `0` | `5` | `5` |

#### Complexity
- **Time Complexity:** $O(N)$ — `right` and `left` each advance at most $N$ times.
- **Space Complexity:** $O(1)$.

## Edge Cases
- **All `'1'`s (`"1111"`):** `solveExpandAroundZero` captures `4` in its initial scan; `solveSlidingWindow` keeps `zeroCount = 0` and returns `4`.
- **All `'0'`s (`"0000"`):** Both return `1`.

## Key Learnings
- Both **Expand Around Every Zero** (`l + r + 1`) and **Sliding Window** (`right - left + 1`) run in $O(N)$ time and $O(1)$ space. Expand Around Zero thinks point-wise around each separator (`'0'`), while Sliding Window maintains a valid window invariant (`zeroCount <= 1`).

## Related Problems
- [[Longest Consecutive Ones (Swap One 0)]]
- [[Max Sum Subarray of Size K]]

## When to Apply This Pattern
- Finding the longest contiguous subarray/substring subject to a budget of at most $K$ flips/replacements.

