---
module: Intermediate Module 1
topic: Intro to Arrays
pattern: Two-Pointer Reversal
difficulty: easy
solved: true
last_reviewed: 2026-11-27
next_review: 2026-11-28
---

# Rotate Array Right by K

## Problem Statement
Given an integer array `arr` of size $N$ and a non-negative integer $K$, rotate the array to the right by $K$ steps in place. One right rotation moves the last element to index `0` and shifts all remaining elements one position to the right.

## Examples
- **Input:** `arr = [1, 2, 3, 4, 5, 6, 7]`, `K = 4`
- **Output:** `[4, 5, 6, 7, 1, 2, 3]`
- **Explanation:** After 4 right rotations, the last 4 elements `[4, 5, 6, 7]` move to the front while `[1, 2, 3]` shift to the back.

## Constraints and Observations
- **Constraints:** $1 \le N \le 10^5$, $0 \le K \le 10^9$.
- **Key Observations:**
  - Rotating an array of size $N$ by $N$ steps restores the original array. Thus, only `k = k % n` effective rotations are needed.
  - Without `k = k % n`, any $K \ge N$ causes an `ArrayIndexOutOfBoundsException` during subarray reversal and wastes work.
  - After $k$ right rotations, the suffix of length $k$ becomes the prefix, and the prefix of length $N - k$ becomes the suffix.

## Pattern Recognition
- **Why Two-Pointer Reversal fits:** Reversing the entire array puts both segments into their target halves in reverse order; reversing `[0, k - 1]` and `[k, n - 1]` restores each segment's internal order in $O(1)$ extra space.

## Brute Force
### Intuition
Perform a single right rotation $K$ times. For each single rotation, save the last element, shift all other elements one slot to the right from back to front, and place the saved element at index `0`.

### Approach
1. Reduce `k = k % n`.
2. Repeat `k` times:
   - Store `temp = arr[n - 1]`.
   - Loop `i` from `n - 1` down to `1`: set `arr[i] = arr[i - 1]`.
   - Set `arr[0] = temp`.

### Java Code
```java
public class Solution {
    public static void rotateBrute(int[] arr, int k) {
        int n = arr.length;
        if (n <= 1) return;
        k = k % n;

        for (int step = 0; step < k; step++) {
            int temp = arr[n - 1];
            for (int i = n - 1; i >= 1; i--) {
                arr[i] = arr[i - 1];
            }
            arr[0] = temp;
        }
    }
}
```

### Dry Run
Input: `arr = [1, 2, 3, 4]`, `k = 2`
| Step | `temp` | Array After Shift |
| :--- | :--- | :--- |
| 1 | `4` | `[4, 1, 2, 3]` |
| 2 | `3` | `[3, 4, 1, 2]` |

### Complexity
- **Time Complexity:** $O(N \cdot (K \bmod N))$, worst-case $O(N^2)$ when $K \bmod N \approx N / 2$ (TLE for $N = 10^5$).
- **Space Complexity:** $O(1)$.

## Optimal
### Intuition
Use three in-place two-pointer reversals to move the last $k$ elements to the front without allocating an auxiliary array.

### Approach
1. Handle empty or single-element arrays (`n <= 1`).
2. Normalize `k = k % n`; if `k == 0`, return immediately.
3. Reverse the entire array `[0, n - 1]`.
4. Reverse the first $k$ elements `[0, k - 1]`.
5. Reverse the remaining $n - k$ elements `[k, n - 1]`.

### Java Code
```java
public class Solution {
    public static void rotateOptimal(int[] arr, int k) {
        int n = arr.length;
        if (n <= 1) return;

        k = k % n;
        if (k == 0) return;

        reverse(arr, 0, n - 1);
        reverse(arr, 0, k - 1);
        reverse(arr, k, n - 1);
    }

    private static void reverse(int[] arr, int i, int j) {
        while (i < j) {
            int temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
            i++;
            j--;
        }
    }
}
```

### Dry Run
Input: `arr = [1, 2, 3, 4, 5, 6, 7]`, `N = 7`, `K = 4` (`k % 7 = 4`)
| Step | Operation | Array State |
| :--- | :--- | :--- |
| Start | Initial array | `[1, 2, 3, 4, 5, 6, 7]` |
| 1 | `reverse(arr, 0, 6)` | `[7, 6, 5, 4, 3, 2, 1]` |
| 2 | `reverse(arr, 0, 3)` | `[4, 5, 6, 7, 3, 2, 1]` |
| 3 | `reverse(arr, 4, 6)` | `[4, 5, 6, 7, 1, 2, 3]` |

### Complexity
- **Time Complexity:** $O(N)$ — three linear passes performing $\frac{N}{2} + \frac{k}{2} + \frac{N-k}{2} = N$ swaps total.
- **Space Complexity:** $O(1)$ — in-place swaps using only pointer variables.

## Edge Cases
- `K == 0` or `K` is an exact multiple of `N` (`k % n == 0`): array remains unchanged.
- `K > N` (e.g., `K = 10^9`): `k % n` prevents out-of-bounds indices.
- `N == 1`: single element stays unchanged.

## Key Learnings
- Always normalize cyclic shift counts using `k = k % n` before indexing.
- Block swaps in arrays can be achieved in $O(N)$ time and $O(1)$ space by reversing the whole range and then reversing each sub-block.

## Related Problems
- [[Concept - Intro to Arrays]] (Reverse an Array)

## When to Apply This Pattern
- Whenever an array or string needs a cyclic shift or block swap in place with $O(1)$ auxiliary memory.

