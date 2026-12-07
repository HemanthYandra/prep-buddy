---
track: Intermediate
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
source: Assignment
pattern: Partial Selection Sort
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Kth Smallest Element

## Problem Statement
Given an integer array `A` of size $N$ and an integer `B` ($1 \le B \le \min(N, 500)$), find and return the **B-th smallest element** in the array using **at most `B` swaps**.

## Examples
**Example 1:**
- **Input:** `A = [2, 1, 4, 3, 2]`, `B = 3`
- **Output:** `2`
- **Explanation:** Sorted order is `[1, 2, 2, 3, 4]`; the 3rd smallest element is `2`.

**Example 2:**
- **Input:** `A = [1, 2]`, `B = 2`
- **Output:** `2`
- **Explanation:** Sorted order is `[1, 2]`; the 2nd smallest element is `2`.

## Constraints and Observations
- **Constraints:** $1 \le |A| \le 10^5$, $1 \le B \le \min(|A|, 500)$, $1 \le A[i] \le 10^9$.
- **Key Observations:**
  - Selection Sort places the smallest remaining element into its final sorted position `i` on iteration `i`, performing **at most 1 swap per outer iteration**.
  - Because we only need the `B`-th smallest element (and $B \le 500$), stopping Selection Sort after `B` iterations performs **at most `B` swaps** and places the `B`-th smallest element at index `B - 1`.
  - Cloning `A` with `Arrays.copyOf` respects the `final int[] A` signature without mutating the caller's array.

## Pattern Recognition
- **Why this pattern fits:** Selection Sort has the unique property of minimizing swaps ($O(N)$ total, or at most $B$ swaps for the first $B$ order statistics), making partial Selection Sort ideal when a strict swap budget (`<= B` swaps) is given.

## Brute Force
### Intuition
Sort a copy of the entire array completely using `Arrays.sort` and return the element at index `B - 1`.

### Approach
1. Copy `A` into `arrCopy`.
2. Call `Arrays.sort(arrCopy)`.
3. Return `arrCopy[B - 1]`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int kthSmallestFullSort(final int[] A, int B) {
        int[] arrCopy = Arrays.copyOf(A, A.length);
        Arrays.sort(arrCopy);
        return arrCopy[B - 1];
    }
}
```

### Dry Run
Input: `A = [2, 1, 4, 3, 2]`, `B = 3`
- Full sort yields `[1, 2, 2, 3, 4]` $\rightarrow$ `arrCopy[2] = 2` (does not enforce the `<= B` swap constraint).

### Complexity
- **Time Complexity:** $O(N \log N)$.
- **Space Complexity:** $O(N)$ for the copied array.

## Optimal
### Intuition
Copy `A` into `arrCopy` and run Selection Sort for only the first `B` indices (`i = 0 .. B - 1`). Each step finds the minimum index `minIdx` in `[i, N - 1]` and swaps `arrCopy[i]` with `arrCopy[minIdx]` if `minIdx != i`, guaranteeing at most `B` swaps and placing the answer at `arrCopy[B - 1]`.

### Approach
1. Guard invalid input (`A.length == 0 || B <= 0 || B > A.length`) by returning `-1`.
2. Copy `A` via `int[] arrCopy = Arrays.copyOf(A, A.length)`.
3. Loop `i` from `0` to `B - 1`:
   - Set `minIdx = i`.
   - Loop `j` from `i + 1` to `arrCopy.length - 1`: if `arrCopy[j] < arrCopy[minIdx]`, update `minIdx = j`.
   - If `minIdx != i`, swap `arrCopy[i]` and `arrCopy[minIdx]`.
4. Return `arrCopy[B - 1]`.

### Java Code
```java
import java.util.Arrays;

public class Solution {
    public static int kthSmallest(final int[] A, int B) {
        if (A.length == 0 || B <= 0 || B > A.length) {
            return -1;
        }

        int[] arrCopy = Arrays.copyOf(A, A.length);

        for (int i = 0; i < B; i++) {
            int minIdx = i;

            for (int j = i + 1; j < arrCopy.length; j++) {
                if (arrCopy[j] < arrCopy[minIdx]) {
                    minIdx = j;
                }
            }

            if (minIdx != i) {
                int temp = arrCopy[i];
                arrCopy[i] = arrCopy[minIdx];
                arrCopy[minIdx] = temp;
            }
        }

        return arrCopy[B - 1];
    }
}
```

### Dry Run
Input: `A = [2, 1, 4, 3, 2]`, `B = 3`
| Step (`i`) | Search Range | `minIdx` | Swap Performed | `arrCopy` State |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `[0..4]` | `1` (`1`) | Swap `0` and `1` | `[1, 2, 4, 3, 2]` |
| `1` | `[1..4]` | `1` (`2`) | None (`minIdx == i`) | `[1, 2, 4, 3, 2]` |
| `2` | `[2..4]` | `4` (`2`) | Swap `2` and `4` | `[1, 2, 2, 3, 4]` |

Return `arrCopy[3 - 1] = arrCopy[2] = 2` (total swaps = `2 <= 3`).

### Complexity
- **Time Complexity:** $O(B \times N)$ — `B` passes of linear minimum search ($B \le 500, N \le 10^5 \implies \le 5 \times 10^7$ ops).
- **Space Complexity:** $O(N)$ — for `arrCopy` so `final int[] A` is not mutated.

## Edge Cases
- **Empty / Minimum Input (`N = 0` or `B <= 0` or `B > N`):** Guard returns `-1`; `N = 1, B = 1` performs `0` swaps and returns `A[0]`.
- **Boundary Indices (`B = 1`, `B = N`):** `B = 1` finds the minimum element in 1 pass; `B = N` runs full Selection Sort in at most `N - 1` swaps.
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Strict `<` (`arrCopy[j] < arrCopy[minIdx]`) avoids unnecessary swaps on duplicate/all-equal values and still places duplicates in contiguous sorted order.

## Key Learnings
- Selection Sort performs **at most 1 swap per pass**, so running it for `B` passes guarantees finding the `B`-th smallest element in at most `B` swaps.

## Related Problems
- [[Concept - Memory Management & Sorting Basics]]

## When to Apply This Pattern
- Finding the $k$-th smallest/largest element when $k$ is small or when an explicit upper bound on the number of swaps is enforced.

