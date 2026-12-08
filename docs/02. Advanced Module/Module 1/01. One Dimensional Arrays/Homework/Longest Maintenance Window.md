---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Homework
pattern: Streaming Interval Merge + Gap Tracking
difficulty: medium
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Longest Maintenance Window

## Problem Statement
Given a 2D list `DATA` of $N$ intervals `[start, end]` sorted by `start` representing active learner periods, find and return `[[bestStart, bestEnd]]` representing the **longest continuous gap** of inactivity **between** consecutive merged active intervals. If all intervals merge into one (or $N = 1$), no gap exists—return `[[-1, -1]]`.

## Examples
**Example 1:**
- **Input:** `DATA = [[9, 11], [14, 16], [15, 20]]`
- **Output:** `[[11, 14]]`
- **Explanation:** `[14, 16]` and `[15, 20]` merge into `[14, 20]`. The only gap between `[9, 11]` and `[14, 20]` is `[11, 14]` of duration $14 - 11 = 3$.

**Example 2:**
- **Input:** `DATA = [[5, 10]]`
- **Output:** `[[-1, -1]]`
- **Explanation:** Only a single active interval exists, so there is no gap between intervals.

## Constraints and Observations
- **Constraints:** $1 \le \text{len}(\text{DATA}) \le 10^5$, $1 \le \text{DATA}[i][0] \le \text{DATA}[i][1] \le 10^5$, sorted by `DATA[i][0]`.
- **Key Observations:**
  - Since intervals are already **sorted by start time**, overlapping or touching intervals (`s2 <= e1`) are adjacent and can be merged on the fly by keeping a running active interval `[s1, e1]`.
  - Whenever `s2 > e1`, the current merged block ends at `e1` and the next active block starts at `s2`, exposing an inactivity gap `[e1, s2]` of length `gap = s2 - e1`.
  - We don't even need to materialize the list of merged intervals—tracking `(s1, e1)` and `(bestGap, bestStart, bestEnd)` computes the answer in $O(N)$ time and $O(1)$ auxiliary space.

## Pattern Recognition
- **Why this pattern fits:** Merging sorted overlapping intervals in a single pass while measuring the distance `s2 - e1` at every disjoint boundary solves the problem in $O(N)$ time and $O(1)$ auxiliary space.

## Brute Force
### Intuition
First build a separate `merged` list of all merged intervals, then iterate through consecutive pairs `(merged[k], merged[k + 1])` to find the maximum `merged[k + 1][0] - merged[k][1]`.

### Approach
1. Merge `A` into a `List<int[]> merged`.
2. Initialize `bestGap = -1, bestStart = -1, bestEnd = -1`.
3. Loop `k` from `0` to `merged.size() - 2`:
   - `int gap = merged.get(k + 1)[0] - merged.get(k)[1];`
   - If `gap > bestGap`, update `bestGap`, `bestStart`, `bestEnd`.
4. Return `[[bestStart, bestEnd]]`.

### Java Code
```java
import java.util.*;

public class Solution {
    public static ArrayList<ArrayList<Integer>> solveTwoPass(ArrayList<ArrayList<Integer>> A) {
        List<int[]> merged = new ArrayList<>();
        int s1 = A.get(0).get(0), e1 = A.get(0).get(1);

        for (int i = 1; i < A.size(); i++) {
            int s2 = A.get(i).get(0), e2 = A.get(i).get(1);
            if (s2 <= e1) {
                e1 = Math.max(e1, e2);
            } else {
                merged.add(new int[]{s1, e1});
                s1 = s2;
                e1 = e2;
            }
        }
        merged.add(new int[]{s1, e1});

        int bestGap = -1, bestStart = -1, bestEnd = -1;
        for (int k = 0; k < merged.size() - 1; k++) {
            int gap = merged.get(k + 1)[0] - merged.get(k)[1];
            if (gap > bestGap) {
                bestGap = gap;
                bestStart = merged.get(k)[1];
                bestEnd = merged.get(k + 1)[0];
            }
        }

        ArrayList<ArrayList<Integer>> ans = new ArrayList<>();
        ans.add(new ArrayList<>(Arrays.asList(bestStart, bestEnd)));
        return ans;
    }
}
```

### Dry Run
Input: `[[9, 11], [14, 16], [15, 20]]`
- `merged = [[9, 11], [14, 20]]` $\rightarrow$ gap `14 - 11 = 3` $\rightarrow$ `[[11, 14]]`.

