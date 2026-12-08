---
module: Intermediate Module 2
topic: Lab Session on 2D Matrices & Strings
type: lab
status: completed
---

# Lab Session: 2D Matrices & Strings

## Lab Overview & Problem Index
1. [[Transpose of a Matrix]] — Mapping `mat[r][c]` to `ans[c][r]` for an $N \times M$ matrix.
2. [[Rotate Matrix by 90 Degrees]] — Clockwise $90^\circ$ rotation via transpose + row reversal.
3. [[Longest Consecutive Ones (Replace One 0)]] — Max consecutive `1`s after replacing at most one `0` with `1`.
4. [[Longest Consecutive Ones (Swap One 0)]] — Max consecutive `1`s after swapping at most one `0` with an existing `1`.
5. [[Reverse String Word by Word]] — Trimming, splitting on `\s+`, reversing word order with two pointers, and joining.

---

## Key Takeaways from the Lab
- **Rectangular transpose:** An $N \times M$ matrix has transpose dimensions $M \times N$ (`ans[c][r] = mat[r][c]`).
- **Two ways to linearize consecutive-1s-with-one-zero:**
  - *Expand around every `0`:* `l + r + 1` (capped by `totalOnes` for swap variant) in $O(N)$ time and $O(1)$ space.
  - *Sliding window (`left` to `right`):* Maintain at most one `'0'` in `[left .. right]`; window length is `right - left + 1` (capped by `totalOnes` for swap variant) in $O(N)$ time and $O(1)$ space.

---

## Connections
- Previous Topic: [[Concept - Strings & Immutability]]
- Next Topic: [[Session - Problem Solving 1]]

