---
track: Intermediate
module: Intermediate Module 2
topic: Strings
type: concept
status: completed
---

# Strings & Immutability

## Core Idea & Mental Model
- A **String** is a sequence of characters; a **substring** is any contiguous slice of characters within a string (analogous to a subarray).
- A string of length $N$ has $\frac{N(N + 1)}{2}$ non-empty substrings.
- In Java, `String` objects are **immutable**—once created, their character contents cannot be altered in place.

---

## ASCII & Case Toggling
- `'A'`–`'Z'` have ASCII codes `65`–`90`; `'a'`–`'z'` have ASCII codes `97`–`122`; `'0'`–`'9'` have ASCII codes `48`–`57`.
- The ASCII difference between uppercase and lowercase of the same letter is **$32$**:
  - Lowercase to uppercase: `(char) (ch - 32)`
  - Uppercase to lowercase: `(char) (ch + 32)`

> [!important] Avoid Repeated String Concatenation in Java
> Appending characters with `+=` on a `String` inside a loop creates a new `String` object and copies characters each time, degrading to $O(N^2)$. Convert via `char[] arr = s.toCharArray();` for in-place character edits or use `StringBuilder` for dynamic construction.

```java
public static String toggleCase(String s) {
    char[] arr = s.toCharArray();
    for (int i = 0; i < arr.length; i++) {
        if (arr[i] >= 'A' && arr[i] <= 'Z') {
            arr[i] = (char) (arr[i] + 32);
        } else if (arr[i] >= 'a' && arr[i] <= 'z') {
            arr[i] = (char) (arr[i] - 32);
        }
    }
    return new String(arr);
}
```

---

## Palindrome Check on a Substring `[start, end]` ($O(N)$ time, $O(1)$ space)
Use two pointers moving inward from `start` and `end`:

```java
public static boolean isPalindromeRange(String s, int start, int end) {
    while (start < end) {
        if (s.charAt(start) != s.charAt(end)) {
            return false;
        }
        start++;
        end--;
    }
    return true;
}
```

---

## String Immutability & `StringBuilder`
- String literals with identical characters share immutable objects in the **String Pool**.
- Operations like `s.concat(...)` return a **new** `String` reference without modifying the original object.
- Use `StringBuilder` when building strings incrementally inside loops (`sb.append(...)` in amortized $O(1)$, then `sb.toString()`).

---

## Connections & Problems
- Previous Topic: [[Concept - 2D Matrices]]
- Next Topic: [[Lab - 2D Matrices & Strings]]
- Problems Practicing This Topic:
  - [[Longest Palindromic Substring]]
  - [[Reverse String Word by Word]]

## Active Recall Check
- [ ] Why does concatenating a `String` inside a loop of $N$ iterations cost $O(N^2)$ in Java?
- [ ] How do I convert a `char[]` back into a `String` properly (`new String(arr)` vs. `arr.toString()`)?