### Complexity
- **Time Complexity:** $O(N)$.
- **Space Complexity:** $O(N)$ — stores the full `merged` list.

## Optimal
### Intuition
Maintain the active merged interval `[s1, e1]` starting from `A.get(0)` and initialize `bestGap = bestStart = bestEnd = -1`. For each subsequent `[s2, e2]`, if `s2 <= e1` extend `e1 = Math.max(e1, e2)`; otherwise compute `gap = s2 - e1`, update `bestGap, bestStart, bestEnd` if `gap > bestGap`, and reset `[s1, e1] = [s2, e2]`.

### Approach
1. Initialize `s1 = A.get(0).get(0)`, `e1 = A.get(0).get(1)`, `bestGap = -1`, `bestStart = -1`, `bestEnd = -1`.
2. Loop `i` from `1` to `A.size() - 1`:
   - Let `s2 = A.get(i).get(0)` and `e2 = A.get(i).get(1)`.
   - If `s2 <= e1`:
     - `e1 = Math.max(e1, e2);`
   - Else:
     - `int gap = s2 - e1;`
     - If `gap > bestGap`, update `bestGap = gap`, `bestStart = e1`, `bestEnd = s2`.
     - Set `s1 = s2` and `e1 = e2`.
3. Add `[bestStart, bestEnd]` to `ans` and return `ans`.

### Java Code
```java
import java.util.*;

public class Solution {
    public static ArrayList<ArrayList<Integer>> solve(ArrayList<ArrayList<Integer>> A) {
        ArrayList<ArrayList<Integer>> ans = new ArrayList<>();

        int s1 = A.get(0).get(0);
        int e1 = A.get(0).get(1);

        int bestGap = -1;
        int bestStart = -1;
        int bestEnd = -1;

        for (int i = 1; i < A.size(); i++) {
            int s2 = A.get(i).get(0);
            int e2 = A.get(i).get(1);

            if (s2 <= e1) {
                s1 = Math.min(s1, s2);
                e1 = Math.max(e1, e2);
            } else {
                int gap = s2 - e1;
                if (gap > bestGap) {
                    bestGap = gap;
                    bestStart = e1;
                    bestEnd = s2;
                }

                s1 = s2;
                e1 = e2;
            }
        }

        ans.add(new ArrayList<>(Arrays.asList(bestStart, bestEnd)));

        return ans;
    }
}
```

### Dry Run
Input: `A = [[9, 11], [14, 16], [15, 20]]`
| `i` | `[s2, e2]` | `s2 <= e1`? | Action | `[s1, e1]` | `bestGap` / `[bestStart, bestEnd]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `[9, 11]` | — | Seed active interval | `[9, 11]` | `-1` / `[-1, -1]` |
| `1` | `[14, 16]` | No (`14 > 11`) | `gap = 14 - 11 = 3 > -1` | `[14, 16]` | `3` / `[11, 14]` |
| `2` | `[15, 20]` | Yes (`15 <= 16`) | `e1 = max(16, 20) = 20` | `[14, 20]` | `3` / `[11, 14]` |

Returns `[[11, 14]]`.

### Complexity
- **Time Complexity:** $O(N)$ — single linear pass over all $N$ intervals.
- **Space Complexity:** $O(1)$ auxiliary — tracks only scalar state variables.

## Edge Cases
- **Empty / Minimum Input (`N = 1`):** Loop `i = 1; i < 1` skips cleanly, returning `[[-1, -1]]`.
- **Boundary Indices (Touching Intervals, e.g., `[[1, 5], [5, 10]]`):** `s2 <= e1` (`5 <= 5`) merges them into `[1, 10]` with zero gap, returning `[[-1, -1]]`.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Coordinates up to $10^5$ cannot overflow `int`; duplicate intervals (`[[2, 4], [2, 4]]`) merge into `[2, 4]` and return `[[-1, -1]]`.

## Key Learnings
- You do not need to allocate an auxiliary list of merged intervals when only a property *between* adjacent merged intervals (like the longest gap `s2 - e1`) is needed—streaming `[s1, e1]` achieves $O(1)$ auxiliary space.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Merge Intervals - 2]]
- [[Merge Sorted Overlapping Intervals]]

## When to Apply This Pattern
- Finding the largest gap, idle window, or missing range between sorted overlapping intervals in $O(N)$ time and $O(1)$ space.

