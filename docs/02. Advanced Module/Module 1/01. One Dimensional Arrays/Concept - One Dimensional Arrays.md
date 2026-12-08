---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
type: concept
status: completed
---

# One Dimensional Arrays

## Core Idea & Mental Model
- **Kadane's Algorithm (Max Subarray Sum):** A contiguous subarray ending at index `i` either extends the best subarray ending at `i - 1` (when its running sum is positive) or starts fresh at `A[i]`. Resetting a negative running sum to `0` avoids carrying a net loss into future elements while tracking the global maximum across every step.
- **Difference / Prefix-Sum Range Trick:** Instead of applying an increment `val` element-by-element over a suffix `[s, N - 1]` or range `[s, e]` across $Q$ queries ($O(N \cdot Q)$), record boundary deltas (`+val` at `s` and `-val` at `e + 1` when `e + 1 < N`) and take a single prefix sum at the end in $O(N + Q)$.
- **Merging Sorted Overlapping Intervals:** When intervals are sorted by start time, two intervals `[s1, e1]` and `[s2, e2]` (`s1 <= s2`) overlap iff `s2 <= e1`, merging into `[s1, Math.max(e1, e2)]`.

---

## Key Rules, Formulas & Properties
- **Kadane's State Transition:**
  - Either `currSum = Math.max(A[i], currSum + A[i])` (with `maxSum = Math.max(maxSum, currSum)`), or add `A[i]`, update `maxSum = Math.max(maxSum, currSum)`, and if `currSum < 0` set `currSum = 0`.
  - If all elements are negative, the maximum subarray sum is the **maximum (least negative) element** in the array.
- **Suffix & Range Increment via Prefix Sum:**
  - Suffix `[s, N - 1]` by `+v`: `diff[s] += v`, then prefix sum across `0 .. N - 1`.
  - Range `[s, e]` by `+v`: `diff[s] += v`; if `e + 1 < N`, `diff[e + 1] -= v`; then prefix sum across `0 .. N - 1`.
- **Interval Overlap & Merge (Start-Sorted):**
  - Overlap condition for current merged `[cs, ce]` and next `[s, e]` (`cs <= s`): `s <= ce`.
  - Merged end: `ce = Math.max(ce, e)`.

---

## Step-by-Step Mechanics
1. **Max Subarray Sum:** Initialize `currSum = 0` and `maxSum = Long.MIN_VALUE` (or both to `A[0]`). For each element `x`, add `x` to `currSum`, update `maxSum`, and reset `currSum = 0` if `currSum < 0`.
2. **Range Increment Queries:** Initialize a zero array of size `N`. Process all $Q$ queries in $O(1)$ each by updating boundaries, then compute prefix sums once in $O(N)$.
3. **Merge Sorted Intervals:** Seed the active interval `(cs, ce)` with `intervals[0]`. Scan `i = 1 .. N - 1`: if `intervals[i][0] <= ce`, extend `ce = Math.max(ce, intervals[i][1])`; else commit `(cs, ce)` to the result list and start a new `(cs, ce)` from `intervals[i]`. Append the final `(cs, ce)` after the loop.

---

## Java Implementation / Reference Snippet
```java
public class OneDimensionalRef {
    public static long kadaneMaxSubarray(int[] A) {
        long currSum = 0;
        long maxSum = Long.MIN_VALUE;
        for (int x : A) {
            currSum += x;
            if (currSum > maxSum) {
                maxSum = currSum;
            }
            if (currSum < 0) {
                currSum = 0;
            }
        }
        return maxSum;
    }

    public static long[] rangeIncrement(int n, int[][] queries) {
        long[] diff = new long[n];
        for (int[] q : queries) {
            int s = q[0];
            int e = q[1];
            long v = q[2];
            diff[s] += v;
            if (e + 1 < n) {
                diff[e + 1] -= v;
            }
        }
        for (int i = 1; i < n; i++) {
            diff[i] += diff[i - 1];
        }
        return diff;
    }
}
```

---

## Complexity & Constraint Implications
- **Time Complexity:** $O(N)$ for Kadane's algorithm and interval merging (assuming start-sorted input); $O(N + Q)$ for range increment queries.
- **Space Complexity:** $O(1)$ auxiliary for Kadane's algorithm; $O(N)$ for the difference/result array (or $O(1)$ auxiliary if mutating an existing array in place).
- **Constraint Threshold ($N$):** When $N, Q \le 10^5$, $O(N \cdot Q)$ reaches $\sim 10^{10}$ operations and TLEs; linear / $O(N + Q)$ approaches run well within time limits.

---

## Common Pitfalls & Edge Cases
- **Integer Overflow:** Sums of up to $10^5$ elements of magnitude $10^6$ or $10^9$ exceed `Integer.MAX_VALUE` ($\approx 2.14 \times 10^9$). Use `long` for accumulators and difference arrays.
- **All-Negative Arrays in Kadane's:** Updating `maxSum` *before* resetting `currSum = 0` (or initializing `currSum = maxSum = A[0]`) ensures the largest negative element is returned rather than `0`.
- **Out-of-Bounds at `e + 1`:** Always guard `if (e + 1 < n)` before writing `diff[e + 1] -= v`.
- **Final Interval Not Added:** In interval merging, the last active `(cs, ce)` must be added after the loop finishes.

---

## Connections & Syllabus Flow
- **Prerequisite Topic:** [[Concept - Sliding Window & Contribution Technique]]
- **Next Topic in Syllabus:** [[Concept - Two Dimensional Arrays]]
- **Related Pattern(s):** [[Pattern - Kadane's Algorithm]] | [[Pattern - Difference Array & Prefix Sum]] | [[Pattern - Merge Intervals]]
- **Problems Practicing This Concept:**
  - [[Max Sum Contiguous Subarray]]
  - [[Range Increment Query]]
  - [[Continuous Sum Query]]
  - [[Merge Sorted Overlapping Intervals]]

---

## Active Recall Check
- [ ] Can I explain why Kadane's algorithm updates `maxSum` before resetting a negative running sum to `0`?
- [ ] Can I write the `diff[s] += v` and `if (e + 1 < n) diff[e + 1] -= v` updates and state why prefix sum reconstructs the exact array?
- [ ] Can I state the overlap condition for two start-sorted intervals `[s1, e1]` and `[s2, e2]` and trace the final interval append?


