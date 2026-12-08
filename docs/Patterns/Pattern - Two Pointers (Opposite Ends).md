---
type: pattern
pattern: Two Pointers (Opposite Ends)
first_seen_in: Intermediate Module 1 — Intro to Arrays
---

# Pattern: Two Pointers (Opposite Ends)

## When to Use It (Signals in Problem Statement & Constraints)
- You need to reverse a segment $[L, R]$ of an array/string in place, or perform cyclic rotations via reversals in $O(1)$ auxiliary space.
- You are given a **sorted** (or sortable) array and need to find a pair $(i, j)$ with $i \neq j$ satisfying a target sum condition ($A[i] + A[j] == B$) in $O(1)$ extra space.
- Constraints like $N \le 10^5$ forbid $O(N^2)$ nested pair checks.

## Core Mechanics & Invariant
- **What state is maintained:**
  - Two index pointers `left` (starting at the start of the range, e.g., `0` or `B`) and `right` (starting at the end of the range, e.g., `N - 1` or `C`).
- **How state updates per step:**
  - **In-Place Range Reversal:** While `left < right`, swap `A[left]` and `A[right]`, then `left++` and `right--`.
  - **Sorted Two-Sum Search:** While `left < right`:
    - If `(long) A[left] + A[right] == target`: match found.
    - If sum `< target`: `left++` (increase sum).
    - If sum `> target`: `right--` (decrease sum).
  - **Three-Reversal Right Rotation by $B$:** Reduce $B = B \bmod N$, reverse `[0, N - 1]`, reverse `[0, B - 1]`, and reverse `[B, N - 1]`.

## Standard Java Skeleton
```java
import java.util.Arrays;

public class OppositeEndsTwoPointersTemplate {
    // 1. In-place range reversal on [left, right]
    public static void reverse(int[] A, int left, int right) {
        while (left < right) {
            int temp = A[left];
            A[left] = A[right];
            A[right] = temp;
            left++;
            right--;
        }
    }

    // 2. Three-reversal right rotation by B positions
    public static int[] rotateRight(int[] A, int B) {
        int n = A.length;
        if (n == 0) return A;
        B = B % n;
        if (B == 0) return A;

        reverse(A, 0, n - 1);
        reverse(A, 0, B - 1);
        reverse(A, B, n - 1);
        return A;
    }

    // 3. Sorted Two-Sum check (i != j)
    public static boolean hasPairWithSum(int[] A, int target) {
        Arrays.sort(A);
        int left = 0, right = A.length - 1;
        while (left < right) {
            long sum = (long) A[left] + A[right];
            if (sum == target) return true;
            if (sum < target) left++;
            else right--;
        }
        return false;
    }
}
```

## Complexity Profile
- **Typical Time Complexity:** $O(N)$ for in-place reversal/rotation; $O(N \log N)$ when sorting is needed first for two-sum.
- **Typical Space Complexity:** $O(1)$ auxiliary space.

## Common Pitfalls
- **Using `left <= right` instead of `left < right`:** Causes a redundant self-swap on odd-length reversals and allows pairing an element with itself (`i == j`) in two-sum.
- **Forgetting `B = B % N` in rotation:** Causes `IndexOutOfBoundsException` when $B > N$.
- **Integer overflow on `A[left] + A[right]`:** Cast `(long) A[left] + A[right]` when values can reach $10^9$.

## Problems Practicing This Pattern
- [[Reverse in a Range]]
- [[Array Rotation]]
- [[Good Pair]]