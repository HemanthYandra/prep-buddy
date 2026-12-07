---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Homework
pattern: Vertical Character Scanning
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Longest Common Prefix

## Problem Statement
Given an array of strings `A`, find and return the **longest common prefix** string shared across **all strings** in `A`. If there is no common prefix, return an empty string `""`.

## Examples
**Example 1:**
- **Input:** `A = ["abcdefgh", "aefghijk", "abcefgh"]`
- **Output:** `"a"`
- **Explanation:** All three strings start with `'a'`, while index `1` differs (`'b' != 'e'`).

**Example 2:**
- **Input:** `A = ["abab", "ab", "abcd"]`
- **Output:** `"ab"`
- **Explanation:** Index `0` (`'a'`) and index `1` (`'b'`) match across all strings; at index `2`, `A[1]` (`"ab"`) ends, so `"ab"` is returned.

## Constraints and Observations
- **Constraints:** $0 \le \sum \text{length}(A[j]) \le 10^6$.
- **Key Observations:**
  - The longest common prefix cannot be longer than any string in `A`—in particular, it cannot exceed `A[0].length()`.
  - Scanning **column by column** (`i` from `0` to `A[0].length() - 1`) and comparing `A[j].charAt(i)` against `A[0].charAt(i)` across all `j = 1 .. A.length - 1` stops at the very first mismatch or end-of-string (`i >= A[j].length()`), returning `A[0].substring(0, i)`.

## Pattern Recognition
- **Why this pattern fits:** Vertical scanning compares characters at index `i` across all $N$ strings simultaneously, stopping as soon as the shortest string ends or a mismatch occurs—avoiding intermediate prefix allocations in $O(S)$ time (where $S$ is total characters) and $O(1)$ auxiliary space.

## Brute Force
### Intuition
Iteratively compute `prefix = commonPrefix(prefix, A[j])` one string at a time from `j = 1` to `N - 1` (horizontal scanning).

### Approach
1. Set `prefix = A[0]`.
2. For `j` from `1` to `A.length - 1`:
   - Shrink `prefix` while `!A[j].startsWith(prefix)`.
   - If `prefix.isEmpty()`, return `""`.
3. Return `prefix`.

### Java Code
```java
public class Solution {
    public static String longestCommonPrefixHorizontal(String[] A) {
        if (A == null || A.length == 0) return "";
        String prefix = A[0];
        for (int j = 1; j < A.length; j++) {
            while (!A[j].startsWith(prefix)) {
                prefix = prefix.substring(0, prefix.length() - 1);
                if (prefix.isEmpty()) return "";
            }
        }
        return prefix;
    }
}
```

### Dry Run
Input: `A = ["abcdefgh", "aefghijk", "abcefgh"]`
- Compares full prefix against `A[1]` before shrinking down to `"a"`.

### Complexity
- **Time Complexity:** $O(S)$ where $S$ is the sum of all string lengths (does extra work if `A[0]` is very long and `A[N - 1]` is very short).
- **Space Complexity:** $O(1)$ auxiliary.

## Optimal
### Intuition
Use `reference = A[0]`. For each character index `i` of `reference`, check every other string `A[j]` (`1 <= j < A.length`): if `i >= A[j].length()` or `A[j].charAt(i) != reference.charAt(i)`, return `reference.substring(0, i)` immediately. If the outer loop completes, return `reference`.

### Approach
1. Guard `A == null || A.length == 0` by returning `""`.
2. Set `String reference = A[0]`.
3. Loop `i` from `0` to `reference.length() - 1`:
   - Let `char ch = reference.charAt(i)`.
   - Loop `j` from `1` to `A.length - 1`:
     - If `i >= A[j].length() || A[j].charAt(i) != ch`:
       - Return `reference.substring(0, i)`.
4. Return `reference`.

### Java Code
```java
public class Solution {
    public static String longestCommonPrefix(String[] A) {
        if (A == null || A.length == 0) {
            return "";
        }

        String reference = A[0];

        for (int i = 0; i < reference.length(); i++) {
            char ch = reference.charAt(i);

            for (int j = 1; j < A.length; j++) {
                if (i >= A[j].length() || A[j].charAt(i) != ch) {
                    return reference.substring(0, i);
                }
            }
        }

        return reference;
    }
}
```

### Dry Run
Input: `A = ["abab", "ab", "abcd"]` (`reference = "abab"`)
| Step (`i`) | `ch` | Check `j = 1 ("ab")` | Check `j = 2 ("abcd")` | Result |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `'a'` | `'a' == 'a'` | `'a' == 'a'` | Continue |
| `1` | `'b'` | `'b' == 'b'` | `'b' == 'b'` | Continue |
| `2` | `'a'` | `i (2) >= A[1].length() (2)` | — | Return `"abab".substring(0, 2) = "ab"` |

### Complexity
- **Time Complexity:** $O(S)$ in the worst case (when all strings are identical), and $O(N \cdot \text{minLen})$ in general—exits immediately at the shortest string's length or first mismatch.
- **Space Complexity:** $O(1)$ auxiliary space (excluding the returned prefix).

## Edge Cases
- **Empty / Minimum Input (`A` is `null`, `[]`, `[""]`, or `["solo"]`):** `null`/`[]` returns `""`; `[""]` skips the outer loop and returns `""`; `["solo"]` skips the inner loop and returns `"solo"`.
- **Boundary Indices (`i >= A[j].length()`):** Checking `i >= A[j].length()` **before** `A[j].charAt(i)` prevents `StringIndexOutOfBoundsException` when a later string is shorter than `A[0]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** When all strings are identical, returns `A[0]`; when first characters differ (`["abc", "def"]`), returns `reference.substring(0, 0) = ""`.

## Key Learnings
- In vertical scanning, always check `i >= A[j].length()` **before** accessing `A[j].charAt(i)` to handle strings shorter than `A[0]` safely.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Count Occurrences]]

## When to Apply This Pattern
- Finding the longest common prefix across an array of strings without extra sorting or Trie overhead.

