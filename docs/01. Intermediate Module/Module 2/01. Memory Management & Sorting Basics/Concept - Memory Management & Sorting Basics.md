---
module: Intermediate Module 2
topic: Memory Management & Sorting Basics
type: concept
status: completed
---

# Memory Management & Sorting Basics

## Core Idea & Mental Model
- **Memory Management** explains *where* variables, stack frames, objects, and arrays live during execution in Java.
- **Sorting** arranges elements in a specific order (ascending or descending) based on a chosen **parameter** (such as value or factor count) so problems involving ordering, dominance, or cost minimization become simpler.

---

## 1. Stack vs. Heap Memory

| Feature | Stack Memory | Heap Memory |
| :--- | :--- | :--- |
| What is stored | Method call frames, parameters, and **local variables** | **Objects, arrays**, and class instances |
| Access / ordering | LIFO (Last-In, First-Out) call stack | Shared dynamic memory pool |
| Cleanup mechanism | Popped automatically when a method returns | Reclaimed by **Garbage Collector** when unreachable |
| Exhaustion error | `StackOverflowError` | `OutOfMemoryError` |

```mermaid
flowchart TD
    S["Call Stack (LIFO)"] --> F1["main(): x=10, ar=#400"]
    F1 --> F2["helper(ar=#400)"]
    H["Heap Memory"] --> A1["#400: int[3] {0, 7, 0}"]
    F1 -. "reference" .-> A1
    F2 -. "copied reference" .-> A1
```

### Pass-by-Value in Java
- Java always passes a **copy** of the variable's value:
  - For **primitives** (`int`, `long`, `char`, `boolean`), the copy is the numeric value itself—modifying the parameter inside a callee never alters the caller's variable.
  - For **arrays / objects**, the copy is the **reference (address)** pointing to the heap object—mutating an element (`a[0] = 50`) modifies the shared array in the heap, whereas reassigning the parameter (`a = new int[1]`) points only the local parameter to a new array.

---

## 2. Sorting Basics & Built-In Utilities
- Always ask: **sorted on what parameter and in what order?** For example, `[1, 13, 9, 6, 12]` is not sorted by value, but **is** sorted in ascending order by **number of factors** (`1, 2, 3, 4, 6`).
- In Java:
  - Primitive arrays (`int[]`): `Arrays.sort(arr);` (ascending).
  - `ArrayList<T>`: `Collections.sort(list);` (ascending).

---

## Connections & Problems
- Next Topic in Syllabus: [[Concept - Bit Manipulation Basics]]
- Problems Practicing This Topic:
  - [[Minimum Cost to Empty an Array]]
  - [[Noble Integers]]

