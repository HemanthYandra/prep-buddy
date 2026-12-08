---
track: Intermediate
module: Intermediate Module 2
topic: 2D Matrices
type: concept
status: completed
---

# 2D Matrices

## Core Idea & Mental Model
- A 2D array `int[][] mat = new int[N][M]` in Java is an **array of $N$ row references**, where each row points to a 1D `int[]` array of length $M$.
- `mat.length` is the number of rows ($N$), and `mat[0].length` is the number of columns ($M$).
- Cell `(r, c)` is accessed as `mat[r][c]` (`0 <= r < N`, `0 <= c < M`); default value for `int` cells is `0`.

---

## Corner Indices of an $N \times M$ Matrix
- **Top-left:** `mat[0][0]`
- **Top-right:** `mat[0][M - 1]`
- **Bottom-left:** `mat[N - 1][0]`
- **Bottom-right:** `mat[N - 1][M - 1]`

---

## Standard Traversal Patterns ($O(N \times M)$ time, $O(1)$ space)

### 1. Row-by-Row & Row Wave Form
- **Row-by-row:** Outer loop `r` from `0` to `N - 1`, inner loop `c` from `0` to `M - 1`.
- **Row wave form:** For even rows (`r % 2 == 0`), scan `c` left-to-right (`0` to `M - 1`); for odd rows (`r % 2 != 0`), scan `c` right-to-left (`M - 1` down to `0`).

```java
public static void printRowWave(int[][] mat) {
    int n = mat.length;
    int m = mat[0].length;

    for (int r = 0; r < n; r++) {
        if (r % 2 == 0) {
            for (int c = 0; c < m; c++) {
                System.out.print(mat[r][c] + " ");
            }
        } else {
            for (int c = m - 1; c >= 0; c--) {
                System.out.print(mat[r][c] + " ");
            }
        }
    }
}
```

### 2. Column-by-Column & Column Wave Form
- **Column-by-column:** Outer loop `c` from `0` to `M - 1`, inner loop `r` from `0` to `N - 1`.
- **Column wave form:** For even columns (`c % 2 == 0`), scan `r` top-to-bottom (`0` to `N - 1`); for odd columns (`c % 2 != 0`), scan `r` bottom-to-top (`N - 1` down to `0`).

```java
public static void printColumnWave(int[][] mat) {
    int n = mat.length;
    int m = mat[0].length;

    for (int c = 0; c < m; c++) {
        if (c % 2 == 0) {
            for (int r = 0; r < n; r++) {
                System.out.print(mat[r][c] + " ");
            }
        } else {
            for (int r = n - 1; r >= 0; r--) {
                System.out.print(mat[r][c] + " ");
            }
        }
    }
}
```

---

## Max of Matrix & Max of Every Row
- **Max of entire matrix ($O(N \times M)$ time, $O(1)$ space):** Track `max = Integer.MIN_VALUE` across all `(r, c)`.
- **Max of every row ($O(N \times M)$ time, $O(N)$ output array):** For each row `r` (`0 .. N - 1`), find the maximum over `c` (`0 .. M - 1`) and store in `rowMax[r]` (size $N$).

```java
public static int[] maxOfEachRow(int[][] mat) {
    int n = mat.length;
    int m = mat[0].length;
    int[] ans = new int[n];

    for (int r = 0; r < n; r++) {
        int max = Integer.MIN_VALUE;
        for (int c = 0; c < m; c++) {
            if (mat[r][c] > max) {
                max = mat[r][c];
            }
        }
        ans[r] = max;
    }
    return ans;
}
```

---

## Connections & Next Steps
- Previous Topic: [[Concept - Bit Manipulation Basics]]
- Next Topic: [[Concept - Strings & Immutability]]
- Lab & Matrix Problems: [[Lab - 2D Matrices & Strings]] | [[Search in Row-Wise Column-Wise Sorted Matrix]]

## Active Recall Check
- [ ] Can I write row-wave and column-wave traversals without mixing up `mat.length` and `mat[0].length`?
- [ ] Do I know the exact corner indices of an $N \times M$ matrix?

