---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Homework
pattern: Kadane's Algorithm (Binary Gain Transformation)
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Flip

## Problem Statement
Given a binary string `A` of length $N$ containing `'0'` and `'1'`, choose at most one contiguous range `[L, R]` ($1 \le L \le R \le N$, 1-indexed) and flip every bit in it (`'0' -> '1'`, `'1' -> '0'`) to **maximize the total number of `'1'`s** in `A`. Return `[L, R]` (choosing the **lexicographically smallest** pair on ties), or an empty array `[]` if no flip can increase the count of `'1'`s.

## Examples
**Example 1:**
- **Input:** `A = "010"`
- **Output:** `[1, 1]`
- **Explanation:** Both `[1, 1]` (`"110"`) and `[1, 3]` (`"101"`) yield two `'1'`s; `[1, 1]` is lexicographically smaller.

**Example 2:**
- **Input:** `A = "111"`
- **Output:** `[]`
- **Explanation:** Already all `'1'`s; flipping any non-empty range strictly decreases the count of `'1'`s.

**Example 3:**
- **Input:** `A = "110000111001"`
- **Output:** `[3, 6]`
- **Explanation:** Flipping `"0000"` at indices `3..6` increases total `'1'`s from `6` to `10` (net gain `+4`).

## Constraints and Observations
- **Constraints:** $1 \le \text{length}(A) \le 10^5$.
- **Key Observations:**
  - Flipping a range `[L, R]` changes the total count of `'1'`s by `(# of '0's in [L, R]) - (# of '1's in [L, R])`.
  - Mapping `'0' -> +1` and `'1' -> -1` reduces the problem directly to finding the **maximum-sum contiguous subarray** using **Kadane's Algorithm**!
  - **Lexicographical tie-breaking:** Updating `ans = [l + 1, r + 1]` only on **strict inequality** (`curr_sum > max_sum`) ensures that:
    1. Equal gains occurring later (`L_2 > L_1`) never overwrite an earlier start `L_1`.
    2. Extending an existing window with net-zero gain (`curr_sum == max_sum`, `R_2 > R_1`) never overwrites the shorter `R_1`.
  - Also keep `curr_sum >= 0` (resetting only when `curr_sum < 0`, **not** `<= 0`) so a prefix with net gain `0` followed by `+1` keeps the smaller starting index `l`.

## Pattern Recognition
- **Why this pattern fits:** Transforming binary flips into `+1 / -1` net-gain contributions turns a range-flip optimization into standard 1D Kadane's algorithm in $O(N)$ time and $O(1)$ space.

## Brute Force
### Intuition
Try every pair `(L, R)` ($0 \le L \le R < N$), count the net gain `zeros - ones` inside `[L, R]`, and record the lexicographically first pair with the highest positive gain.

### Approach
1. Initialize `maxGain = 0`, `bestL = -1`, `bestR = -1`.
2. Loop `L` from `0` to `N - 1`:
   - Initialize `gain = 0`.
   - Loop `R` from `L` to `N - 1`:
     - `gain += (A.charAt(R) == '0') ? 1 : -1`.
     - If `gain > maxGain`, update `maxGain = gain`, `bestL = L + 1`, `bestR = R + 1`.
3. If `maxGain == 0`, return `new int[0]`; else return `new int[]{bestL, bestR}`.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(String A) {
        int n = A.length();
        int maxGain = 0;
        int bestL = -1, bestR = -1;

        for (int L = 0; L < n; L++) {
            int gain = 0;
            for (int R = L; R < n; R++) {
                gain += (A.charAt(R) == '0') ? 1 : -1;
                if (gain > maxGain) {
                    maxGain = gain;
                    bestL = L + 1;
                    bestR = R + 1;
                }
            }
        }

        return (maxGain == 0) ? new int[0] : new int[]{bestL, bestR};
    }
}
```

### Dry Run
Input: `A = "010"`
- `(0, 0)`: `gain = 1` $\rightarrow$ `maxGain = 1`, `[1, 1]`.
- `(0, 2)`: `gain = 1` (not `> 1`) $\rightarrow$ keeps `[1, 1]`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Treat `'0'` as `+1` and `'1'` as `-1`, and run Kadane's algorithm maintaining window bounds `[l, r]`. Update `ans = [l + 1, r + 1]` only when `curr_sum > max_sum`, and reset `curr_sum = 0, l = r = i + 1` only when `curr_sum < 0`.

### Approach
1. Initialize `l = 0`, `r = 0`, `curr_sum = 0`, `max_sum = 0`, `ans = new int[2]`.
2. Loop `i` from `0` to `n - 1`:
   - If `A.charAt(i) == '1'`, `curr_sum -= 1`; else `curr_sum += 1`.
   - If `curr_sum > max_sum`:
     - `max_sum = curr_sum;`
     - `ans[0] = l + 1;`
     - `ans[1] = r + 1;`
   - If `curr_sum < 0`:
     - `curr_sum = 0;`
     - `l = i + 1;`
     - `r = i + 1;`
   - Else:
     - `r += 1;`
3. If `max_sum == 0`, return `new int[0]`; else return `ans`.

### Java Code
```java
public class Solution {
    public static int[] solve(String A) {
        int n = A.length();

        int l = 0;
        int r = 0;

        int curr_sum = 0;
        int max_sum = 0;

        int[] ans = new int[2];

        for (int i = 0; i < n; i++) {
            char ch = A.charAt(i);

            if (ch == '1') {
                curr_sum -= 1;
            } else {
                curr_sum += 1;
            }

            if (curr_sum > max_sum) {
                max_sum = curr_sum;
                ans[0] = l + 1;
                ans[1] = r + 1;
            }

            if (curr_sum < 0) {
                curr_sum = 0;
                l = i + 1;
                r = i + 1;
            } else {
                r += 1;
            }
        }

        if (max_sum == 0) {
            return new int[0];
        } else {
            return ans;
        }
    }
}
```

### Dry Run
Input: `A = "010"` (`val = [+1, -1, +1]`)
| `i` | `ch` | `curr_sum` | `curr_sum > max_sum`? | `ans` (1-indexed) | `curr_sum < 0`? | `[l, r]` after step |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `'0'` | `1` | Yes (`1 > 0`) | `[1, 1]` | No | `[0, 1]` |
| `1` | `'1'` | `0` | No (`0 > 1` false) | `[1, 1]` | No | `[0, 2]` |
| `2` | `'0'` | `1` | No (`1 > 1` false) | `[1, 1]` | No | `[0, 3]` |

`max_sum = 1 > 0` $\rightarrow$ returns `[1, 1]`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear scan over string `A`.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `"0"` returns `[1, 1]`; `"1"` has `max_sum = 0` and returns `[]`.
- **Boundary Indices (`1`, `N`):** 1-based conversion `l + 1` and `r + 1` maps `0 .. N - 1` cleanly to `1 .. N`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All-ones string (`"1111"`) keeps `max_sum = 0` and returns `[]`; all-zeros string (`"0000"`) returns `[1, 4]`.

## Key Learnings
- Resetting Kadane's window strictly on `curr_sum < 0` (not `<= 0`) combined with updating `ans` strictly on `curr_sum > max_sum` guarantees the **lexicographically smallest** `[L, R]` pair.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Print Subarray of Max Subarray Sum]]
- [[Max Sum Contiguous Subarray]]

## When to Apply This Pattern
- Maximizing binary array/string gains under a single subarray inversion/flip operation.

