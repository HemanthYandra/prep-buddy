---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Assignment
pattern: String Transformation & Filtering
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# String Operations

## Problem Statement
Given a string `A` of size $N$ consisting of uppercase and lowercase English letters, apply the following three operations in order and return the resulting string:
1. **Concatenate** `A` with itself (`A + A`).
2. **Delete** all uppercase letters (`'A' - 'Z'`).
3. **Replace** each lowercase vowel (`'a'`, `'e'`, `'i'`, `'o'`, `'u'`) with `'#'`.

## Examples
**Example 1:**
- **Input:** `A = "aeiOUz"`
- **Output:** `"###z###z"`
- **Explanation:**
  1. `"aeiOUzaeiOUz"`
  2. Delete `'O', 'U'` $\rightarrow$ `"aeizaeiz"`
  3. Replace vowels with `'#'` $\rightarrow$ `"###z###z"`.

**Example 2:**
- **Input:** `A = "AbcaZeoB"`
- **Output:** `"bc###bc###"`
- **Explanation:**
  1. `"AbcaZeoBAbcaZeoB"`
  2. Delete `'A', 'Z', 'B'` $\rightarrow$ `"bcaeobcaeo"`
  3. Replace vowels with `'#'` $\rightarrow$ `"bc###bc###"`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$.
- **Key Observations:**
  - Concatenating `A` with itself (`B = A + A`) doubles the length to $2N$, removing uppercase characters (`replaceAll("[A-Z]", "")`) filters out capitals, and iterating over `char[]` replaces `'a', 'e', 'i', 'o', 'u'` with `'#'`.
  - **Optimization Tip:** Because operations (2) and (3) are identical on both copies of `A`, you can also build the transformed single copy in a `StringBuilder` first (`O(N)` without regex overhead) and append it twice (`sb.toString() + sb.toString()`).

## Pattern Recognition
- **Why this pattern fits:** Multi-step character filtering and substitution reduces to linear character scanning with a mutable buffer (`char[]` / `StringBuilder`) in $O(N)$ time.

## Brute Force
### Intuition
Apply repeated `String` concatenations (`res += ...`) while filtering uppercase letters and replacing vowels character by character.

### Approach
1. Double `A` into `B = A + A`.
2. Initialize `String ans = ""`.
3. Loop through `B`: skip uppercase letters, append `'#'` for vowels, and append consonants using `+=`.
4. Return `ans`.

### Java Code
```java
public class Solution {
    public static String operationsBrute(String A) {
        String B = A + A;
        String ans = "";
        for (int i = 0; i < B.length(); i++) {
            char c = B.charAt(i);
            if (c >= 'A' && c <= 'Z') continue;
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') {
                ans += '#';
            } else {
                ans += c;
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = "aeiOUz"`
- Repeated `String` concatenation copies up to $2N$ characters per step $\rightarrow$ $O(N^2)$ time.

### Complexity
- **Time Complexity:** $O(N^2)$ — quadratic string copying in Java.
- **Space Complexity:** $O(N)$.

## Optimal
### Intuition
Concatenate `A + A`, strip uppercase letters via `replaceAll("[A-Z]", "")`, convert to `char[]` to replace lowercase vowels (`'a', 'e', 'i', 'o', 'u'`) with `'#'` in-place, and return `new String(ch)`.

### Approach
1. Concatenate `String B = A + A`.
2. Remove all uppercase letters: `String C = B.replaceAll("[A-Z]", "")`.
3. Convert `C` to `char[] ch = C.toCharArray()`.
4. Loop `i` from `0` to `ch.length - 1`:
   - If `ch[i]` is `'a'`, `'e'`, `'i'`, `'o'`, or `'u'`, set `ch[i] = '#'`.
5. Return `new String(ch)`.

### Java Code
```java
public class Solution {
    public static String operations(String A) {
        // Concatenate the String with itself
        String B = A + A;

        // Remove all uppercase characters
        String C = B.replaceAll("[A-Z]", "");

        // Convert the String into a character array
        char[] ch = C.toCharArray();

        // Traverse through each character
        for (int i = 0; i < ch.length; i++) {
            // Replace lowercase vowels with '#'
            if (ch[i] == 'a' || ch[i] == 'e' || ch[i] == 'i'
                    || ch[i] == 'o' || ch[i] == 'u') {
                ch[i] = '#';
            }
        }

        // Convert the character array back into a String
        return new String(ch);
    }
}
```

### Dry Run
Input: `A = "aeiOUz"`
| Step | Operation | Resulting State |
| :--- | :--- | :--- |
| 1 | `B = A + A` | `"aeiOUzaeiOUz"` |
| 2 | `C = B.replaceAll("[A-Z]", "")` | `"aeizaeiz"` |
| 3 | Replace `'a', 'e', 'i', 'o', 'u'` with `'#'` | `"###z###z"` |

### Complexity
- **Time Complexity:** $O(N)$ — linear passes over strings of length $\le 2N$.
- **Space Complexity:** $O(N)$ — intermediate strings and `char[]` of size $\le 2N$.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `"A"` $\rightarrow$ `""` (all uppercase deleted); `"a"` $\rightarrow$ `"##"`; `"z"` $\rightarrow$ `"zz"`.
- **Boundary Indices (All Uppercase vs. All Lowercase):** All-uppercase `"XYZ"` becomes `""`; all-vowel `"aeiou"` becomes `"##########"`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely character-based; `StringBuilder` can also avoid regex compilation overhead if squeezing constant factors.

## Key Learnings
- Order of operations matters: uppercase vowels (like `'O'`, `'U'` in `"aeiOUz"`) are **deleted** in Step 2 rather than replaced by `'#'` in Step 3.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Toggle Case]]

## When to Apply This Pattern
- Sequential character filtering and replacement pipelines on strings of length up to $10^5$.

