---
module: Intermediate Module 2
topic: Bit Manipulation Basics
pattern: XOR Cancellation
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Single Number

## Problem Statement
Given a non-empty integer array `arr` where every element appears **twice** except for **one** element that appears **once**, find and return that single element.

## Examples
- **Input:** `arr = [1, 4, 5, 5, 4, 2, 1]`
- **Output:** `2`
- **Explanation:** `1`, `4`, and `5` each appear twice and cancel out; `2` appears once and remains.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le arr[i] \le 10^9$.
- **Key Observations:**
  - $x \oplus x = 0$ for any integer $x$.
  - $x \oplus 0 = x$ for any integer $x$.
  - XOR is associative and commutative, so pairing identical elements in any order cancels them to `0`, leaving only the unique element.

## Pattern Recognition
- **Why XOR Cancellation fits:** Every duplicate value occurs an even number of times (twice), so bitwise XOR across all elements eliminates every pair in $O(1)$ space.

## Brute Force
### Intuition
For each element `arr[i]`, count how many times it occurs in `arr` using a nested loop, and return the element whose frequency is `1`.

### Approach
1. For `i` from `0` to `n - 1`:
   - Count `freq` of `arr[i]` across `0 .. n - 1`.
   - If `freq == 1`, return `arr[i]`.
2. Return `-1` (fallback).

### Java Code
```java
public class Solution {
    public static int singleNumberBrute(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n; i++) {
            int freq = 0;
            for (int j = 0; j < n; j++) {
                if (arr[j] == arr[i]) {
                    freq++;
                }
            }
            if (freq == 1) {
                return arr[i];
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `arr = [4, 1, 2, 1, 2]`
- `4` has frequency `1` $\rightarrow$ returns `4`.

### Complexity
- **Time Complexity:** $O(N^2)$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Initialize `xorVal = 0` and XOR every element of `arr` into `xorVal`. All paired numbers cancel out (`x ^ x = 0`), leaving the single number.

### Approach
1. Initialize `int xorVal = 0`.
2. Loop `i` from `0` to `n - 1`:
   - `xorVal = xorVal ^ arr[i];`
3. Return `xorVal`.

### Java Code
```java
public class Solution {
    public static int singleNumberOptimal(int[] arr) {
        int xorVal = 0;
        for (int i = 0; i < arr.length; i++) {
            xorVal ^= arr[i];
        }
        return xorVal;
    }
}
```

### Dry Run
Input: `arr = [1, 4, 5, 5, 4, 2, 1]`
| Step | `arr[i]` | `xorVal` After Step |
| :--- | :--- | :--- |
| 1 | `1` | `1` |
| 2 | `4` | `5` |
| 3 | `5` | `0` |
| 4 | `5` | `5` |
| 5 | `4` | `1` |
| 6 | `2` | `3` |
| 7 | `1` | `2` |

### Complexity
- **Time Complexity:** $O(N)$ — single pass over all elements.
- **Space Complexity:** $O(1)$ — single integer accumulator.

## Edge Cases
- **Single-element array (`[9]`):** `0 ^ 9 = 9`.
- **Negative numbers (`[-3, 7, -3]`):** Two's complement bits match identically for identical ints, so `(-3) ^ (-3) = 0`, returning `7`.

## Key Learnings
- Bitwise XOR acts as parity cancellation across every bit position independently, allowing $O(1)$-space isolation of an odd-frequency element when all others appear an even number of times.

## Related Problems
- [[Concept - Bit Manipulation Basics]]

## When to Apply This Pattern
- Finding a unique element in an array where every other element appears an even number of times (or paired twice) with an $O(1)$ space constraint.

