# 🔁 Workflow — Data, Model & Experiments

> **Goal:** Build models that **learn**, **generalize**, and **scale**.

---

## 🧠 The Core Idea

```
Data → Model → Loss → Optimizer → Gradients → Update → Repeat
```

Everything in PyTorch exists to support **this loop**.

---

## 🧱 Canonical Workflow (Never Changes)

1. 📊 Prepare & load data
2. 🏗️ Define model
3. 🎯 Choose loss
4. 🧭 Choose optimizer
5. 🔁 Train (with gradients)
6. 🚫 Evaluate (no gradients)
7. 💾 Save / load
8. 🚀 Deploy / reuse

---

## 1️⃣ Data: Dataset, Dataloader & Scaling

### 🔢 Data → Tensors

All models consume **tensors**, not raw data.

```python
x = torch.arange(0, 1, 0.01).unsqueeze(1)
y = 0.3 * x + 0.9
```

* `.unsqueeze(1)` → adds feature dimension
* Shape matters more than values early on

---

### 📦 Dataset vs DataLoader

**Dataset** → how to get one sample
**DataLoader** → how to batch & shuffle

```python
from torch.utils.data import DataLoader, TensorDataset

dataset = TensorDataset(x, y)
loader = DataLoader(dataset, batch_size=32, shuffle=True)
```

Why batching matters:

* Fits memory
* Smoother gradients
* Better generalization

---

### 📏 Normalization

```python
x = (x - x.mean()) / x.std()
```

Why this beats `x /= x.max()`:

* Centers data around **0**
* Standard deviation = **scale awareness**
* Works across datasets
* Matches weight initialization assumptions

> Models struggle with big numbers because **gradients explode or vanish**.

Yes — most initial weights live near **[-1, 1]**, so inputs should too.

---

## 2️⃣ Device-Agnostic Training ⚡

> Write once, run anywhere.

```python
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
x, y = x.to(device), y.to(device)
```

### Accelerators

| Device | Strength                    |
| ------ | --------------------------- |
| CPU    | Control, debugging          |
| GPU    | Massive parallel tensor ops |
| TPU    | Specialized matrix math     |

---

## 3️⃣ Model Definition 🏗️

### Golden Rules

* Inherit from `nn.Module`
* Parameters = `nn.Parameter` or `nn.*` layers
* Logic lives in `forward()`

---

### Linear Layer (What You Were Questioning)

Mathematically:

```
y = xWᵀ + b
```

Shapes:

* `x`: (batch, in_features)
* `W`: (out_features, in_features)
* `b`: (out_features)

```python
class Linear(nn.Module):
    def __init__(self, in_features, out_features):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(out_features, in_features))
        self.bias = nn.Parameter(torch.randn(out_features))

    def forward(self, x):
        return x @ self.weight.T + self.bias
```

This is **exactly what `nn.Linear` does**.

---

### Common `nn` Layers & When to Use Them

| Layer                | Use Case           |
| -------------------- | ------------------ |
| `nn.Linear`          | Tabular, MLPs      |
| `nn.Conv2d`          | Images             |
| `nn.LSTM` / `nn.GRU` | Sequences          |
| `nn.Embedding`       | Text               |
| `nn.BatchNorm*`      | Stabilize training |
| `nn.Dropout`         | Regularization     |

---

## 4️⃣ Loss Functions 🎯

> Loss = signal to guide learning.

### Common Choices

| Task       | Loss                |
| ---------- | ------------------- |
| Regression | `MSELoss`, `L1Loss` |
| Binary     | `BCEWithLogitsLoss` |
| Multiclass | `CrossEntropyLoss`  |

```python
loss_fn = nn.L1Loss()
```

Loss ≠ metric. Loss is **for optimization**, metrics are **for reporting**.

---

## 5️⃣ Optimizers 🧭

> Optimizers decide **how parameters move**.

| Optimizer | When                  |
| --------- | --------------------- |
| SGD       | Simple, interpretable |
| Adam      | Default choice        |
| AdamW     | Better generalization |
| RMSprop   | RNNs                  |

```python
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
```

### Learning Rate

* Too high → divergence
* Too low → slow learning

---

## 6️⃣ Training Loop 🔁 (Mandatory Order)

