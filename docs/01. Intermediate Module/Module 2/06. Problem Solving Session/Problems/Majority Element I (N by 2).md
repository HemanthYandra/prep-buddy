---
module: Intermediate Module 2
topic: Problem Solving Session 1
pattern: Boyer-Moore Majority Voting
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Majority Element I (N by 2)

## Problem Statement
Given an integer array `nums` of size $N$, return the **majority element**—an element that appears strictly more than $\lfloor N / 2 \rfloor$ times.

## Examples
- **Input:** `nums = [2, 2, 1, 1, 1, 2, 2]`
- **Output:** `2`
- **Explanation:** `2` appears `4` times out of $7$ ($\lfloor 7 / 2 \rfloor = 3$, and $4 > 3$).

## Constraints and Observations
- **Constraints:** $1 \le N \le 5 \times 10^4$, $-10^9 \le nums[i] \le 10^9$.
- **Key Observations:**
  - Because a majority element occurs $> N / 2$ times, pairing distinct elements off against each other leaves the majority element with net positive votes.
  - When existence is **not** guaranteed, a second pass must count occurrences of `candidate` and verify `freq > n / 2`.

## Pattern Recognition
- **Why Boyer-Moore Majority Voting fits:** Net-majority cancellation tracks one candidate and one counter in $O(N)$ time and $O(1)$ space.

## Brute Force
### Intuition
For each element `nums[i]`, count how many times it appears in `nums` using an inner loop, and return the first element with count $> n / 2$.

### Approach
1. For `i` from `0` to `n - 1`:
   - Count `freq` of `nums[i]` in `nums`.
   - If `freq > n / 2`, return `nums[i]`.
2. Return `-1`.

### Java Code
```java
public class Solution {
    public static int majorityElementBrute(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            int freq = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) {
                    freq++;
                }
            }
            if (freq > n / 2) {
                return nums[i];
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `nums = [3, 2, 3]` ($n / 2 = 1$)
- `3` appears twice ($2 > 1$) $\rightarrow$ returns `3`.

### Complexity
- **Time Complexity:** $O(N^2)$ (TLE for $N = 5 \times 10^4$).
- **Space Complexity:** $O(1)$.

## Better
### Intuition
Count element frequencies in a `HashMap<Integer, Integer>`, then return the key whose frequency exceeds `n / 2`.

### Approach
1. Populate `map` with frequencies of each `nums[i]`.
2. Iterate entries of `map`; if `value > n / 2`, return `key`.
3. Return `-1`.

### Java Code
```java
import java.util.HashMap;
import java.util.Map;

public class Solution {
    public static int majorityElementBetter(int[] nums) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();

        for (int x : nums) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);
        }

        for (Map.Entry<Integer, Integer> entry : freq.entrySet()) {
            if (entry.getValue() > n / 2) {
                return entry.getKey();
            }
        }
        return -1;
    }
}
```

### Dry Run
Input: `nums = [2, 2, 1, 2]` ($n / 2 = 2$)
- Frequencies: `2 -> 3`, `1 -> 1`; `3 > 2` $\rightarrow$ returns `2`.

### Complexity
- **Time Complexity:** $O(N)$ average.
- **Space Complexity:** $O(N)$ for the `HashMap`.

## Optimal
### Intuition
Maintain `candidate` and `count`. If `count == 0`, adopt `nums[i]` as `candidate`; increment `count` if `nums[i] == candidate`, else decrement `count`. Run a verification pass to confirm `candidateCount > n / 2`.

### Approach
1. Initialize `candidate = 0`, `count = 0`.
2. First pass over `nums`:
   - If `count == 0`, set `candidate = nums[i]`.
   - Increment `count` if `nums[i] == candidate`, else decrement `count`.
3. Second pass: count `candidateCount` of `candidate` in `nums`.
4. Return `candidate` if `candidateCount > n / 2`, else `-1`.

### Java Code
```java
public class Solution {
    public static int majorityElementOptimal(int[] nums) {
        int n = nums.length;
        int candidate = 0;
        int count = 0;

        for (int i = 0; i < n; i++) {
            if (count == 0) {
                candidate = nums[i];
            }
            if (nums[i] == candidate) {
                count++;
            } else {
                count--;
            }
        }

        int candidateCount = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] == candidate) {
                candidateCount++;
            }
        }

        return (candidateCount > n / 2) ? candidate : -1;
    }
}
```

### Dry Run
Input: `nums = [2, 2, 1, 1, 1, 2, 2]`
| `i` | `nums[i]` | `candidate` | `count` |
| :--- | :--- | :--- | :--- |
| `0` | `2` | `2` | `1` |
| `1` | `2` | `2` | `2` |
| `2` | `1` | `2` | `1` |
| `3` | `1` | `2` | `0` |
| `4` | `1` | `1` | `1` |
| `5` | `2` | `1` | `0` |
| `6` | `2` | `2` | `1` |

Verification: `2` appears `4` times ($4 > 3$) $\rightarrow$ returns `2`.

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes.
- **Space Complexity:** $O(1)$.

## Edge Cases
- **Single-element array (`[7]`):** `7` appears once ($1 > 0$) $\rightarrow$ returns `7`.
- **No majority element exists (when unguaranteed):** Verification pass returns `-1`.

## Key Learnings
- Always verify the surviving Boyer-Moore candidate with a second pass unless the problem explicitly guarantees a majority element exists.

## Related Problems
- [[Majority Element II (N by 3)]]

## When to Apply This Pattern
- Finding a strict majority element ($> N / 2$) in linear time and constant auxiliary space.

