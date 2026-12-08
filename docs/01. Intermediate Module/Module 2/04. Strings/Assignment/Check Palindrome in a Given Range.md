---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Assignment
pattern: Two Pointers (Opposite Ends)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Check Palindrome in a Given Range

## Problem Statement
Given a string `A` and two inclusive indices `si` and `ei` ($0 \le \text{si} \le \text{ei} < \text{length}(A)$), check whether the substring `A[si ... ei]` is a **palindrome**. Return `true` if it is a palindrome, otherwise return `false`.

## Examples
**Example 1:**
- **Input:** `A = "madam"`, `si = 0`, `ei = 4`
- **Output:** `true`
- **Explanation:** Substring `"madam"` reads the same forward and backward (`m == m`, `a == a`, center `d`).

**Example 2:**
- **Input:** `A = "hello"`, `si = 1`, `ei = 3`
- **Output:** `false`
- **Explanation:** Substring `"ell"` has `A.charAt(1) = 'e' != A.charAt(3) = 'l'`.

## Constraints and Observations
- **Constraints:** $1 \le \text{length}(A) \le 10^5$, $0 \le \text{si} \le \text{ei} < \text{length}(A)$.
- **Key Observations:**
  - Instead of slicing `A.substring(si, ei + 1)` and reversing it ($O(N)$ extra space), place two pointers `si` and `ei` directly at the endpoints of the range and compare inward.
  - As soon as `A.charAt(si) != A.charAt(ei)`, return `false` immediately; if `si >= ei` is reached without mismatches, return `true`.

## Pattern Recognition
- **Why this pattern fits:** Comparing symmetric characters from opposite ends of a range `[si, ei]` is the classic `Pattern - Two Pointers (Opposite Ends)` check in $O(\text{ei} - \text{si} + 1)$ time and $O(1)$ space.

## Brute Force
### Intuition
Extract the substring `sub = A.substring(si, ei + 1)`, build its reverse using `StringBuilder`, and check `sub.equals(reversed)`.

### Approach
1. Slice `String sub = A.substring(si, ei + 1)`.
2. Reverse it via `String rev = new StringBuilder(sub).reverse().toString()`.
3. Return `sub.equals(rev)`.

### Java Code
```java
public class Solution {
    public static boolean isPalindromeBrute(String A, int si, int ei) {
        String sub = A.substring(si, ei + 1);
        String rev = new StringBuilder(sub).reverse().toString();
        return sub.equals(rev);
    }
}
```

### Dry Run
Input: `A = "hello"`, `si = 1`, `ei = 3`
- `sub = "ell"`, `rev = "lle"` $\rightarrow$ `false`.

### Complexity
- **Time Complexity:** $O(\text{ei} - \text{si} + 1)$ (up to $O(N)$).
- **Space Complexity:** $O(\text{ei} - \text{si} + 1)$ — allocates extra `String` and `StringBuilder` objects.

## Optimal
### Intuition
Move `si` forward and `ei` backward while `si < ei`. Return `false` on the first mismatch `A.charAt(si) != A.charAt(ei)`, or `true` once the pointers meet or cross.

### Approach
1. While `si < ei`:
   - If `A.charAt(si) != A.charAt(ei)`, return `false`.
   - Increment `si` and decrement `ei`.
2. Return `true`.

### Java Code
```java
public class Solution {
    public static boolean isPalindromeOrNot(String A, int si, int ei) {
        while (si < ei) {
            if (A.charAt(si) != A.charAt(ei)) {
                return false;
            }
            si++;
            ei--;
        }
        return true;
    }
}
```

### Dry Run
Input: `A = "madam"`, `si = 0`, `ei = 4`
| Step | `si` | `ei` | `A.charAt(si)` | `A.charAt(ei)` | Equal? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `4` | `'m'` | `'m'` | Yes |
| 2 | `1` | `3` | `'a'` | `'a'` | Yes |
| 3 | `2` | `2` | Loop stops (`si < ei` is false) | — | Return `true` |

### Complexity
- **Time Complexity:** $O(\text{ei} - \text{si} + 1)$ — performs at most $\lfloor \frac{\text{ei} - \text{si} + 1}{2} \rfloor$ character comparisons.
- **Space Complexity:** $O(1)$ — uses only two integer pointers.

## Edge Cases
- **Empty / Minimum Input (`si == ei`, length 1 substring):** `while (si < ei)` terminates immediately and returns `true` (every single character is a palindrome).
- **Boundary Indices (`si = 0`, `ei = N - 1`):** Checks the full string without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely index-based character equality (`A.charAt(si) != A.charAt(ei)`).

## Key Learnings
- Using `while (si < ei)` directly on `A` avoids allocating `A.substring(...)` and checks palindromes in strict $O(1)$ auxiliary space.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Longest Palindromic Substring]]
- [[Length of the Longest Palindromic Substring]]
- [[Pattern - Two Pointers (Opposite Ends)]]

## When to Apply This Pattern
- Verifying palindrome symmetry on an entire string or an index subrange `[si, ei]`.

