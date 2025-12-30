# 🔁 PyTorch Workflow

> **Goal:** Build, train, evaluate, and deploy models **reliably**, **scalably**, and **correctly**.

---

## 🧠 Big Picture (Mental Model)

```
Data → Model → Loss → Optimizer → Backprop → Update → Repeat
```

Training is just **iterative parameter updates** driven by gradients.

---

## 🧱 Canonical PyTorch Workflow

1. 📊 Prepare & load data
2. 🏗️ Build model
3. 🔁 Train (optimize parameters)
4. 🎯 Evaluate (no gradients)
5. 💾 Save / load
6. 🚀 Deploy / reuse

---

## 1️⃣ Data: Preparation & Scaling

### 🔢 Data → Tensors

Everything becomes a `torch.Tensor`.

```python
x = torch.arange(0, 10).unsqueeze(1).float()
y = 0.25 * x - 0.75
```

* `.unsqueeze(dim)` → adds feature dimension
* `.float()` → ensures numerical stability

---

### 📏 Normalization (CRITICAL)

> Bad scaling = slow or broken convergence.

```python
x = (x - x.mean()) / x.std()
```

**Why?**

* Keeps gradients stable
* Enables higher learning rates
* Faster convergence

---

### ✂️ Train / Test Split

```python
split = int(0.8 * len(x))
x_train, y_train = x[:split], y[:split]
x_test, y_test = x[split:], y[split:]
```

**Rule of thumb**

* Train → learn
* Test → generalization check
* Validation → hyperparameter tuning

---

## 2️⃣ Device-Agnostic Training ⚡

> Write once, run anywhere.

```python
device = "cuda" if torch.cuda.is_available() else "cpu"
x_train, y_train = x_train.to(device), y_train.to(device)
```

**Accelerators**

* 🖥 CPU → control + debugging
* 🎮 GPU (CUDA) → massive parallelism
* ⚡ TPU → matrix-specialized (cloud)

---

## 3️⃣ Model Definition 🏗️

### Core Rules

* Inherit from `nn.Module`
* Define parameters
* Implement `forward()`

```python
class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(1))
        self.bias = nn.Parameter(torch.randn(1))

    def forward(self, x):
        return self.weight * x + self.bias
```

**Key insight**

> `forward()` defines computation — **not training**

---

## 4️⃣ Loss Functions 🎯

> Loss = how wrong the model is.

### Common Losses

| Task                  | Loss                                 |
| --------------------- | ------------------------------------ |
| Regression            | `nn.MSELoss`, `nn.L1Loss`            |
| Binary classification | `nn.BCELoss`, `nn.BCEWithLogitsLoss` |
| Multiclass            | `nn.CrossEntropyLoss`                |

```python
loss_fn = nn.L1Loss()
```

---

## 5️⃣ Optimizers 🧭

> Optimizers update parameters using gradients.

### Popular Optimizers

| Optimizer | When to use           |
| --------- | --------------------- |
| `SGD`     | Simple, interpretable |
| `Adam`    | Default choice        |
| `AdamW`   | Better generalization |
| `RMSprop` | RNNs                  |

```python
optimizer = torch.optim.SGD(model.parameters(), lr=0.005)
```

### ⚠️ Learning Rate (You found this 👑)

> **LR controls step size of parameter updates**

* Too high → divergence
* Too low → slow learning

---

## 6️⃣ Training Loop 🔁 (Core Mechanics)

### The 5 Mandatory Steps

```python
for epoch in range(epochs):
    model.train()                     # 1️⃣ enable training mode
    y_pred = model(x_train)           # 2️⃣ forward pass
    loss = loss_fn(y_pred, y_train)   # 3️⃣ compute loss
    optimizer.zero_grad()             # 4️⃣ clear gradients
    loss.backward()                   # 5️⃣ backprop
    optimizer.step()                  # 6️⃣ update params
```

---

## 🔄 Backpropagation (What Actually Happens)

1. Forward pass computes loss
2. `loss.backward()`:

   * Builds computation graph
   * Applies chain rule
   * Computes gradients (`.grad`)
3. Optimizer updates parameters

```python
loss.backward()
model.weight.grad  # ∂loss / ∂weight
```

---

## 7️⃣ Evaluation & Inference 🚫🧮

> No gradients during evaluation.

```python
model.eval()
with torch.inference_mode():
    preds = model(x_test)
```

### Why `inference_mode()`?

* Faster
* Lower memory
* Safer than `no_grad()`

---

## 8️⃣ Metrics 📊

> Loss ≠ metric (often)

### Common Metrics

| Task           | Metrics                         |
| -------------- | ------------------------------- |
| Regression     | MAE, MSE, RMSE                  |
| Classification | Accuracy, Precision, Recall, F1 |
| Detection      | mAP                             |
| Segmentation   | IoU, Dice                       |

---

## 9️⃣ Precision & Performance ⚡

### Mixed Precision

Some parameters can safely use:

* `float16`
* `bfloat16`

Benefits:

* Faster compute
* Lower memory
* Larger batch sizes

```python
model.half()
```

(Usually handled via `torch.cuda.amp` in practice)

---

## 🔁 Batching (Scalability)

> Don’t train on everything at once.

* Use `DataLoader`
* Improves generalization
* Fits memory constraints

```python
DataLoader(dataset, batch_size=32, shuffle=True)
```

---

## 🔄 Learning Rate Schedulers 📉

> Change LR during training.

```python
scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=50, gamma=0.1)
scheduler.step()
```

Common schedulers:

* StepLR
* ReduceLROnPlateau
* CosineAnnealingLR

---

## 💾 Saving & Loading Models

### Save

```python
torch.save(model.state_dict(), "model.pth")
```

### Load

```python
model.load_state_dict(torch.load("model.pth"))
model.eval()
```

> Always save **state_dict**, not full model.

---

## 🧠 Common Failure Modes (You Hit One)

| Issue          | Cause                |
| -------------- | -------------------- |
| No convergence | LR too high          |
| Slow training  | Bad scaling          |
| Overfitting    | No regularization    |
| Bad eval       | Forgot `eval()`      |
| Memory leak    | Forgot `zero_grad()` |

---

## 🧪 Practice Exercises (Unit 3)

### 🟢 Easy

1. Implement a full training loop from memory
2. Train with `MSELoss` vs `L1Loss` and compare
3. Normalize data and observe loss curves

### 🟡 Medium

4. Add device-agnostic training
5. Experiment with `Adam` vs `SGD`
6. Plot train vs test loss

### 🔴 Hard

7. Implement mini-batch training
8. Add LR scheduler
9. Train same model with `float32` vs `float16`
10. Detect overfitting and fix it
