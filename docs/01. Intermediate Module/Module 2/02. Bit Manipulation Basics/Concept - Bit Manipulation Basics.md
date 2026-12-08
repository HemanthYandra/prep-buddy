---
module: Intermediate Module 2
topic: Bit Manipulation Basics
type: concept
status: completed
---

# Bit Manipulation Basics

## Core Idea & Mental Model
- Computers represent data in **binary (base 2)** using bits (`0` and `1`), where each bit position represents a power of $2$.
- Bitwise operators (`&`, `|`, `^`, `~`) manipulate individual bit positions directly, enabling $O(1)$-space state packing and algebraic cancellation tricks like XOR.

---

## 1. Conversions & Binary Addition
- **Binary to Decimal ($O(L)$):** Scan right-to-left, adding $2^k$ whenever bit $k$ is `1`.
- **Decimal to Binary ($O(\log N)$):** Repeatedly divide $N$ by $2$, recording remainders `N % 2` from least significant bit to most significant bit.
- **Base Addition Rule:** For each column from right to left with carry:
  $$\text{sum} = \text{bit}_A + \text{bit}_B + \text{carry}, \quad \text{digit} = \text{sum} \bmod 2, \quad \text{carry} = \lfloor \text{sum} / 2 \rfloor$$

---

## 2. Bitwise Operators & XOR Identities

| Operator | Meaning | Rule |
| :--- | :--- | :--- |
| `&` | Bitwise AND | `1` iff both bits are `1` |
| `\|` | Bitwise OR | `1` iff at least one bit is `1` |
| `^` | Bitwise XOR | `1` iff bits differ (`0` if equal) |
| `~` | Bitwise NOT | Inverts every bit (`0 <-> 1`) |

- **Key XOR Properties:**
  - $a \oplus a = 0$
  - $a \oplus 0 = a$
  - Commutative and associative: order of XOR does not change the result.

---

## 3. Signed Representation, Bit Ranges & Overflow
- **Two's Complement (Signed Integers):** Negative numbers are stored by inverting bits (1's complement) and adding `1`. The Most Significant Bit (MSB) carries negative place value $-2^{B-1}$.
- **Signed Range for $B$ bits:**
  $$[-2^{B-1},\; 2^{B-1} - 1]$$
  - `int` ($32$ bits): $\approx -2.14 \times 10^9$ to $+2.14 \times 10^9$ (safe up to $\sim 10^9$).
  - `long` ($64$ bits): $\approx -9.22 \times 10^{18}$ to $+9.22 \times 10^{18}$ (safe up to $\sim 10^{18}$).

> [!warning] Operand Type Decides Arithmetic Type
> In `long c = a * b;` where `a` and `b` are `int`, `a * b` overflows in 32-bit `int` **before** widening to `long`. Cast an operand first: `long c = (long) a * b;`.

---

## Connections & Problems
- Previous Topic: [[Concept - Memory Management & Sorting Basics]]
- Next Topic: [[Concept - 2D Matrices]]
- Problems Practicing This Topic:
  - [[Single Number]]

