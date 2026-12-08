---
module: Intermediate Module 1
topic: Lab Session on Prefix Sum & Carry Forward
type: lab
status: completed
---

# Lab Session: Prefix Sum & Carry Forward

## Pattern Decision Guide
- **Multiple range queries $[L, R]$:** Build a **Prefix Sum** array over raw values or indicator marks (`1` / `0`) so each query takes $O(1)$.
- **Condition comparing an element to everything on its left or right:** Use **Carry Forward** to maintain a running max, sum, or index in one pass.

---

## Drill 1: Filtered Prefix Sums (Index Parity vs. Value Parity)

> [!warning] Read Index vs. Value Carefully
> - **"Even-indexed elements"** tests the **index**: `i % 2 == 0`.
> - **"Even elements"** tests the **value**: `A[i] % 2 == 0`.

### A. Sum of Odd-Indexed Elements in Range `[s, e]` ($O(N + Q)$ time, $O(N)$ space)
Build `pso[]` where even indices contribute `0` and odd indices contribute `A[i]`:

```java
public static long[] sumOfOddIndexed(int[] A, int[][] queries) {
    int n = A.length;
    long[] pso = new long[n];
    pso[0] = 0; // index 0 is even

    for (int i = 1; i < n; i++) {
        pso[i] = pso[i - 1] + ((i % 2 == 1) ? A[i] : 0);
    }

    long[] ans = new long[queries.length];
    for (int q = 0; q < queries.length; q++) {
        int s = queries[q][0];
        int e = queries[q][1];
        ans[q] = (s == 0) ? pso[e] : pso[e] - pso[s - 1];
    }
    return ans;
}
```

### B. Count vs. Sum of Even Values in Range `[L, R]` ($O(N + Q)$ time, $O(N)$ space)
- **Count of even numbers:** Mark `1` if `A[i] % 2 == 0`, else `0`, then take prefix sum.
- **Sum of even values:** Add `A[i]` if `A[i] % 2 == 0`, else `0`, then take prefix sum.

```java
// Count of even values in [L, R]
int[] pfCount = new int[n];
pfCount[0] = (A[0] % 2 == 0) ? 1 : 0;
for (int i = 1; i < n; i++) {
    pfCount[i] = pfCount[i - 1] + ((A[i] % 2 == 0) ? 1 : 0);
}
```

---

## Lab Problems Solved
1. [[Special Index]] — Combining `PSe` and `PSo` to simulate index removal in $O(1)$ per index.
2. [[Leaders in an Array]] — Scanning right-to-left while carrying forward `maxFromRight`.
3. [[Smallest Subarray with Min and Max]] — Carrying forward `lastMin` and `lastMax` (reviewed with additional examples).

---

## Connections
- Previous Topic: [[Concept - Prefix Sum & Carry Forward]]
- Next Topic: [[Concept - Sliding Window & Contribution Technique]]

