---
type: pattern
pattern: Parity Prefix Sum (Index-Shift)
first_seen_in: Intermediate Module 1 — Prefix Sum & Carry Forward
---

# Pattern: Parity Prefix Sum (Index-Shift)

## When to Use It (Signals in Problem Statement & Constraints)
- Multiple $[L, R]$ range queries asking for the sum of elements specifically at **even indices** or **odd indices** ($1 \le N, Q \le 10^5$).
- Single-element deletion problems (`Special Index`) where removing $A[i]$ shifts all elements in $[i + 1, N - 1]$ left by one position, flipping their index parity (`even` $\leftrightarrow$ `odd`).

## Core Mechanics & Invariant
- **What state is maintained:**
  - `evenPref[i]`: cumulative sum of elements at **even** indices in $A[0 \dots i]$ (`evenPref[0] = A[0]`).
  - `oddPref[i]`: cumulative sum of elements at **odd** indices in $A[0 \dots i]$ (`oddPref[0] = 0`).
- **How state updates per step:**
  - For $i \ge 1$:
    - If `i % 2 == 0`: `evenPref[i] = evenPref[i - 1] + A[i]`, `oddPref[i] = oddPref[i - 1]`.
    - Else (`i % 2 != 0`): `evenPref[i] = evenPref[i - 1]`, `oddPref[i] = oddPref[i - 1] + A[i]`.
  - **After removing index $i$:**
    - Left segment $[0, i - 1]$ retains original parity; right segment $[i + 1, N - 1]$ inverts parity:
      - $\text{evenSum} = \text{evenPref}[i - 1] + (\text{oddPref}[N - 1] - \text{oddPref}[i])$
      - $\text{oddSum} = \text{oddPref}[i - 1] + (\text{evenPref}[N - 1] - \text{evenPref}[i])$

## Standard Java Skeleton
```java
public class ParityPrefixSumTemplate {
    public static int countSpecialIndices(int[] A) {
        int n = A.length;
        if (n == 0) return 0;

        long[] evenPref = new long[n];
        long[] oddPref = new long[n];
        evenPref[0] = A[0];
        oddPref[0] = 0;

        for (int i = 1; i < n; i++) {
            if (i % 2 == 0) {
                evenPref[i] = evenPref[i - 1] + A[i];
                oddPref[i] = oddPref[i - 1];
            } else {
                evenPref[i] = evenPref[i - 1];
                oddPref[i] = oddPref[i - 1] + A[i];
            }
        }

        int count = 0;
        for (int i = 0; i < n; i++) {
            long leftEven = (i == 0) ? 0 : evenPref[i - 1];
            long leftOdd = (i == 0) ? 0 : oddPref[i - 1];
            long rightEven = evenPref[n - 1] - evenPref[i];
            long rightOdd = oddPref[n - 1] - oddPref[i];

            long totalEvenAfterRemoval = leftEven + rightOdd;
            long totalOddAfterRemoval = leftOdd + rightEven;

            if (totalEvenAfterRemoval == totalOddAfterRemoval) {
                count++;
            }
        }
        return count;
    }
}
```

## Complexity Profile
- **Typical Time Complexity:** $O(N + Q)$ for range queries; $O(N)$ for single-deletion evaluation across all $N$ indices.
- **Typical Space Complexity:** $O(N)$ for the two parity prefix arrays.

## Common Pitfalls
- **Initializing `oddPref[0] = A[0]` instead of `0`:** Index `0` is even (`0 % 2 == 0`), so `oddPref[0]` must start at `0`.
- **Indexing `evenPref[i - 1]` when `i == 0`:** Throws `ArrayIndexOutOfBoundsException` unless `i == 0` is guarded.
- **Forgetting that elements after $i$ flip parity on deletion:** Adding `rightEven` instead of `rightOdd` to `leftEven` computes the unshifted sum.

## Problems Practicing This Pattern
- [[Sum of Even Indexed Elements in a Range]]
- [[Sum of Odd Indexed Elements in a Range]]
- [[Special Index]]