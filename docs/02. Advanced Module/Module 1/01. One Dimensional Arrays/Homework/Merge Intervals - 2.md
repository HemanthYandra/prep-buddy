---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Homework
pattern: Three-Phase Interval Partitioning
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Merge Intervals - 2

## Problem Statement
Given a list of **sorted, non-overlapping intervals** `intervals` and a `newInterval = [start, end]`, insert `newInterval` into `intervals`, merge any overlapping (or touching) intervals, and return the resulting sorted list of disjoint intervals.

## Examples
**Example 1:**
- **Input:** `intervals = [[1, 3], [6, 9]]`, `newInterval = [2, 5]`
- **Output:** `[[1, 5], [6, 9]]`
- **Explanation:** `[2, 5]` overlaps `[1, 3]` and merges into `[1, 5]`; `[6, 9]` remains separate.

**Example 2:**
- **Input:** `intervals = [[1, 3], [6, 9]]`, `newInterval = [2, 6]`
- **Output:** `[[1, 9]]`
- **Explanation:** `[2, 6]` overlaps `[1, 3]` (forming `[1, 6]`), which then touches/overlaps `[6, 9]`, merging all three into `[1, 9]`.

## Constraints and Observations
- **Constraints:** $0 \le |\text{intervals}| \le 10^5$.
- **Key Observations:**
  - Because `intervals` is already **sorted by start time** and **non-overlapping**, scanning left-to-right partitions `intervals` into three contiguous phases:
    1. **Strictly Before (`intervals[i][1] < start`):** Ends strictly before `newInterval` begins—no overlap possible; copy as-is.
    2. **Overlapping / Touching (`intervals[i][0] <= end`):** Starts at or before the current `end` of `newInterval`—absorb into `[start, end]` via `start = Math.min(start, intervals[i][0])` and `end = Math.max(end, intervals[i][1])`.
    3. **Strictly After (`i < n`):** Starts strictly after the merged `end`—copy remaining intervals as-is.
  - Because `end` grows dynamically during Phase 2, chained overlaps (like `[2, 6]` bridging `[1, 3]` and `[6, 9]`) are absorbed automatically in one linear pass.

## Pattern Recognition
- **Why this pattern fits:** Exploiting pre-sorted disjoint intervals avoids re-sorting ($O(N \log N)$) and merges in a single $O(N)$ pass via `Pattern - Two-Pointer / Three-Phase Interval Scan`.

## Brute Force
### Intuition
Append `newInterval` to `intervals`, sort all $N + 1$ intervals by start time, and run standard sorted interval merging.

### Approach
1. Create an array of size $N + 1$ containing all `intervals` plus `newInterval`.
2. Sort by start time (`a[0] - b[0]`).
3. Merge adjacent overlapping intervals in one pass.

### Java Code
```java
import java.util.*;

public class Solution {
    public static int[][] solveBrute(int[][] intervals, int[] newInterval) {
        int n = intervals.length;
        int[][] all = new int[n + 1][2];
        for (int i = 0; i < n; i++) all[i] = intervals[i];
        all[n] = newInterval;

        Arrays.sort(all, (a, b) -> Integer.compare(a[0], b[0]));

        List<int[]> res = new ArrayList<>();
        int[] curr = all[0];
        for (int i = 1; i <= n; i++) {
            if (all[i][0] <= curr[1]) {
                curr[1] = Math.max(curr[1], all[i][1]);
            } else {
                res.add(curr);
                curr = all[i];
            }
        }
        res.add(curr);
        return res.toArray(new int[res.size()][]);
    }
}
```

### Dry Run
Input: `intervals = [[1, 3], [6, 9]]`, `newInterval = [2, 5]`
- Sorted `all = [[1, 3], [2, 5], [6, 9]]` $\rightarrow$ merges `[1, 3]` and `[2, 5]` into `[1, 5]`, outputs `[[1, 5], [6, 9]]`.

### Complexity
- **Time Complexity:** $O(N \log N)$ — unnecessary sort on already-sorted intervals.
- **Space Complexity:** $O(N)$.

## Optimal
### Intuition
Walk pointer `i` through `intervals` in three consecutive `while` loops: copy all intervals ending before `start`, merge all intervals starting at or before `end` into `[start, end]`, append `[start, end]`, and copy all remaining intervals.

