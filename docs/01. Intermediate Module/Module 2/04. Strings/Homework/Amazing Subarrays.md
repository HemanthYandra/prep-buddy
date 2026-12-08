---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Homework
pattern: Contribution Technique
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Amazing Subarrays

## Problem Statement
Given a string `S` of length $N$, find and return the number of **amazing substrings** of `S` modulo `10003`. An **amazing substring** is any contiguous substring that starts with a vowel (`'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'`).

## Examples
**Example 1:**
- **Input:** `S = "ABEC"`
- **Output:** `6`
- **Explanation:**
  - `'A'` at index `0` starts $4 - 0 = 4$ substrings (`"A"`, `"AB"`, `"ABE"`, `"ABEC"`).
  - `'E'` at index `2` starts $4 - 2 = 2$ substrings (`"E"`, `"EC"`).
  - Total = $(4 + 2) \bmod 10003 = 6$.

## Constraints and Observations
- **Constraints:** $1 \le \text{length}(S) \le 10^6$, `S` can contain uppercase/lowercase letters and special characters.
- **Key Observations:**
  - Every contiguous substring starting at index `i` is uniquely determined by its end index `j` ($i \le j < N$), giving exactly **`N - i`** substrings starting at index `i`.
  - If `S[i]` is a vowel, all `N - i` substrings starting at `i` are amazing; otherwise `0` of them are amazing.
  - Because $N \le 10^6$, the unreduced sum can reach $\frac{10^6(10^6 + 1)}{2} \approx 5 \times 10^{11}$ (which overflows `int`), so applying `% 10003` at every addition keeps `count` strictly below `10003`.

## Pattern Recognition
- **Why this pattern fits:** Counting all substrings satisfying a start-character property reduces from $O(N^2)$ substring enumeration to summing each qualifying index's contribution `(N - i)` in $O(N)$ time (`Pattern - Contribution Technique`).

## Brute Force
### Intuition
Generate every substring `S[i ... j]` (`0 <= i <= j < N`) and increment `count` whenever `S[i]` is a vowel.

### Approach
1. Initialize `count = 0`.
2. For `i` from `0` to `N - 1`:
   - For `j` from `i` to `N - 1`:
     - If `S.charAt(i)` is a vowel, `count = (count + 1) % 10003`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int solveBrute(String S) {
        int n = S.length();
        int count = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if ("aeiouAEIOU".indexOf(S.charAt(i)) != -1) {
                    count = (count + 1) % 10003;
                }
            }
        }
        return count;
    }
}
```

### Dry Run
Input: `S = "ABEC"`
- `i = 0 ('A')`: `j = 0, 1, 2, 3` $\rightarrow$ `4` substrings
- `i = 2 ('E')`: `j = 2, 3` $\rightarrow$ `2` substrings $\rightarrow$ `6`.

### Complexity
- **Time Complexity:** $O(N^2)$ — TLE for $N = 10^6$.
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Traverse `S` once. Whenever `ch[i]` is one of `"aeiouAEIOU"`, add `(n - i)` to `count` modulo `10003`.

### Approach
1. Convert `S` to `char[] ch = S.toCharArray()` and set `n = ch.length`, `count = 0`, `mod = 10003`.
2. Loop `i` from `0` to `n - 1`:
   - If `"aeiouAEIOU".indexOf(ch[i]) != -1`:
     - `count = (count + (n - i)) % mod;`
3. Return `count % mod`.

### Java Code
```java
public class Solution {
    public static int solve(String A) {
        char[] ch = A.toCharArray();
        int n = ch.length;
        int count = 0;
        int mod = 10003;

        for (int i = 0; i < n; i++) {
            if ("aeiouAEIOU".indexOf(ch[i]) != -1) {
                count = (count + (n - i)) % mod;
            }
        }

        return count % mod;
    }
}
```

### Dry Run
Input: `A = "ABEC"` ($n = 4$)
| Step (`i`) | `ch[i]` | Vowel? | Contribution `(4 - i)` | `count % 10003` |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `'A'` | Yes | `4` | `4` |
| `1` | `'B'` | No | `0` | `4` |
| `2` | `'E'` | Yes | `2` | `6` |
| `3` | `'C'` | No | `0` | `6` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear scan (`indexOf` on a 10-char literal is $O(1)$).
- **Space Complexity:** $O(N)$ — for `toCharArray()` (or $O(1)$ auxiliary if reading via `A.charAt(i)`).

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `"a"` returns `1`; `"z"` returns `0`.
- **Boundary Indices (`0`, `N - 1`):** Vowel at `0` contributes `N`; vowel at `N - 1` contributes `1`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Taking `% 10003` at every step prevents `int` overflow (`count < 10003`, `n - i <= 10^6`, sum `< 1.01 * 10^6 < Integer.MAX_VALUE`); special characters like `'#'` or `' '` are safely ignored.

## Key Learnings
- An index `i` in a string of length $N$ starts exactly `N - i` non-empty substrings; applying `% mod` inside the loop avoids `int` overflow on $N = 10^6$.

## Related Problems
- [[Concept - Strings]]
- [[Sum of All Subarrays]]
- [[Pattern - Contribution Technique]]

## When to Apply This Pattern
- Counting all substrings determined purely by their starting (or ending) character in $O(N)$ time.

