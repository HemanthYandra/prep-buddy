---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Homework
pattern: ASCII Range Validation
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Is Alphanumeric or not

## Problem Statement
Given a character array `A` of size $N$, return `1` if **all characters** in `A` are **alphanumeric** (`'a'-'z'`, `'A'-'Z'`, or `'0'-'9'`), otherwise return `0`.

## Examples
**Example 1:**
- **Input:** `A = ['S', 'c', 'a', 'l', 'e', 'r', 'A', 'c', 'a', 'd', 'e', 'm', 'y', '2', '0', '2', '0']`
- **Output:** `1`
- **Explanation:** Every character is an uppercase letter, lowercase letter, or digit.

**Example 2:**
- **Input:** `A = ['S', 'c', 'a', 'l', 'e', 'r', '#', '2', '0', '2', '0']`
- **Output:** `0`
- **Explanation:** `'#'` is neither a letter nor a digit.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$.
- **Key Observations:**
  - In ASCII, uppercase letters (`65..90`), lowercase letters (`97..122`), and digits (`48..57`) each occupy contiguous character ranges.
  - Checking `!( (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') )` rejects any special symbol or whitespace in $O(1)$ per character and short-circuits immediately (`return 0`).

## Pattern Recognition
- **Why this pattern fits:** Universal character-set validation (`allMatch`) over a 1D character array runs in a single $O(N)$ linear pass with $O(1)$ extra space and early exit on the first violation.

## Optimal
### Intuition
Scan `A` from index `0` to `A.length - 1`. If any character falls outside `'A'..'Z'`, `'a'..'z'`, and `'0'..'9'`, return `0` immediately; if the loop finishes without violations, return `1`.

### Approach
1. Loop `i` from `0` to `A.length - 1`:
   - Check if `A[i]` is in `['A', 'Z']`, `['a', 'z']`, or `['0', '9']`.
   - If not, return `0`.
2. Return `1`.

### Java Code
```java
public class Solution {
    public static int isAlpha(char[] A) {
        for (int i = 0; i < A.length; i++) {
            if (!((A[i] >= 'A' && A[i] <= 'Z') ||
                  (A[i] >= 'a' && A[i] <= 'z') ||
                  (A[i] >= '0' && A[i] <= '9'))) {
                return 0;
            }
        }
        return 1;
    }
}
```

### Dry Run
Input: `A = ['S', 'c', 'a', 'l', 'e', 'r', '#', '2', '0', '2', '0']`
| Step (`i`) | `A[i]` | Alphanumeric? | Action |
| :--- | :--- | :--- | :--- |
| `0..5` | `'S'..'r'` | Yes | Continue |
| `6` | `'#'` | No | Immediately `return 0` |

### Complexity
- **Time Complexity:** $O(N)$ — checks each character at most once (best-case $O(1)$ on early mismatch).
- **Space Complexity:** $O(1)$ — no extra memory allocated.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** `['a']` $\rightarrow$ `1`, `['9']` $\rightarrow$ `1`, `[' ']` or `['@']` $\rightarrow$ `0`.
- **Boundary Indices (`'A'`, `'Z'`, `'a'`, `'z'`, `'0'`, `'9'`):** Inclusive `>=` and `<=` bounds accept all six boundary characters; adjacent ASCII characters (`'/'`, `':'`, `'@'`, `'['`, `` '`' ``, `'{'`) are rejected.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely ASCII range checks; duplicate valid characters return `1`.

## Key Learnings
- Direct ASCII range checks (`'A'..'Z'`, `'a'..'z'`, `'0'..'9'`) are faster and more explicit than `Character.isLetterOrDigit` (which also accepts non-ASCII Unicode letters/digits).

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Toggle Case]]

## When to Apply This Pattern
- Validating ASCII character classes across strings or character arrays in $O(N)$ time and $O(1)$ space.

