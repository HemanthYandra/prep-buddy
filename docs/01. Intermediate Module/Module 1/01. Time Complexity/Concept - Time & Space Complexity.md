---
module: Intermediate Module 1
topic: Time Complexity
type: concept
status: completed
---

# Time & Space Complexity

## Core Idea & Mental Model
- We cannot compare two algorithms by **execution time** in seconds because runtime varies with OS, CPU, background load, and programming language.
- Instead, we count the **number of operations (iterations)** as a function of the input size $N$.
- Servers typically execute around **$10^8$ iterations per second**. If an algorithm performs significantly more operations than this for the given constraints, it results in **TLE (Time Limit Exceeded)**.

---

## Big O Rules
1. Count iterations in terms of the input size $N$ (or multiple inputs $N, M$).
2. Drop lower-order terms.
3. Drop constant coefficients (Big O describes asymptotic growth for very large inputs).

| Expression | Dominant Term | Big O |
| :--- | :--- | :--- |
| $2N + 100$ | $2N$ | $O(N)$ |
| $5N^2 + 3N + 500$ | $5N^2$ | $O(N^2)$ |
| $100$ (fixed loop) | $100$ | $O(1)$ |

### Order of Growth
$$O(1) < O(\log N) < O(\sqrt{N}) < O(N) < O(N \log N) < O(N^2) < O(2^N) < O(N!) < O(N^N)$$

---

## Logarithms & Math Foundations

### Logarithms
A logarithm is the inverse of exponentiation: $\log_a b = k \iff a^k = b$.
- Since $2^5 = 32$, $\log_2 32 = 5$.
- Key identity: $\log_a(a^m) = m \cdot \log_a a = m$.
- **Intuition:** $\log_2 N$ is the number of times you can halve $N$ before reaching $1$ (or double from $1$ to reach $N$). For $N = 10^6$, $\log_2(10^6) \approx 20$.

### Range Counting & Series Formulas
- Inclusive range $[a, b]$ contains $b - a + 1$ integers.
- Open range $(a, b)$ contains $b - a - 1$ integers (for $b > a$).
- **Sum of first $N$ natural numbers (AP):**
  $$1 + 2 + 3 + \dots + N = \frac{N(N + 1)}{2}$$
- **Sum of first $N$ terms of a Geometric Progression (GP):**
  $$S_N = \frac{a(r^N - 1)}{r - 1} \quad (r \neq 1)$$
  When $r = 1$, $S_N = a \cdot N$.

---

## Importance of Constraints
Read the constraints **before** writing code to determine the maximum allowed time complexity:

| Constraint on $N$ | Allowed Time Complexities | Typical TLE Complexities |
| :--- | :--- | :--- |
| $N \le 20$ | $O(2^N)$, $O(N!)$ | $O(N^N)$ |
| $N \le 100$ | $O(N^3)$, $O(N^2 \log N)$, $O(N^2)$, $O(N \log N)$, $O(N)$ | $O(2^N)$ |
| $N \le 10^5$ | $O(N \log N)$, $O(N)$, $O(\sqrt{N})$, $O(\log N)$, $O(1)$ | $O(N^2)$ ($\approx 10^{10}$ ops) |
| $N \le 10^6$ | $O(N)$, $O(N \log N)$ ($\approx 2 \times 10^7$ ops), $O(\sqrt{N})$, $O(\log N)$ | $O(N^2)$ ($\approx 10^{12}$ ops) |
| $N \le 10^{18}$ | $O(\sqrt{N})$ ($\approx 10^9$ ops), $O(\log N)$, $O(1)$ | $O(N)$ |

> [!tip] Discipline Before Coding
> Always formulate the logic, verify edge cases, estimate loop iterations, and check constraints **before** implementing in Java.

---

## Space Complexity
- **Space Complexity** is the maximum **extra (auxiliary) memory** used at any point during execution, expressed in Big O.
- **Convention:** Input arguments and the required return output are **not** counted toward auxiliary space; only extra variables, data structures, and recursion call-stack frames are counted.
- Primitive sizes in Java: `int` = $4$ bytes, `long` = $8$ bytes.

| Allocation | Auxiliary Space |
| :--- | :--- |
| Fixed number of variables (`int`, `long`) | $O(1)$ |
| Extra array `new int[N]` | $O(N)$ |
| Extra matrix `new long[N][N]` | $O(N^2)$ |
| Recursive call depth of $N$ | $O(N)$ (call stack) |

---

## Foundational Observation Examples

### 1. Count Factors of $N$ ($N > 0$)
- **Brute Force ($O(N)$ time, $O(1)$ space):** Check every $i \in [1, N]$ for `N % i == 0`. For $N = 10^{18}$, $10^{18}$ iterations would take centuries.
- **Observation ($O(\sqrt{N})$ time, $O(1)$ space):** Factors pair up as $(i, N / i)$. Once $i > \sqrt{N}$, pairs repeat in reverse. If $i == N / i$ (perfect square, e.g., $N = 100, i = 10$), count only $1$ factor instead of $2$.

```java
public static int countFactors(int N) {
    int count = 0;
    for (int i = 1; i <= N / i; i++) {
        if (N % i == 0) {
            if (i == N / i) {
                count += 1;
            } else {
                count += 2;
            }
        }
    }
    return count;
}
```

> [!Question]
> **Why `i <= N / i` is safer than `i * i <= N`? **
> 
> In Java, `int` holds values up to $2^{31} - 1$ ($\approx 2.14 \times 10^9$)?** 
> When `N` is large (for example, near `Integer.MAX_VALUE`), `i * i` is evaluated in 32-bit `int` arithmetic and can overflow past `Integer.MAX_VALUE` into a negative value—causing `i * i <= N` to stay `true` and leading to wrong bounds or an infinite loop. Writing `i <= N / i` (with $i \ge 1, N > 0$) avoids squaring overflow completely without needing `long` or `Math.sqrt(N)`.

### 2. Prime Check ($O(\sqrt{N})$ time, $O(1)$ space)
A prime number has **exactly $2$ factors** ($1$ and $N$). Note that $1$ has only $1$ factor and is neither prime nor composite.

```java
public static boolean isPrime(int N) {
    if (N <= 1) {
        return false;
    }
    return countFactors(N) == 2;
}
```

---

## Connections & Next Steps
- Next Topic in Syllabus: [[Concept - Intro to Arrays]]
- Practice & Debugging Lab: [[Lab - TC, SC, Output & Debugging]]
- Related Mistake Log: [[Mistake - Integer Overflow & Loop Bound Bugs]]

