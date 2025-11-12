# 📝 Typing

**Definition:**
Typing defines how variables’ data types are handled in a language.

**Static Typing:**
Type is checked **at compile time** — e.g., `C`, `Java`.

**Dynamic Typing:**
Type is checked **at runtime** — e.g., `Python`.

**Static vs Dynamic Typing:**
- 🕐 Static → safer, faster, strict.
- 🔄 Dynamic → flexible, but prone to runtime errors.
- 🧩 Python allows **optional** static typing via **type hints** and tools like `mypy`.

**Using `mypy`:**
```python
pip install mypy
mypy <your_script.py>
```

---

# 🧱 Mutable vs Immutable Types

**Mutable Types**
Can change in place (same memory address).
Examples: `list`, `dict`, `set`
```python
# Demonstrating mutable types
list1 = [1, 2, 3]
list2 = list1  # same reference

list1.append(4)
print(list2)  # also changed
```

**Copy vs Deep Copy:**
```python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)      # shallow copy (references inner lists)
c = copy.deepcopy(a)  # full independent copy

a[0][0] = 99
print(b)  # inner list changed
print(c)  # unchanged ✅
```

**Immutable Types**

Cannot be changed in place; reassignment creates a new object.
Examples: `int`, `float`, `str`, `tuple`
```python
# Demonstrating immutable types
x = 10
y = x
x = 15
print(y)  # still 10
```

---

# ⚡ Transform Functions

**1. `lambda` Functions**
Short, anonymous one-liners.
```py
lambda args: expression
```

Example:
```py
add_ten = lambda x: x + 10
print(add_ten(5))  # 15
```

**2. `map()` → Apply to All**
Applies a function to each element of an iterable.
```py
prices = [100, 200, 300]
discounted = list(map(lambda p: round(p * 0.85, 2), prices))
print(discounted)

# Output → [85.0, 170.0, 255.0]
```

**3. `filter()` → Keep Some**
Filters elements that meet a condition.
```py
users = [
  {"name": "Anele", "active": True},
  {"name": "Sam", "active": False}
]
active = list(filter(lambda u: u["active"], users))
print(active)

# Output → [{"name": "Anele", "active": True}]
```

**4. `reduce()` → Combine All**
Applies a rolling computation to reduce to one value.
```py
from functools import reduce
sales = [100, 250, 50]
total = reduce(lambda x, y: x + y, sales)
print(total)
# Output → 400
```

**5. `zip()` → Combine Iterables**
Pairs items from multiple iterables.
```py
names = ["Anele", "Sam", "Lebo"]
scores = [90, 85, 95]
paired = list(zip(names, scores))
print(paired)

# Output → [('Anele', 90), ('Sam', 85), ('Lebo', 95)]
```

**6. `enumerate()` → Index + Value**
Adds a counter to an iterable.
```py
print(list(enumerate(["A", "B", "C"], start=1)))

# Output → [(1, A), (2, B), (3, C)]
```

---

# 🧠 Summary

| Concept          | Description               | Example                           |
| ---------------- | ------------------------- | --------------------------------- |
| Mutable          | Can change in place       | list, dict                        |
| Immutable        | New object on change      | int, str                          |
| Copy vs DeepCopy | shallow vs full clone     | `copy.copy()` / `copy.deepcopy()` |
| Lambda           | Inline anonymous function | `lambda x: x + 1`                 |
| map()            | Transform all             | Apply discount                    |
| filter()         | Keep some                 | Active users                      |
| reduce()         | Combine all               | Sum of sales                      |
| zip()            | Merge lists               | Names + scores                    |
| enumerate()      | Add index                 | Loop with index                   |
