---
module: Intermediate Module 2
topic: Problem Solving Session 1
pattern: Boyer-Moore Majority Voting
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Majority Element II (N by 3)

## Problem Statement
Given an integer array `nums` of size $N$, return all elements that appear strictly more than $\lfloor N / 3 \rfloor$ times.

## Examples
- **Input:** `nums = [3, 2, 3]`
- **Output:** `[3]`
- **Explanation:** $\lfloor 3 / 3 \rfloor = 1$; `3` appears `2` times ($2 > 1$), while `2` appears once.

## Constraints and Observations
- **Constraints:** $1 \le N \le 5 \times 10^4$, $-10^9 \le nums[i] \le 10^9$.
- **Key Observations:**
  - At most **two** distinct elements can appear strictly more than $\lfloor N / 3 \rfloor$ times (three elements each occurring $\ge \lfloor N / 3 \rfloor + 1$ times would require at least $3(\lfloor N / 3 \rfloor + 1) > N$ items).
  - Cancelling triples of distinct elements preserves any element with frequency $> N / 3$.
  - Every surviving candidate must be verified in a second pass.

## Pattern Recognition
- **Why Boyer-Moore Majority Voting fits:** Extending single-candidate voting to two `(candidate, count)` pairs tracks all possible $> N / 3$ elements in $O(N)$ time and $O(1)$ auxiliary space.

## Brute Force
### Intuition
For each element `nums[i]`, count its total occurrences across `nums` using a nested loop, and add `nums[i]` to the result once if `freq > n / 3`.

### Approach
1. Initialize `result` list.
2. For `i` from `0` to `n - 1`:
   - Count `freq` of `nums[i]` in `nums`.
   - If `freq > n / 3` and `nums[i]` not already in `result`, add `nums[i]`.
3. Convert `result` to `int[]` and return.

### Java Code
```java
import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static int[] majorityElementIIBrute(int[] nums) {
        int n = nums.length;
        List<Integer> result = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            int freq = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) {
                    freq++;
                }
            }
            if (freq > n / 3 && !result.contains(nums[i])) {
                result.add(nums[i]);
            }
        }

        int[] ans = new int[result.size()];
        for (int i = 0; i < result.size(); i++) {
            ans[i] = result.get(i);
        }
        return ans;
    }
}
```

### Dry Run
Input: `nums = [1, 2]` ($n / 3 = 0$)
- `1` appears once ($1 > 0$), `2` appears once ($1 > 0$) $\rightarrow$ `[1, 2]`.

### Complexity
- **Time Complexity:** $O(N^2)$.
- **Space Complexity:** $O(1)$ auxiliary (excluding output of at most 2 elements).

## Better
### Intuition
Use a `HashMap<Integer, Integer>` to count frequencies in one pass, then collect every key with `count > n / 3`.

### Approach
1. Count frequencies of all `nums[i]` in `map`.
2. Collect keys where `map.get(key) > n / 3`.
3. Return as `int[]`.

### Java Code
```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Solution {
    public static int[] majorityElementIIBetter(int[] nums) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();

        for (int x : nums) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);
        }

        List<Integer> result = new ArrayList<>();
        for (Map.Entry<Integer, Integer> entry : freq.entrySet()) {
            if (entry.getValue() > n / 3) {
                result.add(entry.getKey());
            }
        }

        int[] ans = new int[result.size()];
        for (int i = 0; i < result.size(); i++) {
            ans[i] = result.get(i);
        }
        return ans;
    }
}
```

### Dry Run
Input: `nums = [1, 1, 1, 3, 3, 2, 2, 2]` ($n / 3 = 2$)
- `1` appears `3` times ($3 > 2$) and `2` appears `3` times ($3 > 2$) $\rightarrow$ `[1, 2]`.

### Complexity
- **Time Complexity:** $O(N)$ average.
- **Space Complexity:** $O(N)$ for the `HashMap`.

## Optimal
### Intuition
Maintain two candidates (`cand1`, `cand2`) and two counts (`c1`, `c2`). Match against existing candidates first; if a counter is `0` and the element does not match the other candidate, assign it; otherwise decrement both counters. Verify both candidates in a second pass.

### Approach
1. Initialize `cand1 = 0, c1 = 0, cand2 = 0, c2 = 0`.
2. First pass over `nums`:
   - If `nums[i] == cand1`, `c1++`.
   - Else if `nums[i] == cand2`, `c2++`.
   - Else if `c1 == 0`, `cand1 = nums[i]; c1 = 1;`.
   - Else if `c2 == 0`, `cand2 = nums[i]; c2 = 1;`.
   - Else `c1--; c2--;`.
3. Second pass: count actual occurrences `count1` and `count2` of `cand1` and `cand2`.
4. Add `cand1` if `count1 > n / 3`, and add `cand2` (if distinct from `cand1`) if `count2 > n / 3`.

### Java Code
```java
import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static int[] majorityElementIIOptimal(int[] nums) {
        int n = nums.length;
        int cand1 = 0, c1 = 0;
        int cand2 = 0, c2 = 0;

        for (int i = 0; i < n; i++) {
            if (nums[i] == cand1 && c1 > 0) {
                c1++;
            } else if (nums[i] == cand2 && c2 > 0) {
                c2++;
            } else if (c1 == 0) {
                cand1 = nums[i];
                c1 = 1;
            } else if (c2 == 0) {
                cand2 = nums[i];
                c2 = 1;
            } else {
                c1--;
                c2--;
            }
        }

        int count1 = 0;
        int count2 = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] == cand1) {
                count1++;
            } else if (nums[i] == cand2) {
                count2++;
            }
        }

        List<Integer> result = new ArrayList<>();
        if (count1 > n / 3) {
            result.add(cand1);
        }
        if (count2 > n / 3) {
            result.add(cand2);
        }

        int[] ans = new int[result.size()];
        for (int i = 0; i < result.size(); i++) {
            ans[i] = result.get(i);
        }
        return ans;
    }
}
```

### Dry Run
Input: `nums = [1, 2, 1, 2, 3]` ($n / 3 = 1$)
- `1`: `cand1=1, c1=1`
- `2`: `cand2=2, c2=1`
- `1`: `c1=2`
- `2`: `c2=2`
- `3`: `c1=1, c2=1`
- Counts: `1` appears `2` times ($2 > 1$), `2` appears `2` times ($2 > 1$) $\rightarrow$ `[1, 2]`.

### Complexity
- **Time Complexity:** $O(N)$ — two linear passes.
- **Space Complexity:** $O(1)$ auxiliary (output array has at most $2$ elements).

## Edge Cases
- **At most two answers:** Any array of size $N$ yields `0`, `1`, or `2` elements with count $> \lfloor N / 3 \rfloor$.
- **All identical elements (`[5, 5, 5]`):** `cand1 = 5, count1 = 3 > 1`, `count2 = 0`, returning `[5]` once.

## Key Learnings
- A $\lfloor N / k \rfloor$ majority generalization allows at most $k - 1$ distinct candidates and requires explicit count verification after cancellation.

## Related Problems
- [[Majority Element I (N by 2)]]

## When to Apply This Pattern
- Finding all elements appearing strictly more than $\lfloor N / 3 \rfloor$ times in linear time and constant auxiliary space.

