---
track: Intermediate
module: Intermediate Module 2
topic: Lab Session on 2D Matrices and Strings
source: Assignment
pattern: Two Pointers (Opposite Ends)
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Simple Reverse

## Problem Statement
Given a lowercase string `A` of size $N$, reverse the characters of `A` and return the reversed string.

## Examples
**Example 1:**
- **Input:** `A = "scaler"`
- **Output:** `"relacs"`
- **Explanation:** Reversing `"scaler"` from both ends gives `"relacs"`.

**Example 2:**
- **Input:** `A = "academy"`
- **Output:** `"ymedaca"`

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$, string `A` consists only of lowercase characters.
- **Key Observations:**
  - Java `String` objects are immutable, so reversing via `res = A.charAt(i) + res` takes $O(N^2)$ time.
  - Converting `A` to `char[] ch = A.toCharArray()` and swapping symmetric indices `left` and `right` while `left < right` runs in $O(N)$ time with $\lfloor N / 2 \rfloor$ swaps.

## Pattern Recognition
- **Why this pattern fits:** Symmetric end-to-end reversal of a sequence uses `Pattern - Two Pointers (Opposite Ends)` in $O(N)$ time.

## Brute Force
### Intuition
Iterate backward from `N - 1` down to `0` and prepend/append each character using `String` concatenation (`+=`).

### Approach
1. Initialize `String rev = ""`.
2. Loop `i` from `A.length() - 1` down to `0`: `rev += A.charAt(i)`.
3. Return `rev`.

### Java Code
```java
public class Solution {
    public static String reverseBrute(String A) {
        String rev = "";
        for (int i = A.length() - 1; i >= 0; i--) {
            rev += A.charAt(i);
        }
        return rev;
    }
}
```

### Dry Run
Input: `A = "scaler"`
- Reallocates new string objects of lengths `1, 2, 3, 4, 5, 6` $\rightarrow$ `"relacs"`.

### Complexity
- **Time Complexity:** $O(N^2)$ — quadratic string reallocation in Java.
- **Space Complexity:** $O(N)$.

## Optimal
### Intuition
Convert `A` into a mutable `char[]` array, place `left = 0` and `right = ch.length - 1`, swap `ch[left]` and `ch[right]` while `left < right`, and return `new String(ch)`.

### Approach
1. Convert `A` to `char[] ch = A.toCharArray()`.
2. Initialize `left = 0` and `right = ch.length - 1`.
3. While `left < right`:
   - Swap `ch[left]` and `ch[right]`.
   - Increment `left` and decrement `right`.
4. Return `new String(ch)`.

### Java Code
```java
public class Solution {
    public static String reverseString(String A) {
        char[] ch = A.toCharArray();
        int left = 0;
        int right = ch.length - 1;

        while (left < right) {
            char temp = ch[left];
            ch[left] = ch[right];
            ch[right] = temp;
            left++;
            right--;
        }

        return new String(ch);
    }
}
```

### Dry Run
Input: `A = "scaler"`
| Step | `left` | `right` | Swap `ch[left] <-> ch[right]` | `ch` State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `0` | `5` | `'s' <-> 'r'` | `['r', 'c', 'a', 'l', 'e', 's']` |
| 2 | `1` | `4` | `'c' <-> 'e'` | `['r', 'e', 'a', 'l', 'c', 's']` |
| 3 | `2` | `3` | `'a' <-> 'l'` | `['r', 'e', 'l', 'a', 'c', 's']` |

Loop terminates (`left = 3, right = 2`) $\rightarrow$ returns `"relacs"`.

### Complexity
- **Time Complexity:** $O(N)$ — performs $\lfloor N / 2 \rfloor$ swaps.
- **Space Complexity:** $O(N)$ — for the `char[]` buffer required by Java's immutable `String`.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `""` returns `""`; `"z"` has `left = 0, right = 0`, skips the loop, and returns `"z"`.
- **Boundary Indices (`0`, `N - 1`):** Swaps endpoints cleanly for both even (`"ab"` $\rightarrow$ `"ba"`) and odd (`"abc"` $\rightarrow$ `"cba"`) lengths.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely index-based character swap; palindromes return an identical string.

## Key Learnings
- Always convert Java `String` to `char[]` (or `StringBuilder`) before reversing in $O(N)$ time, and use `left < right` so the middle character of an odd-length string is not swapped with itself.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Reverse String Word by Word]]
- [[Reverse in a Range]]
- [[Pattern - Two Pointers (Opposite Ends)]]

## When to Apply This Pattern
- Reversing a string or character slice in linear time.

