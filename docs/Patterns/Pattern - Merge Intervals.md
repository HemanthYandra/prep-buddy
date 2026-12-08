---
pattern: Merge Intervals
type: pattern
first_seen_in: Advanced Module 1 — One Dimensional Arrays
---

# Pattern: Merge Intervals

## When to Use It (Signals in Problem Statement & Constraints)
- Given a collection of intervals `[start, end]` (either already sorted by `start` or sortable in $O(N \log N)$), you need to merge overlapping/touching intervals, insert a new interval, find free gaps, or count/resolve interval conflicts.
- Input constraints like $N \le 10^5$, where an $O(N^2)$ pairwise comparison would time out and an $O(N)$ scan on sorted intervals (or $O(N \log N)$ after sorting) is required.

## Core Mechanics & Invariant
- **What state is maintained:**
  - `(s1, e1)` (or `(cs, ce)`): the start and end of the currently active merged interval.
  - `ans`: the list of non-overlapping intervals finalized strictly prior to the current active interval.
- **How state updates per step:**
  - Assuming intervals are sorted by `start` in non-decreasing order (`s1 <= s2` for the next interval `[s2, e2]`):
    - **Overlap / Touching (`s2 <= e1`):** Extend the current interval's end using `e1 = Math.max(e1, e2)`. (Updating `s1` is unnecessary when `s1 <= s2` already holds.)
    - **Non-overlapping (`s2 > e1`):** Commit `[s1, e1]` to `ans`, then start a new active interval `s1 = s2; e1 = e2;`.
  - **Post-loop flush:** Always add the final active interval `[s1, e1]` after the loop terminates.

## Standard Java Skeleton
```java
import java.util.ArrayList;

public class MergeIntervalsTemplate {
    public static ArrayList<ArrayList<Integer>> mergeSortedIntervals(ArrayList<ArrayList<Integer>> A) {
        ArrayList<ArrayList<Integer>> ans = new ArrayList<>();
        if (A == null || A.isEmpty()) {
            return ans;
        }

        int s1 = A.get(0).get(0);
        int e1 = A.get(0).get(1);

        for (int i = 1; i < A.size(); i++) {
            int s2 = A.get(i).get(0);
            int e2 = A.get(i).get(1);

            if (s2 <= e1) {
                e1 = Math.max(e1, e2);
            } else {
                ans.add(makeInterval(s1, e1));
                s1 = s2;
                e1 = e2;
            }
        }

        ans.add(makeInterval(s1, e1));
        return ans;
    }

    private static ArrayList<Integer> makeInterval(int start, int end) {
        ArrayList<Integer> interval = new ArrayList<>(2);
        interval.add(start);
        interval.add(end);
        return interval;
    }
}
```

## Complexity Profile
- **Typical Time Complexity:** $O(N)$ when intervals are already sorted by start time; $O(N \log N)$ if sorting by start time is needed first.
- **Typical Space Complexity:** $O(1)$ auxiliary space beyond the output list `ans` (plus $O(\log N)$ or $O(N)$ stack/sort space if sorting is performed).

## Common Pitfalls
- **Overwriting `e1 = e2` instead of `e1 = Math.max(e1, e2)`:** Drops an earlier longer end boundary when `[s2, e2]` lies completely inside `[s1, e1]` (e.g., `[1, 10]` followed by `[2, 3]`).
- **Forgetting to add the last interval after the loop:** Leaves the final merged interval out of `ans`.
- **Missing empty/null check before `A.get(0)`:** Throws `IndexOutOfBoundsException` or `NullPointerException` on empty/null inputs.
- **Using `a - b` in custom comparators with large coordinates:** Can overflow 32-bit `int`; prefer `Integer.compare(a.get(0), b.get(0))`.

## Problems Practicing This Pattern
- [[Merge Sorted Overlapping Intervals]]
- [[Concept - One Dimensional Arrays]]