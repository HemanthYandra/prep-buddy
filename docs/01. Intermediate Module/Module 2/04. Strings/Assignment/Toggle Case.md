---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Assignment
pattern: ASCII Case Manipulation
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Toggle Case

## Problem Statement
Given a character string `A` of length $N$ consisting only of uppercase and lowercase Latin letters (`'A'-'Z'`, `'a'-'z'`), **toggle the case** of every character (`'A' -> 'a'`, `'a' -> 'A'`) and return the resulting string.

## Examples
**Example 1:**
- **Input:** `A = "Hello"`
- **Output:** `"hELLO"`
- **Explanation:** `'H' -> 'h'`, `'e' -> 'E'`, `'l' -> 'L'`, `'l' -> 'L'`, `'o' -> 'O'`.

**Example 2:**
- **Input:** `A = "tHiSiSaStRiNg"`
- **Output:** `"ThIsIsAsTrInG"`

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $A[i] \in [\text{'a'}-\text{'z'}, \text{'A'}-\text{'Z'}]$.
- **Key Observations:**
  - Strings in Java are **immutable**, so repeated string concatenation (`res += ...`) inside a loop takes $O(N^2)$ time. Converting to a mutable `char[]` (or `StringBuilder`) performs in-place updates in $O(N)$ total time.
  - In ASCII, uppercase letters (`65..90`) and lowercase letters (`97..122`) differ by a constant offset of `32` (`'a' - 'A' = 32`, which is bit $5$: $2^5 = 32$).
  - Adding `32` converts uppercase to lowercase; subtracting `32` converts lowercase to uppercase (equivalently, `ch[i] ^= 32` toggles bit $5$ directly).

## Pattern Recognition
- **Why this pattern fits:** Character-by-character ASCII arithmetic on a `char[]` buffer avoids $O(N^2)$ immutable string reallocation and runs in linear $O(N)$ time.

## Brute Force
### Intuition
Build a new `String` iteratively using `ans = ans + toggledChar`, copying the entire accumulated string on every iteration.

### Approach
1. Initialize `String ans = ""`.
2. For each character `c` in `A`:
   - Toggle `c` and concatenate `ans += toggledChar`.
3. Return `ans`.

### Java Code
```java
public class Solution {
    public static String caseConversionBrute(String A) {
        String ans = "";
        for (int i = 0; i < A.length(); i++) {
            char c = A.charAt(i);
            if (c >= 'A' && c <= 'Z') {
                ans += (char) (c + 32);
            } else {
                ans += (char) (c - 32);
            }
        }
        return ans;
    }
}
```

### Dry Run
Input: `A = "Hello"`
- Copies `1 + 2 + 3 + 4 + 5 = 15` characters across iterations $\rightarrow$ `"hELLO"`.

### Complexity
- **Time Complexity:** $O(N^2)$ — Java `String` immutability creates a new string object on every `+=` (TLE for $N = 10^5$).
- **Space Complexity:** $O(N)$.

## Optimal
### Intuition
Convert `A` into a `char[]` array, toggle each character in-place using ASCII offset `32` (`+32` for uppercase `'A'..'Z'`, `-32` for lowercase `'a'..'z'`), and construct `new String(ch)`.

### Approach
1. Convert `A` to `char[] ch = A.toCharArray()`.
2. Loop `i` from `0` to `ch.length - 1`:
   - If `ch[i] >= 'A' && ch[i] <= 'Z'`, set `ch[i] = (char)(ch[i] + 32)`.
   - Else, set `ch[i] = (char)(ch[i] - 32)`.
3. Return `new String(ch)`.

### Java Code
```java
public class Solution {
    public static String caseConversion(String A) {
        char[] ch = A.toCharArray();

        for (int i = 0; i < ch.length; i++) {
            if (ch[i] >= 'A' && ch[i] <= 'Z') {
                ch[i] = (char) (ch[i] + 32);
            } else {
                ch[i] = (char) (ch[i] - 32);
            }
        }

        return new String(ch);
    }
}
```

### Dry Run
Input: `A = "Hello"`
| Step (`i`) | `ch[i]` | Branch | Updated `ch[i]` |
| :--- | :--- | :--- | :--- |
| `0` | `'H'` (`72`) | Uppercase (`+32`) | `'h'` (`104`) |
| `1` | `'e'` (`101`) | Lowercase (`-32`) | `'E'` (`69`) |
| `2` | `'l'` (`108`) | Lowercase (`-32`) | `'L'` (`76`) |
| `3` | `'l'` (`108`) | Lowercase (`-32`) | `'L'` (`76`) |
| `4` | `'o'` (`111`) | Lowercase (`-32`) | `'O'` (`79`) |

Result: `"hELLO"`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass over the `char[]` array.
- **Space Complexity:** $O(N)$ — for the mutable `char[]` buffer.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** `""` returns `""`; `"a"` returns `"A"`; `"Z"` returns `"z"`.
- **Boundary Indices (`'A'`, `'Z'`, `'a'`, `'z'`):** Inclusive bounds `>= 'A' && <= 'Z'` handle exact alphabet boundaries cleanly.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Pure ASCII character arithmetic; all-uppercase `"ABC"` becomes `"abc"`, all-lowercase `"xyz"` becomes `"XYZ"`.

## Key Learnings
- Never concatenate strings in a loop in Java (`O(N^2)`); convert to `char[]` (or use `StringBuilder`) and leverage the ASCII case offset `'a' - 'A' = 32` (`^ 32`).

## Related Problems
- [[Concept - Strings & Immutability]]
- [[String Operations]]

## When to Apply This Pattern
- In-place character case conversion or character-level string transformations in $O(N)$ time.

