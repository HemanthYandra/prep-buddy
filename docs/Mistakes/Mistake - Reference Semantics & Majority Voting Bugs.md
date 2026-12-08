---
module: Intermediate Module 2
type: mistake-log
error_category: logic
resolved: true
---

# Mistake: Reference Semantics & Majority Voting Bugs (Module 2 Audit)

## Where It Happened
- [[Concept - Memory Management & Sorting Basics]] (pass-by-value vs. array references)
- [[Concept - Strings & Immutability]] (`String` immutability and indexing)
- [[Majority Element II (N by 3)]] (candidate update when `c1 == 0`)

## What I Did Wrong
1. Confusing mutating an array element (`a[0] = 50`) with reassigning a parameter reference (`a = new int[1]`).
2. Writing `A[i]` or `A.size()` on Java `String` instead of `A.charAt(i)` / `A.toCharArray()` and `A.length()`.
3. In Boyer-Moore `N / 3`, not resetting `cand1` when `c1 == 0` if `nums[i] == cand2`.

## Rule to Remember Next Time
- Java always passes values/references by copy; use `char[]` or `StringBuilder` for character/string building.
- Check existing positive-count candidates first in multi-candidate voting before assigning a zero-count slot.