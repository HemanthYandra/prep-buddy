---
type: mistake-log
module: Intermediate Module 1
error_category: overflow
resolved: true
date: 2026-11-27
---

# Mistake: Array Boundaries, In-Place Mutation & Intermediate Overflow

## Where It Happened
- **Problem / Concept Notes:** [[Sum of All Subarrays]] | [[Range Sum Query]] | [[Second Largest]] | [[In-place Prefix Sum]]

## What I Did Wrong
1. **Parenthesizing `int * int` before widening to `long` (`Sum of All Subarrays`):** Writing `(long)(A[i]) * ((i + 1) * (n - i))` evaluates `((i + 1) * (n - i))` in 32-bit `int` first before multiplying by `(long) A[i]`. For $N = 10^5$ and $i = 50{,}000$, $50{,}001 \times 50{,}000 = 2.5 \times 10^9 > \text{Integer.MAX\_VALUE}$, silently overflowing to a negative number.
2. **Using `int[]` for cumulative/window sums when $N \cdot \max(|A[i]|) > 2 \times 10^9$:** In `Range Sum Query` ($N \le 10^5, A[i] \le 10^9$) or `Subarray with Least Average` ($N \le 10^5, |A[i]| \le 10^5$), cumulative sums reach $10^{14}$ or $10^{10}$ and overflow `int`.
3. **Sentinel `Integer.MIN_VALUE` collision (`Second Largest`):** Initializing `secondMax = Integer.MIN_VALUE` and checking `if (secondMax == Integer.MIN_VALUE) return -1;` works when constraints guarantee $A[i] \ge 0$, but fails if `Integer.MIN_VALUE` is an actual element in the array.
4. **Checking odd numbers with `x % 2 == 1` instead of `x % 2 != 0`:** In Java, `-5 % 2 == -1`, so `x % 2 == 1` misses negative odd integers.

## Why It Failed
- Java evaluates inner parenthesized expressions using the types of their operands (`int * int -> int`) before widening to `long` for the outer multiplication.
- 32-bit signed `int` caps at $2{,}147{,}483{,}647$ ($\approx 2.14 \times 10^9$), wrapping silently on overflow.

## Buggy Code vs. Corrected Fix (Java)
```java
// Buggy snippets
// 1. Inner parentheses force 32-bit int multiplication first
long contribution = (long)(A[i]) * ((i + 1) * (n - i));

// 2. Fails on negative odd numbers in Java
if (A[i] % 2 == 1) count++;

// 3. Sentinel collision if Integer.MIN_VALUE appears in A
int max = Integer.MIN_VALUE, secondMax = Integer.MIN_VALUE;
```

```java
// Corrected snippets
// 1. Left-to-right promotion in 64-bit long (no inner int*int grouping)
long contribution = (long) A[i] * (i + 1) * (n - i);

// 2. Works for both positive and negative odd integers
if (A[i] % 2 != 0) count++;

// 3. Safe sentinel when inputs span full 32-bit int range
long max = Long.MIN_VALUE, secondMax = Long.MIN_VALUE;
```

## Rule to Remember Next Time
- **Never group `int * int` inside parentheses** when widening to `long`; put `(long)` on the leftmost factor and multiply left-to-right.
- Use `long` for prefix sums, window sums, and pair sums whenever $N \cdot \max(|A[i]|)$ can exceed $2 \times 10^9$.
- Always test odd parity with `x % 2 != 0`, and use `Long.MIN_VALUE` when `Integer.MIN_VALUE` could exist in the input.