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

# Longest Palindromic Substring

## Problem Statement
Given a string `A` of size $N$, find and return the **longest palindromic substring** in `A`. In case of a tie in maximum length, return the substring that occurs first (with the smallest starting index).

## Examples
**Example 1:**
- **Input:** `A = "aaaabaaa"`
- **Output:** `"aaabaaa"`
- **Explanation:** Centered at `'b'` (index `4`), expanding outward yields `"aaabaaa"` of length `7`.

**Example 2:**
- **Input:** `A = "abba"`
- **Output:** `"abba"`
- **Explanation:** Even-length center between indices `1` and `2` yields `"abba"` of length `4`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 6000$.
- **Key Observations:**
  - Every palindrome has a center: either a single character `(mid, mid)` for **odd-length** palindromes or a gap between two adjacent characters `(mid, mid + 1)` for **even-length** palindromes.
  - Using the same `expand(ch, l, r)` helper that returns `len = r - l - 1`:
    - For an **odd-length** palindrome centered at `mid`, the starting index is `mid - len / 2`.
    - For an **even-length** palindrome centered between `mid` and `mid + 1`, the starting index is `mid - len / 2 + 1`.
  - Updating `maxLen` and `start` only when `len > maxLen` (strictly greater) automatically preserves the **earliest starting index** on ties.

## Pattern Recognition
- **Why Expand Around Center fits:** There are $N$ odd centers `(mid, mid)` and $N - 1$ even centers `(mid, mid + 1)`; expanding each takes at most $O(N)$ steps, yielding $O(N^2)$ time and $O(N)$ space for `char[]`.

## Brute Force
### Intuition
Check every substring `A[i ... j]` (`0 <= i <= j < n`) for being a palindrome and record `start` and `maxLen` whenever `j - i + 1 > maxLen`.

### Approach
1. Initialize `start = 0, maxLen = 1`.
2. For `i` from `0` to `n - 1`:
   - For `j` from `i` to `n - 1`:
     - If `j - i + 1 > maxLen` and `isPalindrome(A, i, j)`, set `maxLen = j - i + 1` and `start = i`.
3. Return `A.substring(start, start + maxLen)`.

### Java Code
```java
public class Solution {
    public static String longestPalindromeBrute(String A) {
        if (A == null || A.isEmpty()) return "";
        int n = A.length();
        int start = 0, maxLen = 1;

        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if (j - i + 1 > maxLen && isPalindrome(A, i, j)) {
                    maxLen = j - i + 1;
                    start = i;
                }
            }
        }
        return A.substring(start, start + maxLen);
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
Input: `A = "aaaabaaa"`
- Tests all substrings in $O(N^3)$ time and extracts `A.substring(1, 8)` $\rightarrow$ `"aaabaaa"`.

### Complexity
- **Time Complexity:** $O(N^3)$ — TLE for $N = 6000$.
- **Space Complexity:** $O(1)$ auxiliary.

## Optimal
### Intuition
Convert `A` into a `char[]` once, track `start = 0` and `maxLen = 1`, and for each index `mid`, expand around `(mid, mid)` (odd) and `(mid, mid + 1)` (even) using `expand(ch, l, r)`. Whenever `len > maxLen`, update `maxLen = len` and compute the new `start` index, then return `A.substring(start, start + maxLen)`.

### Approach
1. Guard null or empty input (`return ""`), convert `A` to `char[] ch`, and initialize `start = 0` and `maxLen = 1`.
2. For `mid` from `0` to `ch.length - 1`:
   - Odd expansion: `int len = expand(ch, mid, mid)`. If `len > maxLen`, set `maxLen = len` and `start = mid - len / 2`.
   - Even expansion: `len = expand(ch, mid, mid + 1)`. If `len > maxLen`, set `maxLen = len` and `start = mid - len / 2 + 1`.
3. In `expand(ch, l, r)`: while `l >= 0 && r < ch.length`, break if `ch[l] != ch[r]`, else do `l--; r++;`; return `r - l - 1`.
4. Return `A.substring(start, start + maxLen)`.

### Java Code
```java
public class Solution {
    public static String longestPalindrome(String A) {
        if (A == null || A.length() == 0) {
            return "";
        }

        int start = 0;  // Starting index of the longest palindrome
        int maxLen = 1; // Length of the longest palindrome

        // Convert the String into a character array
        char[] ch = A.toCharArray();

        for (int mid = 0; mid < ch.length; mid++) {
            // Odd Length Palindrome
            int l = mid;
            int r = mid;
            int len = expand(ch, l, r); // Expand around the current character
            if (len > maxLen) {
                maxLen = len;
                start = mid - len / 2;
            }

            // Even Length Palindrome
            l = mid;
            r = mid + 1;
            len = expand(ch, l, r); // Expand around two adjacent characters
            if (len > maxLen) {
                maxLen = len;
                start = mid - len / 2 + 1;
            }
        }

        return A.substring(start, start + maxLen); // Return the longest palindromic substring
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
Input: `A = "aaaabaaa"` ($N = 8$)
| Step (`mid`) | Type | `len = expand(...)` | `len > maxLen`? | `start` | `maxLen` | Current Best Substring |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | Odd `(0, 0)` | `1` | No (`1 > 1` false) | `0` | `1` | `"a"` |
| `1` | Even `(1, 2)` | `4` | Yes | `1 - 4/2 + 1 = 0` | `4` | `"aaaa"` |
| `4` | Odd `(4, 4)` | `7` | Yes | `4 - 7/2 = 1` | `7` | `"aaabaaa"` |

Returns `A.substring(1, 8)` = `"aaabaaa"`.

### Complexity
- **Time Complexity:** $O(N^2)$ — $2N - 1$ centers, each expanding at most $\frac{N}{2}$ steps.
- **Space Complexity:** $O(N)$ — for the `char[]` conversion ($O(1)$ auxiliary beyond the array copy).

## Edge Cases
- **Empty / Minimum Input (`null`, `""`, `N = 1`):** `null` or `""` returns `""`; single character (`"z"`) returns `"z"` (`start = 0, maxLen = 1`).
- **Boundary Indices (`mid = 0`, `mid = N - 1`):** `expand(ch, N - 1, N)` exits immediately with `len = 0` without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** All distinct characters (`"abcd"`) returns `"a"` (earliest character via strict `len > maxLen`); all equal characters (`"aaaa"`) returns `"aaaa"`.

## Key Learnings
- Given `len = expand(...)` around `mid`, the start index is `mid - len / 2` for odd centers `(mid, mid)` and `mid - len / 2 + 1` for even centers `(mid, mid + 1)`. Using strict `len > maxLen` ensures ties keep the first occurrence.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Length of the Longest Palindromic Substring]]
- [[Check Palindrome in a Given Range]]

## When to Apply This Pattern
- Extracting the longest palindromic substring in $O(N^2)$ time using a clean `expand` length helper.

