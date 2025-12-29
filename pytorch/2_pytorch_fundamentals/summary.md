# 🔢 PyTorch Fundamentals — Tensors, Ops & Autograd

## 🧠 Core Principle

> **Everything in PyTorch is a tensor.**
> Models, data, parameters, gradients — all tensors.

---

# 🔢 Tensors (Data Containers)

A **tensor** is a multi-dimensional numerical array with:

* shape
* dtype
* device
* (optional) gradients

### Tensor Ranks

| Name   | Dim | Example                       |
| ------ | --- | ----------------------------- |
| Scalar | 0D  | `torch.tensor(3)`             |
| Vector | 1D  | `torch.tensor([1,2])`         |
| Matrix | 2D  | `torch.tensor([[1,2],[3,4]])` |
| Tensor | 3D+ | `torch.rand(1,3,224,224)`     |

---

## 🧱 Creating Tensors

* `torch.tensor(data)` → from Python data
* `torch.zeros(shape)` → all zeros
* `torch.ones(shape)` → all ones
* `torch.rand(shape)` → uniform `[0,1)`
* `torch.randn(shape)` → normal distribution
* `torch.arange(start, end, step)` → range
* `torch.linspace(start, end, steps)` → evenly spaced

```python
torch.arange(0, 5)
# tensor([0, 1, 2, 3, 4])
```

---

## 📐 Tensor Attributes (Inspecting Tensors)

* `x.ndim` → number of dimensions
* `x.shape` → tensor shape
* `x.dtype` → data type
* `x.device` → CPU / GPU
* `x.item()` → Python scalar (0D only)

```python
x = torch.tensor([[1,2],[3,4]])
x.shape      # torch.Size([2, 2])
x.ndim       # 2
```

---

## 🔁 Tensor Data Types

Common dtypes:

* `torch.float32` → default
* `torch.float16` → faster, less memory
* `torch.int64` → labels, indices

Convert:

* `x.float()` → cast to float
* `x.int()` → cast to int
* `x.type(torch.float16)` → explicit cast

---

# 🧮 Core Tensor Operations

## ➕ Arithmetic Ops (Element-wise)

* `torch.add(A, B)` → `A + B`
* `torch.sub(A, B)` → `A - B`
* `torch.mul(A, B)` → `A * B`
* `torch.div(A, B)` → `A / B`

```python
torch.add(torch.tensor([1,2]), 1)
# tensor([2, 3])
```

---

## 🔢 Reduction Ops (Collapse Dimensions)

* `torch.sum(A)` → sum of elements
* `torch.mean(A)` → average
* `torch.max(A)` → max value
* `torch.min(A)` → min value

```python
torch.mean(torch.tensor([1.,2.,3.]))
# tensor(2.)
```

---

## 📏 Shape & View Ops

* `x.reshape(shape)` → reshape (safe)
* `x.view(shape)` → reshape (shared memory)
* `x.T` → transpose
* `x.squeeze()` → remove size-1 dims
* `x.unsqueeze(dim)` → add dimension

```python
x = torch.tensor([1,2,3])
x.unsqueeze(1)
# shape: [3,1]
```

---

## 🎯 Indexing & Selection

* `x[i]` → index
* `x[:, j]` → column slice
* `torch.argmax(x)` → index of max
* `torch.argmin(x)` → index of min

```python
torch.argmax(torch.tensor([1,5,2]))
# tensor(1)
```

---

## 🔁 Comparison & Masking

* `x == y` → equality mask
* `x > 0` → boolean mask
* `torch.where(cond, a, b)` → conditional select

```python
torch.where(torch.tensor([-1,2]), 0, 1)
# tensor([0, 1])
```

---

## ⚡ Matrix Multiplication (VERY IMPORTANT)

* `torch.matmul(A, B)` → matrix multiply
* `A @ B` → shorthand

Rule:

> Inner dimensions must match.

```python
A = torch.rand(2,3)
B = torch.rand(3,4)
A @ B  # shape: [2,4]
```

---

## 🔀 Randomness & Reproducibility

* `torch.manual_seed(42)` → reproducible randomness
* `torch.rand_like(x)` → random tensor, same shape
* `torch.randn_like(x)` → normal distribution

---

## 🔄 NumPy ↔ PyTorch

* `torch.from_numpy(arr)` → NumPy → Tensor
* `x.numpy()` → Tensor → NumPy

⚠️ Memory is shared unless copied.

---

# 🚀 Device Management (CPU / GPU)

* `torch.cuda.is_available()` → GPU check
* `x.to("cuda")` → move tensor to GPU
* `x.to("cpu")` → move tensor to CPU

⚠️ Model and data **must be on same device**.

---

# 🧠 Autograd (How Learning Happens)

Autograd automatically computes gradients.

## Enable Gradients

* `x.requires_grad_(True)` → track gradients

## Backpropagation

* `loss.backward()` → compute gradients
* `x.grad` → gradient value

```python
x = torch.tensor(2., requires_grad=True)
y = x**2
y.backward()
x.grad  # tensor(4.)
```

---

## 🚫 Disable Gradients (Inference / Validation)

Use when **not training**.

* `torch.no_grad()` → legacy
* `torch.inference_mode()` → preferred

```python
with torch.inference_mode():
    preds = model(x)
```

Benefits:

* Faster
* Less memory
* Safer

---

# 🧠 Broadcasting (Silent Power ⚠️)

Allows ops on different shapes.

```python
torch.tensor([1,2,3]) + 1
# tensor([2,3,4])
```

⚠️ Powerful but easy to misuse.

---

# 🧭 How to Think in PyTorch

* Everything is a tensor
* Shapes are contracts
* Ops are vectorized
* Gradients flow backward
* Training ≠ inference

---

# 🧠 Common Pitfalls

* Shape mismatch
* Device mismatch
* Forgetting `.backward()`
* Forgetting to disable gradients
* Silent broadcasting bugs

---

# 🧪 Practice Exercises (Easy → Hard)

## 🟢 Easy

1. Create a tensor of shape `(3,4)` filled with ones
2. Convert an `int` tensor to `float32`
3. Generate reproducible random tensors

## 🟡 Medium

4. Multiply two matrices using `@`
5. Add a new dimension to a vector
6. Move a tensor to GPU (if available)
7. Use `torch.where()` to threshold values

## 🔴 Hard

8. Compute gradients of `y = x³ + 2x`
9. Implement manual linear regression with tensors
10. Detect and fix a broadcasting bug
11. Compare `view()` vs `reshape()` memory behavior

---

## 🧠 Final Mental Models

* Tensor = data + shape + device
* Autograd = automatic calculus
* GPU = matrix engine
* PyTorch = controlled flexibility