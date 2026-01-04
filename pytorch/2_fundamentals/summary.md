# 🔢 Fundamentals — PyTorch, Tensors, Ops & Autograd

---

## 🔥 What Is PyTorch?

**PyTorch** = open source machine & deep learning framework for Python 🐍

Key strengths:

* Dynamic computation graphs
* GPU acceleration 🚀
* Research-friendly + production-ready

---

## 🔁 The PyTorch Workflow

```
Data → Model → Loss → Optimizer → Train → Evaluate → Deploy
```

Core building blocks:

* **Tensor**
* **Model**
* **Loss function**
* **Optimizer**

## 🧠 Core Principle

> **Everything in PyTorch is a tensor.**
> Models, data, parameters, gradients — all tensors.

---

## 🔢 Tensors (Data Containers)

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
* `x.requires_grad` → gradient tracking
* `x.grad` → tensor's gradient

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
* `torch.LongTensor` → labels, indices, more memory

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
* `torch.pow(A, B)` → `A ** B`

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
* `torch.item()` → get original value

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

## ⚡ Matrix Multiplication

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

## 🚀 Device Management (CPU / GPU)

* `torch.cuda.is_available()` → GPU check
* `x.to("cuda")` → move tensor to GPU
* `x.to("cpu")` → move tensor to CPU

⚠️ Model and data **must be on same device**.

---

## 🧠 Autograd (How Learning Happens)

Autograd automatically computes gradients.

### Enable Gradients

* `x.requires_grad_(True)` → track gradients

### Backpropagation

* `loss.backward()` → compute gradients
* `x.grad` → gradient value

```python
x = torch.tensor(2., requires_grad=True)
y = x**2
y.backward()
x.grad  # tensor(4.)
```

---

### 🚫 Disable Gradients (Inference / Validation)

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

## 🧠 Broadcasting (Silent Power ⚠️)

Allows ops on different shapes.

```python
torch.tensor([1,2,3]) + 1
# tensor([2,3,4])
```

⚠️ Powerful but easy to misuse.

---

## 🧭 How to Think in PyTorch

* Everything is a tensor
* Shapes are contracts
* Ops are vectorized
* Gradients flow backward
* Training ≠ inference

---

## 🧠 Common Pitfalls

* Shape mismatch
* Device mismatch
* Forgetting `.backward()`
* Forgetting to disable gradients
* Silent broadcasting bugs

---

## 🧪 Practice Exercises (Easy → Hard)

### 🟢 Easy

1. Create a tensor of shape `(3,4)` filled with ones
2. Convert an `int` tensor to `float32`
3. Generate reproducible random tensors

### 🟡 Medium

4. Multiply two matrices using `@`
5. Add a new dimension to a vector
6. Move a tensor to GPU (if available)
7. Use `torch.where()` to threshold values

### 🔴 Hard

8. Compute gradients of `y = x³ + 2x`
9. Implement manual linear regression with tensors
10. Detect and fix a broadcasting bug
11. Compare `view()` vs `reshape()` memory behavior

## 📦 Extra Curriculum

### 🧱 Tensors

A **tensor** is a generalization of numbers, vectors, and matrices.

| Name   | Rank | Example                   |
| ------ | ---- | ------------------------- |
| Scalar | 0D   | `3`                       |
| Vector | 1D   | `[x₁, x₂, x₃]`            |
| Matrix | 2D   | `[[a,b],[c,d]]`           |
| Tensor | 3D+  | `(batch, channels, H, W)` |

---

### 🧭 Coordinate-Free Thinking

* Scalars → magnitude only
* Vectors → magnitude + direction
* Tensors → relationships across dimensions

Why tensors matter:

* Same math works across **any dimension**
* Enables GPU parallelism ⚡
* Basis of **deep learning abstraction**

---

### 📊 Data in PyTorch (Dataset & DataLoader)

PyTorch separates **data storage** from **data loading**.

* `Dataset` → how data is stored & accessed
* `DataLoader` → batching, shuffling, parallel loading

```python
from torch.utils.data import DataLoader
loader = DataLoader(dataset, batch_size=32, shuffle=True)
```

Benefits:

* Lower memory usage 💾
* Faster training ⚡
* Stochastic gradients (better generalization)

---

### 🖼️ Domain Libraries (Ready-to-Use Data)

PyTorch ecosystem includes:

* `torchvision` → images 📷
* `torchtext` → text 📝
* `torchaudio` → audio 🔊

Each provides:

* Datasets
* Transforms
* Pretrained models

---

### 🧠 Model Definition Pattern

All models follow the same structure:

```python
class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = nn.Linear(10, 1)

    def forward(self, x):
        return self.layer(x)
```

Rules:

* Define layers in `__init__`
* Define data flow in `forward`
* Parameters = **weights + biases**

---

### ⚙️ Optimization Loop (High-Level)

Training = minimizing a loss 📉

```
Forward → Loss → Backward → Update
```

Components:

* **Loss function** → measures error
* **Optimizer** → updates parameters
* **Epochs** → full passes over data

---

### 💾 Saving & Loading Models

Best practice: save **state_dict** only.

```python
torch.save(model.state_dict(), "model.pt")
model.load_state_dict(torch.load("model.pt"))
```

Why:

* Lightweight
* Flexible
* Version-safe