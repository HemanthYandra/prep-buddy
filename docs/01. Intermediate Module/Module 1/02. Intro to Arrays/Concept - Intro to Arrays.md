---
module: Intermediate Module 1
topic: Intro to Arrays
type: concept
status: completed
---

# Intro to Arrays

## Core Idea & Mental Model
- An **array** stores a fixed number of elements of the same data type in **contiguous memory**.
- Because elements sit side by side in memory, accessing `arr[i]` takes **$O(1)$** time via base-address offset calculation.
- Valid indices for length $N$ (`arr.length`) are **`0` to `N - 1`**. Accessing `arr[-1]` or `arr[N]` throws `ArrayIndexOutOfBoundsException`.

---

## Array Fundamentals in Java

```java
int[] arr = new int[5];  // Allocates 5 ints, default-initialized to 0
int[] preset = {10, 20, 30};  // Direct initialization
```

- Printing `arr` directly prints its object reference hash, not its contents—iterate with a loop or `Arrays.toString(arr)`.
- **Choosing neutral initial values:**
  - Running sum: start at `0` (use `long` if sums can exceed `Integer.MAX_VALUE`).
  - Running product: start at `1`.
  - Maximum value: start at `Integer.MIN_VALUE` (never `0`, which fails if all array elements are negative).
  - Minimum value: start at `Integer.MAX_VALUE`.

---

## Core Linear Operations

### 1. Frequency of $K$ ($O(N)$ time, $O(1)$ space)
```java
public static int frequencyOfK(int[] arr, int k) {
    int count = 0;
    for (int i = 0; i < arr.length; i++) {
        if (arr[i] == k) {
            count++;
        }
    }
    return count;
}
```

### 2. Maximum Element ($O(N)$ time, $O(1)$ space)
```java
public static int maxElement(int[] arr) {
    int max = Integer.MIN_VALUE;
    for (int i = 0; i < arr.length; i++) {
        if (arr[i] > max) {
            max = arr[i];
        }
    }
    return max;
}
```

### 3. Reverse an Array in Range `[start, end]` ($O(N)$ time, $O(1)$ space)
Use two opposite-end pointers `i = start` and `j = end`, swapping with a temporary variable until `i >= j`.

```java
public static void reverse(int[] arr, int start, int end) {
    int i = start;
    int j = end;
    while (i < j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
        i++;
        j--;
    }
}
```

---

## Dynamic Arrays (`ArrayList`)
- Standard arrays have a fixed capacity; growing one manually requires allocating a new array and copying elements in $O(N)$.
- Java's `ArrayList<E>` handles resizing automatically and stores object wrapper types (e.g., `Integer` instead of `int`).

```java
ArrayList<Integer> list = new ArrayList<>();
list.add(50);          // Append at end
int val = list.get(0); // Read at index 0
list.set(0, 20);       // Update at index 0
int sz = list.size();  // Current element count
```

---

## Connections & Problems
- Previous Topic: [[Concept - Time & Space Complexity]]
- Next Topic: [[Lab - TC, SC, Output & Debugging]]
- Problems Practicing This Topic:
  - [[Rotate Array Right by K]]

