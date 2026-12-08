---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Assignment
pattern: Expand Around Center
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Length of the Longest Palindromic Substring

## Problem Statement
Given a string `A` of size $N$, find and return the **length of the longest palindromic substring** in `A`.

## Examples
**Example 1:**
- **Input:** `A = "aaaabaaa"`
- **Output:** `7`
- **Explanation:** The longest palindromic substring is `"aaabaaa"`, which has length `7`.

**Example 2:**
- **Input:** `A = "abba"`
- **Output:** `4`
- **Explanation:** The entire string `"abba"` is a palindrome of length `4`.

**Example 3:**
- **Input:** `A = "abc"`
- **Output:** `1`
- **Explanation:** Every single character is a palindrome of length `1`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 6000$.
- **Key Observations:**
  - Every palindrome has a center: either a single character `(mid, mid)` for **odd-length** palindromes or a gap between two adjacent characters `(mid, mid + 1)` for **even-length** palindromes.
  - Expanding outward with `l--` and `r++` while `ch[l] == ch[r]` stops one step beyond both ends of the palindrome, so the palindrome length is `(r - 1) - (l + 1) + 1 = r - l - 1`.
  - Unlike [[Longest Palindromic Substring]], we only need to track `maxLen` using `Math.max(maxLen, len)`—no `start` index or `substring` extraction is required.

## Pattern Recognition
- **Why Expand Around Center fits:** There are $N$ odd centers `(mid, mid)` and $N - 1$ even centers `(mid, mid + 1)`; expanding each takes at most $O(N)$ steps, yielding $O(N^2)$ time and $O(N)$ space for `char[]`.

## Brute Force
### Intuition
Check every substring `A[i ... j]` (`0 <= i <= j < n`) for being a palindrome and track `maxLen = Math.max(maxLen, j - i + 1)`.

### Approach
1. Initialize `maxLen = 1`.
2. For `i` from `0` to `n - 1`:
   - For `j` from `i` to `n - 1`:
     - If `isPalindrome(A, i, j)`, update `maxLen = Math.max(maxLen, j - i + 1)`.
3. Return `maxLen`.

### Java Code
```java
public class Solution {
    public static int longestPalindromeBrute(String A) {
        if (A == null || A.isEmpty()) return 0;
        int n = A.length();
        int maxLen = 1;

        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if (isPalindrome(A, i, j)) {
                    maxLen = Math.max(maxLen, j - i + 1);
                }
            }
        }
        return maxLen;
    }

    private static boolean isPalindrome(String s, int l, int r) {
        while (l < r) {
            if (s.charAt(l++) != s.charAt(r--)) return false;
        }
        return true;
    }
}
```

### Dry Run
Input: `A = "abba"`
- Substring `"abba"` (`i = 0, j = 3`) is palindromic $\rightarrow$ `maxLen = 4`.

### Complexity
- **Time Complexity:** $O(N^3)$ — TLE for $N = 6000$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Convert `A` into a `char[]` once, initialize `maxLen = 1` for any non-empty string, and treat every index `mid` as the center of an odd-length palindrome `(mid, mid)` and the left-of-center of an even-length palindrome `(mid, mid + 1)`, expanding outward while matching characters exist.

### Approach
1. Guard null or empty input (`return 0`), convert `A` to `char[] ch`, and initialize `maxLen = 1`.
2. For `mid` from `0` to `ch.length - 1`:
   - Odd expansion: `int len = expand(ch, mid, mid)` and `maxLen = Math.max(maxLen, len)`.
   - Even expansion: `len = expand(ch, mid, mid + 1)` and `maxLen = Math.max(maxLen, len)`.
3. In `expand(ch, l, r)`: while `l >= 0 && r < ch.length`, break if `ch[l] != ch[r]`, else do `l--; r++;`; return `r - l - 1`.
4. Return `maxLen`.

### Java Code
```java
public class Solution {
    public static int longestPalindrome(String A) {
        if (A == null || A.length() == 0) {
            return 0;
        }

        int maxLen = 1; // Length of the longest palindrome

        // Convert the String into a character array
        char[] ch = A.toCharArray();

        for (int mid = 0; mid < ch.length; mid++) {
            // Odd Length Palindrome
            int l = mid;
            int r = mid;
            int len = expand(ch, l, r); // Expand around the current character
            maxLen = Math.max(maxLen, len); // Update the longest palindrome

            // Even Length Palindrome
            l = mid;
            r = mid + 1;
            len = expand(ch, l, r); // Expand around two adjacent characters
            maxLen = Math.max(maxLen, len); // Update the longest palindrome
        }

        return maxLen; // Return the length of the longest palindrome
    }

    private static int expand(char[] ch, int l, int r) {
        int n = ch.length;

        // Expand while the characters are equal
        while (l >= 0 && r < n) {
            if (ch[l] != ch[r]) {
                break;
            }
            l--;
            r++;
        }

        return r - l - 1; // Return the length of the palindrome
    }
}
```

### Dry Run
Input: `A = "abba"` ($N = 4$)
| Step (`mid`) | Odd `expand(mid, mid)` | Even `expand(mid, mid + 1)` | `maxLen` |
| :--- | :--- | :--- | :--- |
| `0` | `1` (`"a"`) | `0` | `1` |
| `1` | `1` (`"b"`) | `4` (`"abba"`) | `4` |
| `2` | `1` (`"b"`) | `0` | `4` |
| `3` | `1` (`"a"`) | `0` (`r == 4` out of bounds) | `4` |

### Complexity
- **Time Complexity:** $O(N^2)$ — $2N - 1$ centers, each expanding at most $\frac{N}{2}$ steps.
- **Space Complexity:** $O(N)$ — for the `char[]` conversion ($O(1)$ auxiliary beyond the array copy).

## Edge Cases
- **Empty / Minimum Input (`null`, `""`, `N = 1`):** `null` or `""` returns `0`; single character (`"z"`) returns `1` (`oddLen = 1`, `evenLen = 0`).
- **Boundary Indices (`mid = 0`, `mid = N - 1`):** `expand(ch, N - 1, N)` exits immediately with `len = 0` without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All distinct characters (`"abcd"`) returns `1`; all equal characters (`"aaaa"`) returns `N`.

## Key Learnings
- The formula `r - l - 1` accurately gives the matched palindrome length after `while` exits on a boundary or character mismatch, and checking both `(mid, mid)` and `(mid, mid + 1)` covers all odd and even palindromes.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Longest Palindromic Substring]]
- [[Check Palindrome in a Given Range]]

## When to Apply This Pattern
- Finding the maximum length of a palindromic substring in $O(N^2)$ time.

