---
type: revision-hub
track: Intermediate
module: Intermediate Module 1
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Revision Hub: Intermediate Module 1

## Core Topics & Concept Notes
- [[Concept - Intro to Arrays]]
- [[Concept - Prefix Sum & Carry Forward]]
- [[Concept - Sliding Window & Contribution Technique]]

## Patterns Mastered in This Module
- [[Pattern - Two Pointers (Opposite Ends)]]
- [[Pattern - Prefix Sum]]
- [[Pattern - Parity Prefix Sum (Index-Shift)]]
- [[Pattern - Carry Forward]]
- [[Pattern - Fixed-Size Sliding Window]]
- [[Pattern - Contribution Technique]]

## High-Yield Mental Models & Formulas
- **Three-Reversal Right Rotation by $B$:** Reduce $B = B \bmod N$, then reverse $[0, N - 1]$, reverse $[0, B - 1]$, and reverse $[B, N - 1]$.
- **1D Range Sum Query $[L, R]$:** $\text{sum}(L, R) = (L == 0)\ ?\ \text{pref}[R] : \text{pref}[R] - \text{pref}[L - 1]$.
- **Equilibrium Index ($O(1)$ Space):** $\text{rightSum} = \text{totalSum} - \text{leftSum} - A[i]$.
- **Parity Flip on Element Removal (`Special Index`):** Removing $A[i]$ preserves index parities in $[0, i - 1]$ and **inverts** parities (`even` $\leftrightarrow$ `odd`) in $[i + 1, N - 1]$:
  - $\text{evenSum} = \text{even}[0..i-1] + \text{odd}[i+1..N-1]$
  - $\text{oddSum} = \text{odd}[0..i-1] + \text{even}[i+1..N-1]$
- **Fixed-Size Sliding Window of Length $K$:**
  - Total windows in array of size $N$: $N - K + 1$.
  - Transition from $[s - 1, e - 1]$ to $[s, e]$: $\text{sum} = \text{sum} - A[s - 1] + A[e]$.
  - Minimum swaps to group elements $\le B$: count total elements $K = \text{count}(A[i] \le B)$, then find the window of size $K$ with the **minimum** count of bad elements ($A[j] > B$).
- **Variable-Size Sliding Window (Non-Negative Elements):**
  - Expand right pointer `e`, shrink left pointer `s` while window violates bound (`sum > B` or `sum >= B`).
  - Number of valid subarrays ending at `e` with sum `< B`: `e - s + 1`.
- **Subarray Contribution Formula:** Element $A[i]$ belongs to $(i + 1) \times (N - i)$ subarrays, contributing $(long)\ A[i] \times (i + 1) \times (N - i)$ to the sum of all subarray sums.

## Problems Solved (By Topic)

### 02. Intro to Arrays
- **Assignment:**
  - [[Good Pair]]
  - [[Max Min of an Array]]
  - [[Array Rotation]]
  - [[Reverse in a Range]]
- **Homework:**
  - [[Time to Equality]]
  - [[Second Largest]]
  - [[Linear Search - Multiple Occurrences]]
  - [[Count of Elements]]

### 04. Prefix Sum & Carry Forward
- **Assignment:**
  - [[Range Sum Query]]
  - [[Sum of Even Indexed Elements in a Range]]
  - [[AG Pairs]]
  - [[Leaders in an Array]]
  - [[Generate All Subarrays]]
  - [[Subarray in Given Range]]
- **Homework:**
  - [[Equilibrium Index of an Array]]
  - [[In-place Prefix Sum]]
  - [[Sum of Odd Indexed Elements in a Range]]
  - [[Special Index]]
  - [[Even Numbers in a Range]]
  - [[Odd Numbers in a Range]]
  - [[Best Time to Buy and Sell Stocks I]]
  - [[Smallest Subarray with Min and Max]]

### 06. Sliding Window & Contribution Technique
- **Assignment:**
  - [[Sum of All Subarrays]]
  - [[Maximum Subarray Easy]]
  - [[Subarray with Given Sum and Length]]
  - [[Max Sum Subarray of Size K]]
- **Homework:**
  - [[Minimum Swaps]]
  - [[Subarray with Least Average]]
  - [[Counting Subarrays Easy]]
  - [[Good Subarrays Easy]]
  - [[Minimum Sum Subarray of Size K]]
  - [[Average of Every Subarray of Size K]]
  - [[SuperStream Engineers]]

## Critical Mistakes to Watch Out For
- [[Mistake - Array Boundaries, In-Place Mutation & Overflow]]