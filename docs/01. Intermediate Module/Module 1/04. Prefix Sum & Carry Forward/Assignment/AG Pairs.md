---
track: Intermediate
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
source: Assignment
pattern: Carry Forward
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Special Subsequences "AG"

## Problem Statement
Given a string `A` consisting of uppercase English letters, find and return the number of pairs `(i, j)` such that `i < j`, `A[i] == 'A'`, and `A[j] == 'G'` (the count of times the subsequence `"AG"` appears in `A`).

## Examples
**Example 1:**
- **Input:** `A = "ABCGAG"`
- **Output:** `3`
- **Explanation:** Valid `(i, j)` pairs are `(0, 3)`, `(0, 5)`, and `(4, 5)`.

**Example 2:**
- **Input:** `A = "GAB"`
- **Output:** `0`
- **Explanation:** `'G'` appears before `'A'`, so no pair has `i < j`.

## Constraints and Observations
- **Constraints:** $1 \le \text{length}(A) \le 10^5$.
- **Key Observations:**
  - Every `'G'` at index `j` can pair with **every `'A'` seen to its left** (`i < j`).
  - Symmetrically, traversing right-to-left, every `'A'` at index `i` pairs with **every `'G'` seen to its right** (`j > i`).
  - For $N = 10^5$, the maximum number of `"AG"` pairs is $\approx \frac{N^2}{4} = 2.5 \times 10^9$, which overflows `int` (`2.14 \times 10^9`), so `ans` must be `long`.

## Pattern Recognition
- **Why this pattern fits:** Carrying forward a running frequency count (`countA` left-to-right or `countG` right-to-left) turns an $O(N^2)$ pair count into a single $O(N)$ pass (`Pattern - Carry Forward`).

## Brute Force
### Intuition
Check all pairs `(i, j)` with `0 <= i < j < N` and increment `ans` whenever `A.charAt(i) == 'A' && A.charAt(j) == 'G'`.

### Approach
1. Initialize `long ans = 0`.
2. For `i` from `0` to `N - 2`:
   - If `A.charAt(i) == 'A'`:
     - For `j` from `i + 1` to `N - 1`:
       - If `A.charAt(j) == 'G'`, increment `ans`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static long solveBrute(String A) {
        int n = A.length();
        long ans = 0;
        for (int i = 0; i < n - 1; i++) {
            if (A.charAt(i) == 'A') {
                for (int j = i + 1; j < n; j++) {
                    if (A.charAt(j) == 'G') {
                        ans++;
                    }
                }
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = "ABCGAG"`
- `i = 0 ('A')`: pairs with `j = 3 ('G')` and `j = 5 ('G')` $\rightarrow$ `+2`
- `i = 4 ('A')`: pairs with `j = 5 ('G')` $\rightarrow$ `+1`
- Total = `3`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^5$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Carry forward `countG` while scanning right-to-left (adding `countG` to `ans` at each `'A'`), or carry forward `countA` while scanning left-to-right (adding `countA` to `ans` at each `'G'`).

### Approach
1. Convert `A` to `char[] ch`.
2. **Right-to-Left (`solve`):** Initialize `countG = 0, ans = 0`. Loop `i` from `ch.length - 1` down to `0`: if `ch[i] == 'G'`, `countG++`; else if `ch[i] == 'A'`, `ans += countG`.
3. **Left-to-Right (`solveV2`):** Initialize `countA = 0, ans = 0`. Loop `i` from `0` to `ch.length - 1`: if `ch[i] == 'A'`, `countA++`; else if `ch[i] == 'G'`, `ans += countA`.
4. Return `ans`.

### Java Code
```java
public class Solution {
    // Version 1: Right to Left (carry forward count of 'G')
    public static long solve(String A) {
        long countG = 0;
        long ans = 0;
        char[] ch = A.toCharArray();

        for (int i = ch.length - 1; i >= 0; i--) {
            if (ch[i] == 'G') {
                countG++;
            } else if (ch[i] == 'A') {
                ans += countG;
            }
        }
        return ans;
    }

    // Version 2: Left to Right (carry forward count of 'A')
    public static long solveV2(String A) {
        long countA = 0;
        long ans = 0;
        char[] ch = A.toCharArray();

        for (int i = 0; i < ch.length; i++) {
            if (ch[i] == 'A') {
                countA++;
            } else if (ch[i] == 'G') {
                ans += countA;
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = "ABCGAG"` (Left-to-Right `solveV2`)
| Step | `i` | `ch[i]` | `countA` | `ans` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `'A'` | `1` | `0` |
| 2 | `1..2` | `'B', 'C'` | `1` | `0` |
| 3 | `3` | `'G'` | `1` | `0 + 1 = 1` |
| 4 | `4` | `'A'` | `2` | `1` |
| 5 | `5` | `'G'` | `2` | `1 + 2 = 3` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass.
- **Space Complexity:** $O(N)$ for `toCharArray()` (or $O(1)$ if reading via `A.charAt(i)`).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Returns `0` since at least 2 characters are needed for a pair.
- **Boundary Indices (`0`, `N - 1`):** `'A'` at `0` and `'G'` at `N - 1` are paired accurately.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** `"AAAA...GGGG"` with $50{,}000$ `'A'`s and $50{,}000$ `'G'`s produces $2.5 \times 10^9$ pairs, handled safely by `long ans`.

## Key Learnings
- Whenever counting ordered pairs `(i, j)` with `i < j`, fix one endpoint (`j`) and maintain a carry-forward count of valid earlier partners (`i < j`).

## Related Problems
- [[Concept - Prefix Sum & Carry Forward]]
- [[AG Pairs]]

## When to Apply This Pattern
- Counting 2-character subsequences (`"AG"`, `"01"`, etc.) or ordered index pairs `(i, j)` with `i < j` in linear time.

