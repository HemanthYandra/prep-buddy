---
track: Intermediate
module: Intermediate Module 2
topic: Strings
source: Homework
pattern: Fixed-Length Substring Match
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Count Occurrences

## Problem Statement
Given a string `A` consisting of lowercase English letters, count and return the number of times the substring **`"bob"`** occurs in `A` (overlapping occurrences are counted separately).

## Examples
**Example 1:**
- **Input:** `A = "abobc"`
- **Output:** `1`
- **Explanation:** `"bob"` occurs once starting at index `1`.

**Example 2:**
- **Input:** `A = "bobob"`
- **Output:** `2`
- **Explanation:** `"bob"` occurs at index `0` (`"[bob]ob"`) and index `2` (`"bo[bob]"`), overlapping at index `2`.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 1000$.
- **Key Observations:**
  - Since `"bob"` has length `3`, valid starting indices `i` span `0 <= i <= A.length() - 3` (which safely skips the loop when `A.length() < 3`).
  - Advancing `i` by `1` (rather than `3`) naturally counts overlapping occurrences such as `"bobob"`.
  - **Space Optimization Note:** Checking `A.charAt(i) == 'b' && A.charAt(i + 1) == 'o' && A.charAt(i + 2) == 'b'` achieves $O(1)$ space without allocating temporary `substring` objects.

## Pattern Recognition
- **Why this pattern fits:** Sliding a fixed window of length $L = 3$ one position at a time checks every possible starting index in $O(N)$ time.

## Optimal
### Intuition
Iterate `i` from `0` to `A.length() - 3`. At each index `i`, check whether the 3-character slice `A[i .. i + 2]` equals `"bob"`, incrementing `count` on each match.

### Approach
1. Initialize `count = 0`.
2. Loop `i` from `0` to `A.length() - 3`:
   - If `A.substring(i, i + 3).equals("bob")` (or `A.charAt(i) == 'b' && A.charAt(i + 1) == 'o' && A.charAt(i + 2) == 'b'`), increment `count`.
3. Return `count`.

### Java Code
```java
public class Solution {
    public static int solve(String A) {
        int count = 0;

        for (int i = 0; i <= A.length() - 3; i++) {
            if (A.substring(i, i + 3).equals("bob")) {
                count++;
            }
        }

        return count;
    }
}
```

### Dry Run
Input: `A = "bobob"` (`length = 5`, loop runs for `i = 0, 1, 2`)
| Step (`i`) | `A.substring(i, i + 3)` | Equals `"bob"`? | `count` |
| :--- | :--- | :--- | :--- |
| `0` | `"bob"` | Yes | `1` |
| `1` | `"obo"` | No | `1` |
| `2` | `"bob"` | Yes | `2` |

### Complexity
- **Time Complexity:** $O(N)$ — checks `N - 2` positions with a constant-length (`3`) comparison.
- **Space Complexity:** $O(N)$ due to temporary 3-character `substring` allocations (or $O(1)$ using direct `charAt` checks).

## Edge Cases
- **Empty / Minimum Input (`N < 3`, e.g., `""`, `"b"`, `"bo"`):** `A.length() - 3 < 0`, so the loop does not execute and returns `0`.
- **Boundary Indices (`0`, `N - 3`):** Loop condition `i <= A.length() - 3` includes the final valid 3-character window `[N - 3, N - 1]` without out-of-bounds access.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Overlapping chains like `"bobobob"` (`N = 7`) match at `i = 0, 2, 4` and return `3`.

## Key Learnings
- Always bound fixed-pattern scans by `i <= N - patternLen` and increment `i` by `1` whenever overlapping occurrences are allowed.

## Related Problems
- [[Concept - Strings & Immutability]]
- [[Amazing Subarrays]]

## When to Apply This Pattern
- Counting fixed-length pattern matches (including overlaps) in a short-to-medium string.

