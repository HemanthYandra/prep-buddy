---
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
pattern: Split + Two Pointers
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Reverse String Word by Word

## Problem Statement
Given a string `A`, reverse the order of its words (not the characters inside each word). Trim leading and trailing spaces, collapse multiple spaces between words into a single space, and return the joined result.

## Examples
- **Input:** `A = "  Java   is   fun  "`
- **Output:** `"fun is Java"`
- **Explanation:** Extracted words are `["Java", "is", "fun"]`; reversing word order gives `["fun", "is", "Java"]`, joined with `" "` as `"fun is Java"`.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$.
- **Key Observations:**
  - `A.trim()` strips leading and trailing whitespace.
  - `split("\\s+")` splits on one or more whitespace characters (`" "`, `"\t"`, etc.) while collapsing consecutive spaces.
  - Reversing the `String[]` array in place with two pointers (`left`, `right`) and calling `String.join(" ", words)` produces a single-space-separated string cleanly.

## Pattern Recognition
- **Why Split + Two Pointers fits:** Tokenizing words into an array lets two pointers swap whole word references in $O(N)$ total time without character-level shifting.

## Optimal
### Intuition
Trim outer whitespace, split into word tokens via `\s+`, reverse the token array using two pointers, and join with a single space.

### Approach
1. Trim `A` and split using `split("\\s+")` into `String[] words`.
2. Handle blank/empty input (`trimmed.isEmpty()` $\rightarrow$ return `""`).
3. Swap `words[left]` and `words[right]` while `left < right`, moving `left++` and `right--`.
4. Return `String.join(" ", words)`.

### Java Code
```java
public class Solution {
    public static String reverseWordsOptimal(String A) {
        if (A == null) return "";
        String trimmed = A.trim();
        if (trimmed.isEmpty()) return "";

        String[] words = trimmed.split("\\s+");
        int left = 0;
        int right = words.length - 1;

        while (left < right) {
            String temp = words[left];
            words[left] = words[right];
            words[right] = temp;
            left++;
            right--;
        }

        return String.join(" ", words);
    }
}
```

### Dry Run
Input: `"  one  two   three  "`
- `trimmed = "one  two   three"`
- `words = ["one", "two", "three"]`
- Swap `words[0]` and `words[2]` $\rightarrow$ `["three", "two", "one"]`
- Joined: `"three two one"`.

### Complexity
- **Time Complexity:** $O(N)$ — `trim()`, `split()`, reversal, and `join()` each run in linear time over input length $N$.
- **Space Complexity:** $O(N)$ — stores the word array and output string.

## Edge Cases
- **Leading, trailing, or multiple internal spaces:** `"  Java   is fun  "` $\rightarrow$ `"fun is Java"`.
- **Empty or spaces-only string (`"   "`):** Returns `""` cleanly without leaving a stray empty token.
- **Single word (`"Hello"`):** Returns `"Hello"`.

## Key Learnings
- Always guard `trimmed.isEmpty()` before splitting on `\s+` so blank strings return `""` deterministically.

## Related Problems
- [[Concept - Strings & Immutability]]

## When to Apply This Pattern
- Reversing or reordering whitespace-delimited tokens while normalizing spacing.