```python
for epoch in range(epochs):
    model.train()
    preds = model(x_train)
    loss = loss_fn(preds, y_train)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
```

### Why This Order Matters

* `zero_grad()` → avoids gradient accumulation
* `backward()` → computes gradients
* `step()` → updates parameters

---

## 🔄 Backpropagation

Backpropagation:

* Applies **chain rule**
* Computes ∂loss/∂parameter
* Stores result in `.grad`

```python
loss.backward()
model.weight.grad
```

---

## 7️⃣ Evaluation & Inference 🧮

> Evaluation ≠ Training

```python
model.eval()
with torch.inference_mode():
    preds = model(x_test)
```

Why:

* Disables dropout
* Freezes batch norm
* Stops gradient tracking
* Faster + safer

---

## 8️⃣ Metrics 📊

| Task           | Metrics      |
| -------------- | ------------ |
| Regression     | MAE, RMSE    |
| Classification | Accuracy, F1 |
| Detection      | mAP          |
| Segmentation   | IoU          |

Metrics answer: **“Is the model useful?”**

---

## 9️⃣ Precision, Speed & Memory ⚡

### Mixed Precision

Some params can safely use:

* `float16`
* `bfloat16`

Benefits:

* Faster training
* Lower memory
* Bigger batches

```python
model.half()  # conceptual
```

(In practice: `torch.cuda.amp`)

---

## 🔄 Learning Rate Schedulers

> LR should change as learning progresses.

```python
scheduler = torch.optim.lr_scheduler.StepLR(
    optimizer, step_size=50, gamma=0.1
)
```

Popular schedulers:

* StepLR
* ReduceLROnPlateau
* CosineAnnealingLR

---

## 💾 Saving & Loading Models

```python
torch.save(model.state_dict(), "model.pth")
model.load_state_dict(torch.load("model.pth"))
model.eval()
```

Always save **weights**, not whole objects.

---

## 🧠 Common Failure Modes (Reality)

| Issue          | Cause                |
| -------------- | -------------------- |
| No convergence | LR too high          |
| Slow learning  | Bad scaling          |
| Overfitting    | No regularization    |
| Bad eval       | Forgot `eval()`      |
| Memory leak    | Forgot `zero_grad()` |

---

## 🧪 Practice Questions (Workflow Mastery)

### 🟢 Easy

1. Write training loop from memory
2. Train with `L1Loss` vs `MSELoss`
3. Normalize vs non-normalized data

### 🟡 Medium

4. Add DataLoader batching
5. Compare Adam vs SGD
6. Plot train vs val loss

### 🔴 Hard

7. Add LR scheduler
8. Train with mixed precision
9. Detect overfitting
10. Fix it with regularization

## 📚 Extra-Curriculum

### 🔁 PyTorch Optimization Loop

**Mental model:** minimize loss by updating parameters iteratively.

```
forward → loss → zero_grad → backward → step
```

* `loss.backward()` → computes gradients via chain rule
* `optimizer.step()` → updates parameters using gradients + LR
* This loop **is learning** 🔁

---

### 🧠 What is `torch.nn` really?

A **toolbox for building differentiable functions**.

* `nn.Module` → container for parameters + computation
* `nn.Parameter` → tensor tracked by autograd
* `nn.Linear`, `nn.Conv*`, `nn.BatchNorm*` → predefined parametric functions
  👉 `torch.nn` = **math with gradients** 🧮

---

### 💾 Saving & Loading Models

**Best practice:** save weights, not code.

* `state_dict()` → parameter snapshot
* `torch.save()` / `load_state_dict()` → persistence
  Why: portable, version-safe, reproducible 📦

---

### 📉 Gradient Descent: How Networks Learn

**Core idea:** move parameters opposite the gradient.
[
\theta \leftarrow \theta - \eta \nabla_\theta L
]

* Gradient = direction of steepest increase
* Learning rate (`η`) = step size
  Too big → diverge ❌ | Too small → slow 🐌

---

### 🔄 Backpropagation

**Just chain rule in code.**

* Autograd builds a computation graph
* `.backward()` walks it backward
* Gradients stored in `.grad`
  No magic. Pure calculus + bookkeeping 📐