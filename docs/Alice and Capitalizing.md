---
module: Intermediate Module 2
topic: Contest 1
pattern: String Scan + char[] Mutation
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Alice and Capitalizing

## Problem Statement
Given a string `A` containing only lowercase English letters and spaces, and a string `B` of length `1` containing a lowercase English letter, capitalize the segment of `A` starting from the **first occurrence** of `B` through the end of the string. If `B` does not appear in `A`, return `A` unchanged.

## Examples
- **Input:** `A = "good morning"`, `B = "m"`
- **Output:** `"good MORNING"`
- **Explanation:** The first `'m'` is at index `5`; all lowercase letters from index `5` to the end are converted to uppercase while spaces remain spaces.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$, `A[i]` is `'a'..'z'` or `' '`, `B.length() == 1`, `B.charAt(0)` is `'a'..'z'`.
- **Key Observations:**
  - `String` is immutable in Java; building the answer with `+=` in a loop costs $O(N^2)$ and risks TLE for $|A| = 10^5$.
  - Converting `A` to `char[]`, finding `idx = A.indexOf(B.charAt(0))`, and converting lowercase characters (`'a' <= ch <= 'z'`) via `(char) (ch - 32)` for `i >= idx` runs in $O(N)$.
  - Spaces (`' '`, ASCII `32`) must **not** be subtracted by `32` (which would turn `' '` into ASCII `0` NUL).

## Pattern Recognition
- **Why `char[]` In-Place Transformation fits:** Avoiding repeated `String` allocations keeps character updates strictly $O(1)$ per character.

## Optimal
### Intuition
Locate the first index `idx` of `B.charAt(0)` in `A`. If `idx == -1`, return `A`; otherwise copy `A` into a `char[]`, uppercase every `'a'..'z'` from `idx` to `n - 1`, and construct `new String(chars)`.

### Approach
1. Extract `char target = B.charAt(0)` and find `int idx = A.indexOf(target)`.
2. If `idx == -1`, return `A`.
3. Convert `char[] chars = A.toCharArray()`.
4. For `i` from `idx` to `chars.length - 1`:
   - If `chars[i] >= 'a' && chars[i] <= 'z'`, set `chars[i] = (char) (chars[i] - 32)`.
5. Return `new String(chars)`.

### Java Code
```java
public class Solution {
    public static String capitalizeFromFirstMatch(String A, String B) {
        char target = B.charAt(0);
        int idx = A.indexOf(target);

        if (idx == -1) {
            return A;
        }

        char[] chars = A.toCharArray();
        for (int i = idx; i < chars.length; i++) {
            if (chars[i] >= 'a' && chars[i] <= 'z') {
                chars[i] = (char) (chars[i] - 32);
            }
        }
        return new String(chars);
    }
}
```

### Dry Run
Input: `A = "scaler academy"`, `B = "l"`
- `idx = A.indexOf('l') = 3`.
- Indices `0..2` (`"sca"`) stay lowercase.
- Indices `3..13` (`"ler academy"`) become `"LER ACADEMY"` (space at index `6` fails `'a'..'z'` check and remains `' '`).
- Output: `"scaLER ACADEMY"`.

### Complexity
- **Time Complexity:** $O(N)$ — linear scan to find `idx` plus linear pass over suffix.
- **Space Complexity:** $O(N)$ — `char[]` buffer of length $N$.

## Edge Cases
- **Character `B` not found (`A = "hello"`, `B = "z"`):** `idx == -1`, returns `"hello"` unchanged.
- **Spaces in the capitalized suffix:** Checking `chars[i] >= 'a' && chars[i] <= 'z'` ensures spaces are preserved rather than corrupted.
- **Do not call `chars.toString()`:** In Java, `chars.toString()` prints the array's object hash (`[C@...`); always use `new String(chars)`.

## Key Learnings
- Always guard ASCII case offsets (`ch - 32`) with `'a' <= ch && ch <= 'z'` when strings contain spaces or punctuation, and use `new String(chars)` rather than `chars.toString()`.

## Related Problems
- [[Concept - Strings & Immutability]]

## When to Apply This Pattern
- Suffix or range character transformations on immutable Java `String` inputs up to $10^5$ characters.

