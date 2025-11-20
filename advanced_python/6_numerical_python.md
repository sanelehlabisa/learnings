
# 🧮 Numerical Python — NumPy

## 📘 What is NumPy?

NumPy is a **fast numerical computation library** built around the `ndarray` — a compact, contiguous, C-optimized array. It enables:

* Vectorized operations (no Python loops)
* Efficient numerical computing
* Linear algebra, random numbers, broadcasting

**Install**

```bash
pip install numpy
```

**Import**

```python
import numpy as np
```

---

## 📦 Array Creation (Common Methods)

| Method             | Description          | Example              |
| ------------------ | -------------------- | -------------------- |
| `np.array()`       | From list/tuple      | `np.array([1,2,3])`  |
| `np.zeros()`       | Array of zeros       | `np.zeros((2,3))`    |
| `np.ones()`        | Array of ones        | `np.ones(4)`         |
| `np.full()`        | Filled with constant | `np.full((2,2), 7)`  |
| `np.arange()`      | Range values         | `np.arange(0,10,2)`  |
| `np.linspace()`    | Even spacing         | `np.linspace(0,1,5)` |
| `np.random.rand()` | Random floats        | `np.random.rand(3)`  |
| `np.eye()`         | Identity matrix      | `np.eye(3)`          |

### Example

```python
np.arange(6).reshape(2,3)
# [[0 1 2]
#  [3 4 5]]
```

---

## 🔍 Indexing & Slicing

| Operation | Code            |
| --------- | --------------- |
| Row       | `arr[0]`        |
| Column    | `arr[:,1]`      |
| Slice     | `arr[0:2, 1:3]` |
| Reverse   | `arr[::-1]`     |

### Example

```python
arr = np.array([[10,20,30],[40,50,60]])
arr[:,1]
# [20 50]
```

---

## 🔧 Reshape & Manipulation

| Method          | Description      |
| --------------- | ---------------- |
| `reshape()`     | Change shape     |
| `ravel()`       | Flatten (view)   |
| `flatten()`     | Flatten (copy)   |
| `.T`            | Transpose        |
| `concatenate()` | Join arrays      |
| `vstack()`      | Vertical stack   |
| `hstack()`      | Horizontal stack |

### Example

```python
np.arange(6).reshape(2,3).T
# [[0 3]
#  [1 4]
#  [2 5]]
```

---

## ➗ Vectorized Math (UFUNCs)

| Function                               | Meaning                |
| -------------------------------------- | ---------------------- |
| `np.add`, `np.subtract`, `np.multiply` | Element-wise math      |
| `np.sin`, `np.exp`, `np.log`           | Element-wise transform |
| `np.sqrt`                              | Square root            |
| `np.mean`, `np.sum`, `np.std`          | Reductions             |
| `np.max`, `np.min`, `np.argmax`        | Aggregations           |

### Example

```python
a = np.array([1,2,3])
a * 10
# [10 20 30]
```

---

## 📊 Broadcasting (Important)

| Shape A | Shape B | Result        |
| ------- | ------- | ------------- |
| (3,)    | scalar  | element-wise  |
| (3,1)   | (3,)    | stretch B     |
| (2,3)   | (3,)    | match columns |

### Example

```python
np.array([1,2,3]) + 5
# [6 7 8]
```

---

## 📐 Linear Algebra

| Operation       | Code               |
| --------------- | ------------------ |
| Dot product     | `np.dot(a,b)`      |
| Matrix multiply | `a @ b`            |
| Determinant     | `np.linalg.det(A)` |
| Inverse         | `np.linalg.inv(A)` |
| Eigenvalues     | `np.linalg.eig(A)` |

### Example

```python
A = np.array([[2,1],[1,3]])
np.linalg.det(A)
# 5.0
```

---

## 🎲 Random Utilities

| Function    | Description      |
| ----------- | ---------------- |
| `rand()`    | Random floats    |
| `randint()` | Random integers  |
| `choice()`  | Random selection |
| `seed()`    | Reproducibility  |

### Example

```python
np.random.seed(0)
np.random.randint(1, 10, 3)
# [6 1 4]
```

---

## 💡 Tip

Use `help(np.function)` or `dir(np)` to explore more built-ins.

