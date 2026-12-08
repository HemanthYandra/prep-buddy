---
module: Intermediate Module 1
type: mistake-log
error_category: overflow
resolved: true
---

# Mistake: Integer Overflow & Loop Bound Bugs (Module 1 Audit)

## Where It Happened
- [[Concept - Time & Space Complexity]] (`countFactors`)
- [[Sum of All Subarray Sums]] (`(i + 1) * (n - i)`)
- [[Rotate Array Right by K]] (`k >= n`)
- [[Lab - TC, SC, Output & Debugging]] (loop bounds)

## What I Did Wrong
1. Starting factor loops at `i = 0` (`N % 0` throws `ArithmeticException`) or using `i * i <= N` (overflows `int` near `Integer.MAX_VALUE`).
2. Multiplying `(i + 1) * (n - i)` as `int` before storing in `long`.
3. Reversing `[0, k - 1]` without normalizing `k = k % n` first.
4. Using `i <= arr.length` instead of `i < arr.length` or `i != 10` with step `i += 2`.

## Rule to Remember Next Time
- Always start divisor loops at `i = 1` and bound with `i <= N / i`.
- Cast `(long)` **before** multiplying indices or array values.
- Normalize cyclic offsets with `k = k % n` before slicing arrays.