# 🧠 Deep Learning & PyTorch Fundamentals

## 🤔 Why Deep Learning?

Use deep learning when **rules explode** and humans can’t keep up.

> If simple rules work, use them.
> If rules don’t scale, learn them.

---

## ✅ When Deep Learning Works Best

* 🔢 Too many rules to hand-code
* 🌍 Changing environments
* 📊 Large datasets
* 👁️ Unstructured data (images, text, audio)

Example:
Food classification → pixels → patterns → labels.

---

## ❌ When *Not* to Use Deep Learning

* 🧾 When explanations are required
* ⚙️ When a simple algorithm works
* 🚫 When errors are unacceptable
* 📉 When data is scarce

---

## ⚖️ Machine Learning vs Deep Learning

**Machine Learning**

* Best for structured/tabular data
* Easier to explain, faster to train
* Examples: Random Forest, XGBoost, SVM

**Deep Learning**

* Best for unstructured data
* Learns features automatically
* Examples: CNNs, RNNs, Transformers

---

## 🧠 Neural Networks (Mental Model)

A neural network is a **stack of transformations**.

```
Real-world data → Numbers → Layers → Learned representation → Prediction
```

* Input layer → receives data
* Hidden layers → learn patterns
* Output layer → produces result

---

## 🎓 Types of Learning

* **Supervised** — learn from labeled data
* **Unsupervised / Self-supervised** — learn structure
* **Transfer learning** — reuse learned features
* **Reinforcement learning** — actions + rewards

---

## 🌍 Common DL Use Cases

* Recommendation systems
* Translation (Seq2Seq)
* Speech recognition
* Image classification & detection
* Spam detection

---

# 🔥 What Is PyTorch?

**PyTorch** is a Python deep learning framework for **fast experimentation and scalable training**.

Why it’s popular:

* 🧪 Dynamic graphs (easy debugging)
* ⚡ GPU & multi-GPU support
* 📦 End-to-end ML pipeline
* 🧠 Research → production friendly

---

## 🖥️ GPU vs TPU (Quick)

* **GPU** — parallel matrix computation (`CUDA`)
* **TPU** — Google’s specialized tensor hardware

Deep learning = matrix math → parallel hardware wins.

---

# 🔢 Tensors (Core of PyTorch)

A **tensor** is a numerical container with shape.

* Scalar → `0D`
* Vector → `1D`
* Matrix → `2D`
* Tensor → `3D+`

Everything in PyTorch is a tensor.

---

## 🎲 Tensor Creation

* `torch.tensor([1,2,3])` → create tensor from data
* `torch.rand(3,4)` → random tensor
* `torch.zeros(3,4)` → tensor of zeros
* `torch.ones(2,3)` → tensor of ones

---

## 📐 Tensor Properties

* `tensor.ndim` → number of dimensions
* `tensor.shape` → tensor shape
* `tensor.dtype` → data type
* `tensor.device` → CPU or GPU
* `tensor.item()` → get Python scalar from 0D tensor

---

# 🧮 Core Tensor Operations (One-Liners)

### ➕ Math Ops

* `torch.add(A, 1)` → adds 1 to every element
* `torch.sub(A, B)` → element-wise subtraction
* `torch.mul(A, B)` → element-wise multiplication
* `torch.div(A, B)` → element-wise division

---

### 🔢 Reduction Ops

* `torch.sum(A)` → sum of all elements
* `torch.mean(A)` → average
* `torch.max(A)` → maximum value
* `torch.min(A)` → minimum value

---

### 📏 Shape Ops

* `A.reshape(2,3)` → change shape (same data)
* `A.view(2,3)` → reshape (memory-shared)
* `A.T` → transpose
* `A.squeeze()` → remove size-1 dimensions
* `A.unsqueeze(0)` → add dimension

---

### 🎯 Indexing & Selection

* `A[0]` → first row
* `A[:, 1]` → all rows, column 1
* `torch.argmax(A)` → index of max value
* `torch.argmin(A)` → index of min value

---

### 🔁 Comparison Ops

* `A == B` → element-wise comparison
* `torch.gt(A, 5)` → values greater than 5
* `torch.where(A > 0, 1, 0)` → conditional selection

---

### 🔀 Randomness

* `torch.manual_seed(42)` → reproducible randomness
* `torch.rand_like(A)` → random tensor with same shape

---

### 🧠 Gradients (Preview)

* `tensor.requires_grad_(True)` → track gradients
* `tensor.backward()` → compute gradients

(Used later for training)

---

## 🎯 Why Random Tensors Matter

Neural networks start **random** and learn by adjustment.

> Training = reducing randomness into structure.

---

## 📘 Chapter Scope

**Now**

* Tensor basics
* Shapes & operations
* Randomness & data types

**Later**

* Datasets & preprocessing
* Models & training loops
* Evaluation & saving
* Inference on real data

---

## 🧭 How to Learn Effectively

* Code along
* Break things
* Visualize confusion
* Ask questions early
* Ship imperfect work

---

## 🔗 Core Resources

* 📘 Book: [https://learnpytorch.io](https://learnpytorch.io)
* 💻 Code: [https://github.com/mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning)
* 💬 Q&A: [https://github.com/mrdbourke/pytorch-deep-learning/discussions](https://github.com/mrdbourke/pytorch-deep-learning/discussions)
* 🐞 Issues: [https://github.com/mrdbourke/pytorch-deep-learning/issues](https://github.com/mrdbourke/pytorch-deep-learning/issues)
* 🔥 Docs: [https://pytorch.org](https://pytorch.org)