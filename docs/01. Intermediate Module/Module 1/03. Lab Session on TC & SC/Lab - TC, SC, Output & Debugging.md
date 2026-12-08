---
module: Intermediate Module 1
topic: Lab Session on TC & SC
type: lab
status: completed
---

# Lab Session: TC, SC, Output Prediction & Debugging

## Quick Reference Cheat Sheet

| Loop / Code Pattern | Iterations | Time Complexity |
| :--- | :--- | :--- |
| Single statement / fixed loop (`1` to `100`) | $1$ / $100$ | $O(1)$ |
| Single loop (`1` to $N$) | $N$ | $O(N)$ |
| Sequential loops (`N` then `M`) | $N + M$ | $O(N + M)$ |
| Nested loops (`N` and `N`) | $N \times N$ | $O(N^2)$ |
| Triangular nested loop (`j` from `0` to `i`) | $\frac{N(N+1)}{2}$ | $O(N^2)$ |
| Multiplying/dividing iterator by $2$ (`i *= 2`) | $\log_2 N$ | $O(\log N)$ |

> [!important]
> Count iterations, **not** the magnitude of the returned number. A loop multiplying `result *= 2` $N$ times computes $2^N$, but runs in **$O(N)$** time.

---

## Part 1: Time & Space Complexity Drills

### 1. Nested Loops Twice
```java
void analyze(int N) {
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= N; j++) {
            System.out.println(i + " " + j);
        }
    }
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= N; j++) {
            System.out.println((i + 1) + " " + (j + 1));
        }
    }
}
```
- **TC:** $O(N^2)$ ($N^2 + N^2 = 2N^2 \rightarrow O(N^2)$) | **SC:** $O(1)$

### 2. Doubling Variable (`i *= 2`)
```java
void logScale(int N) {
    int i = 1;
    while (i < N) {
        System.out.println(i);
        i = i * 2;
    }
}
```
- After $k$ steps, $i = 2^k$. Loop terminates when $2^k \ge N \implies k = \lceil \log_2 N \rceil$.
- **TC:** $O(\log N)$ | **SC:** $O(1)$

### 3. Exponential Loop Dominance
```java
int mystery(int N) {
    int result = 0;
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= N; j++) result++;
    }
    for (int i = 1; i <= N; i++) {
        result += (int) Math.log(i);
    }
    for (long i = 1; i <= Math.pow(2, N); i++) {
        result++;
    }
    return result;
}
```
- Total work: $N^2 + N + 2^N$. Highest-order term is $2^N$.
- **TC:** $O(2^N)$ | **SC:** $O(1)$

### 4. Fixed Outer Bound with $N$ Inner Loop
```java
void print(int N) {
    for (int i = 1; i <= 100; i = i * 2) {
        for (int j = 1; j <= N; j++) {
            System.out.println(i + j);
        }
    }
}
```
- Outer loop runs $7$ times ($1, 2, 4, 8, 16, 32, 64$), which is independent of $N$. Inner loop runs $N$ times.
- **TC:** $O(N)$ | **SC:** $O(1)$

### 5. Challenge: Exponential Outer Loop + Linear Countdown
```java
public void solve(int N) {
    for (int i = 0; i < Math.pow(2, N); i++) {
        int j = i;
        while (j > 0) {
            j -= 1;
        }
    }
}
```
- Let $M = 2^N$. Total inner iterations:
  $$0 + 1 + 2 + \dots + (M - 1) = \frac{M(M - 1)}{2} = \frac{2^N(2^N - 1)}{2} = \frac{4^N - 2^N}{2}$$
- **TC:** $O(4^N)$ (equivalently $O(2^{2N})$) | **SC:** $O(1)$

---

## Part 2: Output Prediction Drills

1. **`continue` with modulo:**
   ```java
   int x = 10;
   for (int i = 1; i <= 5; i++) {
       x -= 2;
       if (x % 3 == 0) continue;
       System.out.println(x);
   }
   ```
   - `x` takes values `8, 6, 4, 2, 0`. Both `6` and `0` satisfy `x % 3 == 0` and are skipped.
   - **Output:** `8`, `4`, `2` (each on a new line).

2. **Short-circuit `&&` check:**
   ```java
   for (int i = 1; i <= 4; i++) {
       if (i % 2 == 0 && i * 2 < 7) System.out.println(i);
   }
   ```
   - `i = 2` satisfies both `2 % 2 == 0` and `4 < 7`; `i = 4` fails `8 < 7`.
   - **Output:** `2`.

3. **Doubling loop below `12`:**
   ```java
   int n = 12, j = 1;
   while (j < n) {
       System.out.println(j);
       j = j * 2;
   }
   ```
   - **Output:** `1`, `2`, `4`, `8`.

---

## Part 3: Common Debugging Checklist

| Bug Type | Faulty Pattern | Root Cause | Fix |
| :--- | :--- | :--- | :--- |
| Doubling from zero | `int i = 0; while (i < n) { i *= 2; }` | $0 \times 2 = 0$ forever (infinite loop) | Start `i = 1` |
| Exact equality exit | `for (int i = 1; i != 10; i += 2)` | Odd `i` skips `10` (`9 -> 11`), infinite loop | Use `i < 10` or `i <= 10` |
| Upper bound off-by-one | `for (int i = 0; i <= arr.length; i++)` | Accesses `arr[arr.length]` $\rightarrow$ `ArrayIndexOutOfBoundsException` | Use `i < arr.length` |
| Reverse start bound | `for (int i = arr.length; i >= 0; i--)` | Accesses `arr[arr.length]` on first step | Start at `arr.length - 1` |
| Wrong update sign | `for (int i = 10; i > 0; i++)` | Moves away from termination bound | Use `i--` |
| Uninitialized local var | `int sum; sum += i;` | Java compile-time error | Initialize `int sum = 0;` |

---

## Connections
- Previous Topic: [[Concept - Intro to Arrays]]
- Next Topic: [[Concept - Prefix Sum & Carry Forward]]
- Related Mistake Log: [[Mistake - Integer Overflow & Loop Bound Bugs]]