### Approach
1. Allocate `int[][] temp = new int[n + 1][2]` with `size = 0`, `start = newInterval[0]`, `end = newInterval[1]`, and `i = 0`.
2. **Phase 1 (Before):** While `i < n && intervals[i][1] < start`, copy `intervals[i]` into `temp[size++]` and `i++`.
3. **Phase 2 (Overlap):** While `i < n && intervals[i][0] <= end`, update `start = Math.min(start, intervals[i][0])`, `end = Math.max(end, intervals[i][1])`, and `i++`.
4. Append `[start, end]` into `temp[size++]`.
5. **Phase 3 (After):** While `i < n`, copy `intervals[i]` into `temp[size++]` and `i++`.
6. Copy the first `size` rows of `temp` into `result` and return `result`.

### Java Code
```java
public class Solution {
    public static int[][] solve(int[][] intervals, int[] newInterval) {
        int n = intervals.length;

        int[][] temp = new int[n + 1][2];
        int size = 0;

        int start = newInterval[0];
        int end = newInterval[1];

        int i = 0;

        // 1. Add all intervals ending before newInterval starts
        while (i < n && intervals[i][1] < start) {
            temp[size][0] = intervals[i][0];
            temp[size][1] = intervals[i][1];
            size++;
            i++;
        }

        // 2. Merge all overlapping intervals with newInterval
        while (i < n && intervals[i][0] <= end) {
            start = Math.min(start, intervals[i][0]);
            end = Math.max(end, intervals[i][1]);
            i++;
        }
        temp[size][0] = start;
        temp[size][1] = end;
        size++;

        // 3. Add remaining intervals
        while (i < n) {
            temp[size][0] = intervals[i][0];
            temp[size][1] = intervals[i][1];
            size++;
            i++;
        }

        int[][] result = new int[size][2];
        for (int j = 0; j < size; j++) {
            result[j][0] = temp[j][0];
            result[j][1] = temp[j][1];
        }

        return result;
    }
}
```

### Dry Run
Input: `intervals = [[1, 3], [6, 9]]`, `newInterval = [2, 6]`
| Phase | `i` | Interval | Condition | Action | `[start, end]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 (Before) | `0` | `[1, 3]` | `3 < 2` (False) | Move to Phase 2 | `[2, 6]` |
| 2 (Overlap) | `0` | `[1, 3]` | `1 <= 6` (True) | `start=1, end=6, i=1` | `[1, 6]` |
| 2 (Overlap) | `1` | `[6, 9]` | `6 <= 6` (True) | `start=1, end=9, i=2` | `[1, 9]` |
| Insert | — | — | — | Append `[1, 9]` | `[[1, 9]]` |
| 3 (After) | `2` | — | `i < 2` (False) | Done | `[[1, 9]]` |

### Complexity
- **Time Complexity:** $O(N)$ — index `i` advances monotonically from `0` to `N` across all three loops.
- **Space Complexity:** $O(N)$ — for the `temp` buffer and final `result` array.

## Edge Cases
- **Empty / Minimum Input (`intervals = []`):** Loops 1, 2, and 3 skip cleanly and return `[[start, end]]`.
- **Boundary Indices (Insert at Very Front, Very End, or Between Two Intervals Without Overlap):**
  - Before all (`intervals = [[5, 7]]`, `newInterval = [1, 3]`): Phase 1 & 2 skip, inserts `[1, 3]`, Phase 3 appends `[5, 7]`.
  - After all (`intervals = [[1, 2]]`, `newInterval = [5, 7]`): Phase 1 copies `[1, 2]`, Phase 2 skips, inserts `[5, 7]`.
  - Touching endpoints (`[1, 3]` and `[3, 5]`): `intervals[i][0] <= end` (`3 <= 3`) merges them into `[1, 5]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Purely `Math.min` / `Math.max` comparisons; works for negative or large coordinates without overflow.

## Key Learnings
- Partitioning a sorted interval list into **strictly before** (`end_i < newStart`), **overlapping** (`start_i <= newEnd`), and **strictly after** handles insertions and multi-interval merges in a single $O(N)$ pass.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Longest Maintenance Window]]
- [[Merge Sorted Overlapping Intervals]]

## When to Apply This Pattern
- Inserting or merging a single interval into an already-sorted, non-overlapping interval list.

