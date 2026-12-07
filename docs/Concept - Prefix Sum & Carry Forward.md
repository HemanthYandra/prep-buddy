---
module: Intermediate Module 1
topic: Prefix Sum & Carry Forward
type: concept
status: completed
---

# Prefix Sum & Carry Forward

## Core Idea & Mental Model
- **Prefix Sum:** Precompute cumulative running totals in `pf[]` so any contiguous range query $[L, R]$ reduces from an $O(N)$ loop to a single $O(1)$ subtraction.
- **Carry Forward:** Maintain a running aggregate (count, sum, min/max, or latest index) in a scalar variable while scanning left-to-right or right-to-left, turning $O(N^2)$ pair/subarray scans into $O(N)$ with $O(1)$ space.

---

## 1. Prefix Sum Mechanics

### Definition & Build ($O(N)$ time, $O(N)$ space)
$$pf[i] = \sum_{k=0}^{i} A[k] \implies pf[i] = pf[i - 1] + A[i] \quad (i \ge 1)$$

```java
public static long[] buildPrefixSum(int[] A) {
    int n = A.length;
    long[] pf = new long[n];
    pf[0] = A[0];
    for (int i = 1; i < n; i++) {
        pf[i] = pf[i - 1] + A[i];
    }
    return pf;
}
```

### Range Query Formula ($O(1)$ per query)
$$\text{sum}(L, R) = \begin{cases} pf[R] & \text{if } L = 0 \\ pf[R] - pf[L - 1] & \text{if } L > 0 \end{cases}$$

- **Total complexity for $Q$ queries:** $O(N + Q)$ time instead of $O(N \cdot Q)$.
- **In-Place Variant ($O(1)$ extra space):** Overwrite `A[i] = A[i - 1] + A[i]` directly when the original array values are no longer needed.
- **Overflow Warning:** Always use `long[]` for prefix sums when $N \le 10^5$ and $|A[i]| \le 10^9$.

### Filtered Prefix Sums (Even / Odd Positions)
Treat excluded indices as contributing `0`:
- **Even-indexed prefix sum (`PSe`):** `PSe[0] = A[0]`; for $i \ge 1$, add `A[i]` if `i % 2 == 0`, else copy `PSe[i - 1]`.
- **Odd-indexed prefix sum (`PSo`):** `PSo[0] = 0`; for $i \ge 1$, add `A[i]` if `i % 2 == 1`, else copy `PSo[i - 1]`.

---

## 2. Subarrays Fundamentals
- A **subarray** is a **contiguous** slice of an array in its original left-to-right order (unlike a subsequence, which may skip elements).
- Subarray $[s, e]$ has length $e - s + 1$.
- **Total number of subarrays** in an array of size $N$:
  $$N + (N - 1) + \dots + 1 = \frac{N(N + 1)}{2}$$
- Generating and printing all subarrays requires three nested loops (`s`, `e`, `k`) and takes **$O(N^3)$** time.

---

## Connections & Problems
- Related Patterns: [[Pattern - Prefix Sum]] | [[Pattern - Carry Forward]]
- Previous Topic: [[Lab - TC, SC, Output & Debugging]]
- Next Topic: [[Lab - Prefix Sum & Carry Forward]]
- Problems Practicing This Topic:
  - [[AG Pairs]]
  - [[Smallest Subarray with Min and Max]]

