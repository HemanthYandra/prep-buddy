---
module: Intermediate Module 1
topic: Sliding Window & Contribution Technique
type: concept
status: completed
---

# Sliding Window & Contribution Technique

## Core Idea & Mental Model
- **Contribution Technique:** Instead of enumerating all $\frac{N(N+1)}{2}$ subarrays (which costs at least $O(N^2)$), invert the perspective: count **in how many subarrays each element `A[i]` participates**, multiply by `A[i]`, and sum in $O(N)$.
- **Fixed-Size Sliding Window:** When subarray length $K$ is fixed, there are $N - K + 1$ windows, and consecutive windows share $K - 1$ elements. Update the window in $O(1)$ by subtracting the outgoing element `A[s - 1]` and adding the incoming element `A[e]`.

---

## 1. Contribution Technique Formula
For an array of size $N$, how many subarrays contain index $i$?
- Valid start indices $s \in [0, i]$: **$i + 1$ choices**.
- Valid end indices $e \in [i, N - 1]$: **$(N - 1) - i + 1 = N - i$ choices**.
- Every start pairs independently with every end:
  $$\text{Subarrays containing } A[i] = (i + 1) \times (N - i)$$

> [!warning] Integer Overflow Trap
> For $N = 10^5$ and $i = 50{,}000$, $(i + 1)(N - i) \approx 2.5 \times 10^9 > \text{Integer.MAX\_VALUE}$. Always cast to `long` **before** multiplying: `long count = (long) (i + 1) * (n - i);`.

---

## 2. Fixed-Size Sliding Window Mechanics
- **Number of subarrays of fixed length $K$:** $(N - K) - 0 + 1 = N - K + 1$.
- **Transition between adjacent windows $[s - 1, e - 1] \rightarrow [s, e]$:**

```mermaid
flowchart LR
    W1["Prev Window: A[s-1 .. e-1]"] -->|" - A[s - 1] + A[e] "| W2["Next Window: A[s .. e]"]
```

- **Complexity:** $O(K)$ to build the initial window + $O(N - K)$ slides $= O(N)$ time and $O(1)$ space.

---

## Connections & Problems
- Related Patterns: [[Pattern - Contribution Technique]] | [[Pattern - Fixed-Size Sliding Window]]
- Previous Topic: [[Lab - Prefix Sum & Carry Forward]]
- Problems Practicing This Topic:
  - [[Sum of All Subarray Sums]]
  - [[Max Subarray Sum of Length K]]
  - [[Equilibrium Index]]
