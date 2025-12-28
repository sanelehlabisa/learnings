# 🧠 PyTorch Fundamentals

## 🤔 Why Deep Learning?

Use deep learning when **rules don’t scale**.

* Too many rules to write
* Rules change over time
* Patterns are hidden in data

> If a simple rule-based system works, use it.
> Deep learning is for when rules collapse.

---

## ⚖️ Machine Learning vs Deep Learning

### 📊 Machine Learning

* Best for **structured/tabular data**
* Faster to train, easier to explain
* Manual feature engineering

Examples:

* Random Forest
* XGBoost
* SVM
* k-NN

---

### 🧠 Deep Learning

* Best for **unstructured data**
* Learns features automatically
* Needs more data + compute

Examples:

* CNNs (images)
* RNNs (sequences)
* Transformers (everything)

---

## 🧠 Neural Networks (Mental Model)

A neural network is a **parameterized function**.

```
Input → Numbers → Layers → Representation → Output
```

* Input layer → receives data
* Hidden layers → learn features
* Output layer → prediction

Training = adjusting numbers to reduce error.

---

## 🎓 Types of Learning

* **Supervised** → labeled data
* **Unsupervised / Self-supervised** → structure discovery
* **Transfer Learning** → reuse learned features
* **Reinforcement Learning** → reward-based learning

---

## 🌍 Deep Learning Use Cases

* Image classification & detection
* Speech recognition
* Translation (Seq2Seq)
* Recommendation systems
* Spam detection

---

# 🔥 What Is PyTorch?

**PyTorch** is a Python deep learning framework designed for **research + production**.

Why it dominates:

* 🧪 Dynamic computation graphs
* ⚡ GPU & multi-GPU support
* 📦 Full ML pipeline
* 🧠 Python-first & readable

Originally built at Meta, now industry standard.

---

## 🖥️ Hardware Acceleration

* **CPU** → general purpose
* **GPU** → parallel tensor math (CUDA)
* **TPU** → specialized tensor hardware (Google)

Deep learning = matrix math → parallel hardware wins.

---

# 🔢 Tensors — The Core Abstraction

A **tensor** is a numerical container with shape.

| Concept | Example                       |
| ------- | ----------------------------- |
| Scalar  | `torch.tensor(7)`             |
| Vector  | `torch.tensor([1,2])`         |
| Matrix  | `torch.tensor([[1,2],[3,4]])` |
| Tensor  | `torch.rand(1,3,224,224)`     |

Everything in PyTorch is a tensor.

---

## 🧱 Tensor Creation

* `torch.tensor(data)` → from Python data
* `torch.rand(shape)` → random values `[0,1)`
* `torch.randn(shape)` → normal distribution
* `torch.zeros(shape)` → all zeros
* `torch.ones(shape)` → all ones
* `torch.arange(start, end, step)` → range
* `torch.linspace(start, end, steps)` → evenly spaced

---

## 📐 Tensor Attributes

* `tensor.ndim` → number of dimensions
* `tensor.shape` → tensor shape
* `tensor.dtype` → data type
* `tensor.device` → CPU or GPU
* `tensor.item()` → Python scalar from 0D tensor

---

## 🔁 Tensor Data Types

* `torch.float32` → default, fast
* `torch.float16` → memory efficient
* `torch.int64` → indices & labels

Convert:

* `tensor.float()` → cast to float
* `tensor.type(torch.int64)` → explicit cast

---

# 🧮 Core Tensor Operations

## ➕ Math Ops

* `torch.add(A, B)` → element-wise add
* `torch.sub(A, B)` → element-wise subtract
* `torch.mul(A, B)` → element-wise multiply
* `torch.div(A, B)` → element-wise divide

---

## 🔢 Reduction Ops

* `torch.sum(A)` → sum of elements
* `torch.mean(A)` → average
* `torch.max(A)` → max value
* `torch.min(A)` → min value

---

## 📏 Shape & View Ops

* `A.reshape(shape)` → reshape tensor
* `A.view(shape)` → reshape (shared memory)
* `A.T` → transpose
* `A.squeeze()` → remove size-1 dims
* `A.unsqueeze(dim)` → add dimension

---

## 🎯 Indexing & Selection

* `A[0]` → first row
* `A[:, 1]` → all rows, column 1
* `torch.argmax(A)` → index of max
* `torch.argmin(A)` → index of min

---

## 🔁 Comparison Ops

* `A == B` → equality check
* `A > 5` → boolean mask
* `torch.where(A > 0, 1, 0)` → conditional

---

## 🔀 Randomness & Reproducibility

* `torch.manual_seed(42)` → reproducible results
* `torch.rand_like(A)` → random tensor, same shape

---

## ⚡ Matrix Multiplication (Critical)

* `torch.matmul(A, B)` → matrix multiply
* `A @ B` → shorthand operator

Rule:

> Inner dimensions must match.

---

## 🔄 NumPy ↔ PyTorch

* `torch.from_numpy(arr)` → NumPy → Tensor
* `tensor.numpy()` → Tensor → NumPy

⚠️ Shares memory unless copied.

---

## 🚀 Device Management

* `torch.cuda.is_available()` → GPU check
* `tensor.to("cuda")` → move to GPU
* `tensor.to("cpu")` → move to CPU

Models + data must be on the **same device**.

---

## 🧠 Autograd (Foundations of Training)

* `tensor.requires_grad_(True)` → track gradients
* `loss.backward()` → compute gradients
* `tensor.grad` → access gradients

This powers backpropagation.

---

## 🎲 Why Random Initialization Matters

Neural networks start random.

Training =

> Gradually shaping randomness into structure.

---

## 🧪 Exercises & Demos (Key Lessons)

* Shapes matter more than values
* Broadcasting is powerful but dangerous
* Device mismatches break code
* Reproducibility saves sanity

---

## 🧭 How to Think in PyTorch

* Everything is a tensor
* Shapes are contracts
* Operations are vectorized
* Models are functions
* Training is optimization

---

## 🔗 Core Resources

* 📘 Book: [https://www.learnpytorch.io](https://www.learnpytorch.io)
* 💻 Code: [https://github.com/mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning)
* 💬 Discussions: [https://github.com/mrdbourke/pytorch-deep-learning/discussions](https://github.com/mrdbourke/pytorch-deep-learning/discussions)
* 🐞 Issues: [https://github.com/mrdbourke/pytorch-deep-learning/issues](https://github.com/mrdbourke/pytorch-deep-learning/issues)
* 🔥 Docs: [https://pytorch.org](https://pytorch.org)

---

## 🧠 Mental Models

* Tensor = data + shape
* Model = function with parameters
* Training = minimizing error
* GPU = fast matrix engine
* PyTorch = experimentation first