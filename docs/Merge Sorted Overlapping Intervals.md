---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Lecture
pattern: Merge Intervals
difficulty: medium
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Merge Sorted Overlapping Intervals

## Problem Statement
Given a collection of intervals `A` sorted in non-decreasing order by their start values, merge all overlapping intervals and return the resulting list of non-overlapping intervals.

## Examples
**Example 1:**
- **Input:** `A = [[0, 2], [1, 4], [5, 6], [6, 8], [7, 10], [8, 9], [12, 14]]`
- **Output:** `[[0, 4], [5, 10], [12, 14]]`
- **Explanation:**
  - `[0, 2]` and `[1, 4]` overlap (`1 <= 2`) $\rightarrow$ `[0, 4]`.
  - `[5, 6]`, `[6, 8]`, `[7, 10]`, and `[8, 9]` merge into `[5, 10]` (touching endpoints like `6 <= 6` overlap).
  - `[12, 14]` does not overlap `[5, 10]` (`12 > 10`) $\rightarrow$ `[12, 14]`.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $-10^9 \le \text{start} \le \text{end} \le 10^9$, intervals already sorted by start time.
- **Key Observations:**
  - Since `A` is already sorted by start time (`s1 <= s2` for consecutive intervals), two intervals `[s1, e1]` and `[s2, e2]` overlap if and only if `s2 <= e1`.
  - Because `s1 <= s2` already holds for sorted starts, the merged start remains `s1` (`Math.min(s1, s2)` is redundant), and the merged end becomes `Math.max(e1, e2)`.
  - When `s2 > e1`, there is no overlap: commit `[s1, e1]` to `ans` and start a new active interval `(s2, e2)`. Always commit the final active interval after the loop ends.

## Pattern Recognition
- **Why this pattern fits:** Sorting by start time places any interval that can overlap `[s1, e1]` immediately next to it, allowing a single linear pass with $O(1)$ active state (`s1`, `e1`).

## Brute Force
### Intuition
Repeatedly scan the interval list and merge any pair of intervals that overlap until a full pass makes no merges.

### Approach
1. Copy `A` into a mutable working list.
2. Scan pairs `(i, j)` for overlap (`Math.max(s1, s2) <= Math.min(e1, e2)`).
3. Merge overlapping intervals into `[Math.min(s1, s2), Math.max(e1, e2)]` and repeat until no merges occur.
4. Return the resulting list.

### Java Code
```java
import java.util.ArrayList;

public class Solution {
    public static ArrayList<ArrayList<Integer>> mergeIntervalsBrute(ArrayList<ArrayList<Integer>> A) {
        ArrayList<ArrayList<Integer>> list = new ArrayList<>();
        if (A == null || A.isEmpty()) {
            return list;
        }

        for (ArrayList<Integer> interval : A) {
            list.add(new ArrayList<>(interval));
        }

        boolean merged = true;
        while (merged) {
            merged = false;
            for (int i = 0; i < list.size() && !merged; i++) {
                for (int j = i + 1; j < list.size(); j++) {
                    int s1 = list.get(i).get(0), e1 = list.get(i).get(1);
                    int s2 = list.get(j).get(0), e2 = list.get(j).get(1);

                    if (Math.max(s1, s2) <= Math.min(e1, e2)) {
                        ArrayList<Integer> combined = new ArrayList<>(2);
                        combined.add(Math.min(s1, s2));
                        combined.add(Math.max(e1, e2));
                        list.remove(j);
                        list.remove(i);
                        list.add(i, combined);
                        merged = true;
                        break;
                    }
                }
            }
        }
        return list;
    }
}
```

### Dry Run
| Step | Active Pair | Merged Result |
| :--- | :--- | :--- |
| 1 | `[0, 2]` and `[1, 4]` | `[0, 4]` |
| 2 | `[5, 6]` and `[6, 8]` | `[5, 8]` |

### Complexity
- **Time Complexity:** $O(N^2)$ worst case due to repeated scans and list removals.
- **Space Complexity:** $O(N)$ for the working list.

## Optimal
### Intuition
Track the currently active merged interval `[s1, e1]` starting from `A.get(0)`. For each subsequent interval `[s2, e2]`, extend `e1 = Math.max(e1, e2)` if `s2 <= e1`; otherwise close off `[s1, e1]` into `ans` and start a new active interval `(s2, e2)`.

### Approach
1. Guard empty or null input `A`.
2. Initialize `s1 = A.get(0).get(0)` and `e1 = A.get(0).get(1)`.
3. Loop `i` from `1` to `A.size() - 1`:
   - Read `s2 = A.get(i).get(0)` and `e2 = A.get(i).get(1)`.
   - If `s2 <= e1`: update `e1 = Math.max(e1, e2)`.
   - Else: add `[s1, e1]` to `ans`, then set `s1 = s2` and `e1 = e2`.
4. Insert the final `[s1, e1]` into `ans` and return `ans`.

### Java Code
```java
import java.util.ArrayList;

public class Solution {
    public static ArrayList<ArrayList<Integer>> solve(ArrayList<ArrayList<Integer>> A) {
    
        ArrayList<ArrayList<Integer>> ans = new ArrayList<>();
        
        if (A == null || A.isEmpty()) {
            return ans;
        }

        int s1 = A.get(0).get(0);
        int e1 = A.get(0).get(1);

        for (int i = 1; i < A.size(); i++) {
            int s2 = A.get(i).get(0);
            int e2 = A.get(i).get(1);

            // Overlap -> extend current interval (s1 <= s2 holds for sorted start times)
            if (s2 <= e1) {
                e1 = Math.max(e1, e2);
            }
            // No overlap -> close off current interval and start a new one
            else {
                ans.add(makeInterval(s1, e1));
                s1 = s2;
                e1 = e2;
            }
        }

        // Insert the last interval being tracked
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

### Dry Run
Input: `A = [[1, 10], [2, 3], [4, 5], [9, 12]]`
| Step | `i` | Interval `[s2, e2]` | `s2 <= e1`? | Action | `ans` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Start | — | — | — | `s1 = 1, e1 = 10` | `[]` |
| 1 | `1` | `[2, 3]` | Yes (`2 <= 10`) | `e1 = max(10, 3) = 10` | `[]` |
| 2 | `2` | `[4, 5]` | Yes (`4 <= 10`) | `e1 = max(10, 5) = 10` | `[]` |
| 3 | `3` | `[9, 12]` | Yes (`9 <= 10`) | `e1 = max(10, 12) = 12` | `[]` |
| End | — | — | — | Flush `[1, 12]` | `[[1, 12]]` |

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass over start-sorted intervals ($O(N \log N)$ if sorting by start time is needed first).
- **Space Complexity:** $O(1)$ auxiliary space (excluding the output `ans` list).

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `N = 1`):** Returns an empty `ArrayList` safely on empty/null input; single interval bypasses the loop and flushes `[s1, e1]` directly.
- **Boundary Indices (`0`, `N - 1`, touching endpoints):** Touching intervals like `[3, 6]` and `[6, 10]` satisfy `s2 <= e1` (`6 <= 6`) and merge into `[3, 10]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Negative coordinates and duplicate intervals merge cleanly using `s2 <= e1` and `Math.max(e1, e2)`.

## Key Learnings
- Never forget to flush the final `[s1, e1]` interval after the loop ends, and always guard empty/null inputs before indexing `A.get(0)`.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Pattern - Merge Intervals]]

## When to Apply This Pattern
- Merging overlapping ranges, consolidating active schedules, or finding free gaps between intervals after sorting by start time.

