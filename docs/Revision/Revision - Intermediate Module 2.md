---
module: Intermediate Module 2
type: revision
cycle: Module 2 Complete
---

# Revision Sheet — Intermediate Module 2

## Rapid Formula & Complexity Recall
- **Signed $B$-bit integer range:** $[-2^{B-1}, 2^{B-1} - 1]$ (`int` $\approx \pm 2 \times 10^9$, `long` $\approx \pm 9 \times 10^{18}$). Cast `(long)` before multiplying `int` operands.
- **XOR cancellation:** $x \oplus x = 0$, $x \oplus 0 = x$ $\rightarrow$ [[Single Number]] in $O(N)$ time, $O(1)$ space.
- **2D matrix dimensions:** `mat.length` = rows ($N$), `mat[0].length` = columns ($M$); transpose is $M \times N$ (`ans[c][r] = mat[r][c]`).
- **90° clockwise rotation:** Transpose + reverse each row.
- **Expand around center (palindromes):** Odd `(mid, mid)` and even `(mid, mid + 1)` centers; length after loop is `r - l - 1` in $O(N^2)$ time, $O(1)$ space.
- **Staircase matrix search:** Start at `(0, M - 1)` or `(N - 1, 0)` $\rightarrow$ $O(N + M)$ time, $O(1)$ space.
- **Boyer-Moore majority:** $> N / 2$ (1 candidate) and $> N / 3$ (at most 2 candidates) in $O(N)$ time, $O(1)$ auxiliary space.

## High-Yield Traps to Watch
- Modifying a local array reference parameter (`a = new int[...]`) does not rebind the caller's reference.
- `String` is immutable in Java—avoid `+=` in loops; prefer `char[]` (`new String(chars)`, never `chars.toString()`) or `StringBuilder`.
- In fixed-window average checks ([[SuperStream Engineers]]), both `sum` and `(long) B * C` can reach $10^{14}$—use `long` for both.
- Always verify Boyer-Moore candidates with a second pass when existence is not guaranteed.

## Self-Test Prompts (Answer Before Checking)
1. Why do `a = new int[1]` inside a helper method leave `main`'s array unchanged? $\rightarrow$ [[Concept - Memory Management & Sorting Basics]]
2. Why can there be at most two elements appearing strictly more than $\lfloor N / 3 \rfloor$ times? $\rightarrow$ [[Majority Element II (N by 3)]]
3. Why does the swap variant of Longest Consecutive Ones cap length at `totalOnes`? $\rightarrow$ [[Longest Consecutive Ones (Swap One 0)]]
4. How do `Noble Integers` (strictly smaller) and `Noble Integer (Greater Elements)` differ in scan direction and duplicate handling? $\rightarrow$ [[Noble Integers]] | [[Noble Integer (Greater Elements)]]

## Module 2 File Index (Scaler Syllabus Order)
1. [[Concept - Memory Management & Sorting Basics]]
2. [[Concept - Bit Manipulation Basics]]
3. [[Concept - 2D Matrices]]
4. [[Concept - Strings & Immutability]]
5. [[Lab - 2D Matrices & Strings]]
6. [[Session - Problem Solving 1]]
7. [[Contest 1 - Notes & Takeaways]]
   - [[Noble Integer (Greater Elements)]]
   - [[Alice and Capitalizing]]
   - [[Range Divisibility]]
   - [[SuperStream Engineers]]

