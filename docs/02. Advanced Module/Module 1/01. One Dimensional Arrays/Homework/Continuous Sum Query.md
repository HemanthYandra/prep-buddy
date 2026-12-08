---
track: Advanced
module: Advanced Module 1
topic: One Dimensional Arrays
source: Homework
pattern: Difference Array + Prefix Sum
difficulty: easy
solved: true
last_reviewed: 2026-11-28
next_review: 2026-11-29
---

# Continuous Sum Query

## Problem Statement
There are `A` beggars sitting in a row (1-indexed from `1` to `A`), each initially having `0` coins. Given `Q` donation queries in a 2D array `B` where `B[i] = [L, R, P]` ($1 \le L \le R \le A$) adds `P` coins to every beggar from `L` to `R` inclusive, return a **0-indexed** array of size `A` containing the final coin amount for each beggar.

## Examples
**Example 1:**
- **Input:** `A = 5`, `B = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]`
- **Output:** `[10, 55, 45, 25, 25]`
- **Explanation:**
  - After `[1, 2, 10]`: `[10, 10, 0, 0, 0]`
  - After `[2, 3, 20]`: `[10, 30, 20, 0, 0]`
  - After `[2, 5, 25]`: `[10, 55, 45, 25, 25]`

## Constraints and Observations
- **Constraints:** $1 \le A \le 2 \times 10^5$, $1 \le L \le R \le A$, $1 \le P \le 10^3$, $0 \le \text{len}(B) \le 10^5$.
- **Key Observations:**
  - Updating every index from `L` to `R` per query takes $O(A \times Q)$ ($\approx 2 \times 10^{10}$ operations, TLE).
  - Using a **1-indexed Difference Array** `arr` of size `A + 1`:
    - `arr[L] += P` turns **on** the `+P` contribution starting at beggar `L`.
    - If `R < A`, `arr[R + 1] -= P` turns **off** the `+P` contribution immediately after beggar `R`. (If `R == A`, the effect runs to the end of the row, so no subtraction is needed.)
  - Computing the **in-place prefix sum** `arr[i] += arr[i - 1]` for `i = 1 .. A` resolves all overlapping range additions in $O(A)$ time.
  - Max possible value at any beggar is $10^5 \times 10^3 = 10^8$, which fits safely inside a 32-bit `int`.

## Pattern Recognition
- **Why this pattern fits:** Offline range-addition queries on a static array reduce from $O(A \times Q)$ to $O(A + Q)$ via `Pattern - Difference Array & Prefix Sum`.

## Brute Force
### Intuition
For every query `[L, R, P]`, loop `j` from `L - 1` to `R - 1` and directly add `P` to `result[j]`.

### Approach
1. Allocate `int[] result = new int[A]`.
2. For each query `[L, R, P]` in `B`:
   - Loop `j` from `L - 1` to `R - 1`: `result[j] += P`.
3. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solveBrute(int A, int[][] B) {
        int[] result = new int[A];
        for (int[] query : B) {
            int L = query[0];
            int R = query[1];
            int P = query[2];
            for (int j = L - 1; j <= R - 1; j++) {
                result[j] += P;
            }
        }
        return result;
    }
}
```

### Dry Run
Input: `A = 5`, `B = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]`
- Simulates each query element-by-element $\rightarrow$ `[10, 55, 45, 25, 25]`.

### Complexity
- **Time Complexity:** $O(A \times Q)$ — TLE for $A = 2 \times 10^5, Q = 10^5$.
- **Space Complexity:** $O(A)$ for output ($O(1)$ auxiliary).

## Optimal
### Intuition
Record boundary deltas in a 1-indexed array `arr` of size `A + 1` (`arr[L] += P`, and `arr[R + 1] -= P` when `R < A`), compute the prefix sum in-place over `1 .. A`, and copy `arr[1 .. A]` into a 0-indexed `result` array.

### Approach
1. Allocate `int[] arr = new int[A + 1]`.
2. For each query `B[i] = [L, R, P]`:
   - `arr[L] += P;`
   - If `R < A`, `arr[R + 1] -= P;`
3. Compute in-place prefix sum for `i` from `1` to `A`:
   - `arr[i] += arr[i - 1];`
4. Allocate `int[] result = new int[A]` and copy `result[i] = arr[i + 1]` for `i = 0 .. A - 1`.
5. Return `result`.

### Java Code
```java
public class Solution {
    public static int[] solve(int A, int[][] B) {
        int[] arr = new int[A + 1];

        for (int i = 0; i < B.length; i++) {
            int L = B[i][0];
            int R = B[i][1];
            int P = B[i][2];

            arr[L] += P;

            if (R < A) {
                arr[R + 1] -= P;
            }
        }

        for (int i = 1; i <= A; i++) {
            arr[i] += arr[i - 1];
        }

        int[] result = new int[A];

        for (int i = 0; i < A; i++) {
            result[i] = arr[i + 1];
        }

        return result;
    }
}
```

### Dry Run
Input: `A = 5`, `B = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]`
| Stage | `arr[0..5]` (1-indexed) | Notes |
| :--- | :--- | :--- |
| After `[1, 2, 10]` | `[0, 10, 0, -10, 0, 0]` | `+10` on at `1`, off at `3` |
| After `[2, 3, 20]` | `[0, 10, 20, -10, -20, 0]` | `+20` on at `2`, off at `4` |
| After `[2, 5, 25]` | `[0, 10, 45, -10, -20, 0]` | `+25` on at `2` (`R == 5`, no off) |
| Prefix Sum (`1..5`) | `[0, 10, 55, 45, 25, 25]` | `arr[i] += arr[i - 1]` |
| Output `result[0..4]` | `[10, 55, 45, 25, 25]` | Shifted to 0-indexed |

### Complexity
- **Time Complexity:** $O(A + Q)$ — $O(Q)$ to record boundary events + $O(A)$ for prefix sum and output copy.
- **Space Complexity:** $O(A)$ — for the `A + 1` difference array and `A`-sized output array.

## Edge Cases
- **Empty / Minimum Input (`Q = 0` or `A = 1`):** `Q = 0` skips the query loop and returns all zeros; `A = 1` with `[1, 1, P]` skips `R < A` and returns `[P]`.
- **Boundary Indices (`L = 1`, `R = A`, `L == R`):** Guarding `if (R < A)` prevents `ArrayIndexOutOfBoundsException` at `arr[A + 1]` (or allocating `A + 2` handles `R + 1` unconditionally); point updates `L == R` work cleanly (`arr[L] += P`, `arr[L + 1] -= P`).
- **Overflow / Negatives / Duplicates / All-Equal Elements:** Max sum $10^8 < \text{Integer.MAX\_VALUE}$; multiple queries on identical ranges accumulate cleanly.

## Key Learnings
- Difference arrays convert $Q$ offline range updates `[L, R, +P]` into $2Q$ point updates (`+P` at `L`, `-P` at `R + 1`) followed by a single $O(A)$ prefix sum pass.

## Related Problems
- [[Concept - One Dimensional Arrays]]
- [[Range Increment Query]]
- [[Pattern - Difference Array & Prefix Sum]]

## When to Apply This Pattern
- Multiple offline range-increment queries `[L, R, +val]` where the final array state is queried only after all updates complete.

