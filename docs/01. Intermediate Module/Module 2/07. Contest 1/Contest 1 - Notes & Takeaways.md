---
module: Intermediate Module 2
topic: Contest 1
type: revision
cycle: Contest 1
---

# Contest 1 — Notes & Takeaways

## Contest Structure & Goal
- Duration: $1.5$ hours ($4$ problems discussed in post-contest review).
- Covers everything learned in **Intermediate Module 1** and **Intermediate Module 2** (`Sorting`, `Strings`, `Prefix Sum`, and `Fixed-Size Sliding Window`).

---

## Contest 1 Problem Index & Patterns
1. [[Noble Integer (Greater Elements)]] — **Pattern:** Sorting & Carry Forward ($O(N \log N)$ time, $O(1)$ space).
2. [[Alice and Capitalizing]] — **Pattern:** String Linear Scan + `char[]` In-Place Transformation ($O(N)$ time, $O(N)$ space).
3. [[Range Divisibility]] — **Pattern:** Prefix Sum over Indicator Marks ($O(N + Q)$ time, $O(N)$ space).
4. [[SuperStream Engineers]] — **Pattern:** Fixed-Size Sliding Window + Overflow Avoidance ($O(N)$ time, $O(1)$ space).

---

## Key Contest Takeaways & Pitfalls Caught
- **Avoid integer division / multiplication overflow in `SuperStream Engineers`:** With $N \le 10^5$, $A[i] \le 10^9$, and $C \le 10^9$, both `sum` (up to $10^{14}$) and `(long) B * C` (up to $10^{14}$) overflow 32-bit `int`. Always declare `long sum` and compare `sum <= (long) B * C` (or `sum / B <= C` using `long sum`).
- **String immutability in `Alice and Capitalizing`:** Convert `A` to `char[]` (or use `StringBuilder`), capitalize from the first occurrence of `B` onward, and return `new String(arr)`.
- **Duplicates in `Noble Integer (Greater Elements)`:** When sorting ascending and scanning right-to-left (`N - 2` down to `0`), update `greaterCount = N - 1 - i` **only** when `A[i] != A[i + 1]`.

---

## Linked Mistakes & Revision
- Related Mistake Logs: [[Mistake - Integer Overflow & Loop Bound Bugs]] | [[Mistake - Reference Semantics & Majority Voting Bugs]]
- Next Syllabus Session: [[Session - Problem Solving 1]]
- Module Revision Sheet: [[Revision - Intermediate Module 2]]

