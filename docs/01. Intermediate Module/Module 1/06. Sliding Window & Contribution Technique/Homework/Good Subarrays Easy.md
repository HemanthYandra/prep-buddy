---
track: Intermediate
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
source: Homework
pattern: Carry Forward (Subarray Running Sum)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Good Subarrays Easy

## Problem Statement
Given an integer array `A` of size $N$ and an integer `B`, count and return the number of **good subarrays** in `A`. A contiguous subarray is **good** if it satisfies **either** condition:
1. Its length is **even** (`length % 2 == 0`) **and** its sum is **strictly less than `B`** (`sum < B`).
2. Its length is **odd** (`length % 2 != 0`) **and** its sum is **strictly greater than `B`** (`sum > B`).

## Examples
**Example 1:**
- **Input:** `A = [1, 2, 3, 4, 5]`, `B = 4`
- **Output:** `6`
- **Explanation:**
  - Even length & `sum < 4`: `[1, 2]` (sum `3 < 4`) $\rightarrow$ `1`.
  - Odd length & `sum > 4`: `[1, 2, 3]` (`6`), `[1, 2, 3, 4, 5]` (`15`), `[2, 3, 4]` (`9`), `[3, 4, 5]` (`12`), `[5]` (`5`) $\rightarrow$ `5`.
  - Total = $1 + 5 = 6$.

**Example 2:**
- **Input:** `A = [13, 16, 16, 15, 9, 16, 2, 7, 6, 17, 3, 9]`, `B = 65`
- **Output:** `36`

## Constraints and Observations
- **Constraints:** $1 \le N \le 5 \times 10^3$, $1 \le A[i] \le 10^3$, $1 \le B \le 10^7$.
- **Key Observations:**
  - Because the acceptance rule depends simultaneously on **subarray length parity** (`even` vs `odd`) and **opposite inequality directions** (`< B` for even length, `> B` for odd length), a single monotone sliding window does not apply directly.
  - With $N \le 5 \times 10^3$, $N^2 = 2.5 \times 10^7$ iterations run well within time limits when the subarray sum is carried forward in $O(1)$ per step (`sum += A[j]`) instead of re-summing `[i .. j]` in $O(N^3)$.
  - Subarray length for `[i, j]` is `length = j - i + 1`.

## Pattern Recognition
- **Why this pattern fits:** Carrying forward a running subarray `sum` as the right endpoint `j` advances from `i` to `N - 1` evaluates all $\frac{N(N+1)}{2}$ subarrays in $O(N^2)$ time and $O(1)$ space.

## Brute Force
### Intuition
For every subarray `[i, j]`, run a third inner loop `k` from `i` to `j` to compute its sum from scratch and check the even/odd length conditions.

### Approach
1. Initialize `result = 0`.
2. For `i` from `0` to `N - 1` and `j` from `i` to `N - 1`:
   - Sum `A[i .. j]` using a loop `k = i .. j`.
   - Compute `length = j - i + 1` and check the good subarray rules.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static int goodSubarraysBrute(int[] A, int B) {
        int n = A.length;
        int result = 0;

        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int sum = 0;
                for (int k = i; k <= j; k++) {
                    sum += A[k];
                }
                int length = j - i + 1;
                if ((length % 2 == 0 && sum < B) || (length % 2 != 0 && sum > B)) {
                    result++;
                }
            }
        }
        return result;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`, `B = 4`
- Re-computes sums across all `15` subarrays in $O(N^3)$ operations $\rightarrow$ `6`.

### Complexity
- **Time Complexity:** $O(N^3)$ — TLE for $N = 5 \times 10^3$ ($1.25 \times 10^{11}$ ops).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Fix each start index `i` and carry `sum` forward as `j` extends from `i` to `A.length - 1`. At each `(i, j)`, compute `length = j - i + 1` and increment `result` if `(length % 2 == 0 && sum < B)` or `(length % 2 != 0 && sum > B)`.

### Approach
1. Guard empty input (`A.length == 0`) by returning `0`.
2. Initialize `result = 0`.
3. Loop `i` from `0` to `A.length - 1`:
   - Initialize `sum = 0`.
   - Loop `j` from `i` to `A.length - 1`:
     - `sum += A[j];`
     - `int length = j - i + 1;`
     - If `length % 2 == 0 && sum < B`, increment `result`.
     - If `length % 2 != 0 && sum > B`, increment `result`.
4. Return `result`.

### Java Code
```java
public class Solution {
    public static int goodSubarrays(int[] A, int B) {
        if (A.length == 0) {
            return 0;
        }

        int result = 0;

        for (int i = 0; i < A.length; i++) {
            int sum = 0;

            for (int j = i; j < A.length; j++) {
                sum += A[j];
                int length = j - i + 1;

                if (length % 2 == 0 && sum < B) {
                    result++;
                }

                if (length % 2 != 0 && sum > B) {
                    result++;
                }
            }
        }

        return result;
    }
}
```

### Dry Run
Input: `A = [1, 2, 3, 4, 5]`, `B = 4`
| Start `i` | Valid Subarrays Found (`length`, `sum`) | Count Added |
| :--- | :--- | :--- |
| `0` | `[1, 2]` (len `2`, sum `3 < 4`), `[1, 2, 3]` (len `3`, sum `6 > 4`), `[1..5]` (len `5`, sum `15 > 4`) | `3` |
| `1` | `[2, 3, 4]` (len `3`, sum `9 > 4`) | `1` |
| `2` | `[3, 4, 5]` (len `3`, sum `12 > 4`) | `1` |
| `3` | None | `0` |
| `4` | `[5]` (len `1`, sum `5 > 4`) | `1` |

Total `result` = `6`.

### Complexity
- **Time Complexity:** $O(N^2)$ — outer start loop `i` $\times$ inner carry-forward loop `j`.
- **Space Complexity:** $O(1)$ — constant scalar variables.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `N = 0` returns `0`; `[x]` has length `1` (odd), so it returns `1` if `x > B`, else `0`.
- **Boundary Indices (`sum == B`):** Neither `sum < B` nor `sum > B` holds when `sum == B`, so subarrays with sum equal to `B` are properly excluded.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max subarray sum is $5000 \times 1000 = 5 \times 10^6$, safely within `int`.

## Key Learnings
- Always read constraints carefully ($N \le 5 \times 10^3$): carrying a running `sum` across all $(i, j)$ pairs eliminates the inner $O(N)$ summation loop and passes cleanly in $O(N^2)$ time and $O(1)$ space.

## Related Problems
- [[Concept - Sliding Window & Contribution Technique]]
- [[Counting Subarrays Easy]]
- [[Maximum Subarray Easy]]

## When to Apply This Pattern
- Subarray counting/optimization problems with compound length-parity and sum conditions when $N \le 5 \times 10^3$.

