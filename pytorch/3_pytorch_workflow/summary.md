# 🔁 PyTorch Workflow

## 🧠 Big Picture

A PyTorch project follows a **repeatable pipeline**:

```
Data → Model → Train → Evaluate → Save → Use
```

Machine learning is simple in theory:

1. Turn data into numbers
2. Learn patterns from those numbers

---

## 🧱 The PyTorch Workflow Steps

1. 📊 Prepare & load data
2. 🏗️ Build a model
3. 🔁 Train the model
4. 🎯 Evaluate & make predictions
5. 💾 Save & load the model
6. 🔗 Put everything together

---

## 1️⃣ Data: Preparing & Loading

### What Counts as Data?

* Tables (CSV, Excel)
* Images & videos
* Audio
* Text
* Sensor data
* Anything convertible to numbers

> ML doesn’t understand data — it understands **numbers**.

---

### Creating Toy Data (Linear Regression)

We start with **known data** to validate the workflow.

```python
X = torch.arange(0, 1, 0.02).unsqueeze(1)
y = 0.7 * X + 0.3
```

* `torch.arange()` → creates numeric range
* `.unsqueeze(1)` → adds feature dimension

---

## 📐 Train / Test Split

We split data to test **generalization**.

Typical ratios:

* 70–80% → training
* 15–20% → testing
* (optional) validation set

```python
X_train, y_train = X[:split], y[:split]
X_test, y_test = X[split:], y[split:]
```

---

## 👁️ Visualize Early

> “Visualize, visualize, visualize.”

Visualization catches bugs **before training**.

```python
plt.scatter(X_train, y_train)
plt.scatter(X_test, y_test)
```

---

## 2️⃣ Building a Model

### Mental Model

A model:

* Starts with **random parameters**
* Learns by **reducing error**
* Adjusts parameters via **gradient descent**

---

### First PyTorch Model

Every PyTorch model:

* Inherits from `nn.Module`
* Defines parameters
* Implements `forward()`

```python
class LinearRegressionModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(1))
        self.bias = nn.Parameter(torch.randn(1))

    def forward(self, x):
        return self.weight * x + self.bias
```

---

## 🧩 Core Model Components (One-Liners)

* `nn.Module` → base class for all models
* `nn.Parameter` → learnable tensor
* `forward()` → defines computation
* `model.parameters()` → returns parameters
* `model.state_dict()` → model weights

---

## 3️⃣ Making Predictions (Inference)

During inference:

* No gradients needed
* Faster & safer

```python
with torch.inference_mode():
    y_preds = model(X_test)
```

* `torch.inference_mode()` → disables gradient tracking
* Preferred over `torch.no_grad()`

---

## 🎯 Plot Predictions

Compare:

* Training data
* Test data
* Model predictions

This shows **learning progress visually**.

---

## 4️⃣ Training a Model (Conceptual)

### What Is Training?

Training = moving from:

```
random parameters → useful parameters
```

---

### Loss Function

Measures **how wrong** predictions are.

> Lower loss = better model

Example (used later):

* `nn.MSELoss()` → mean squared error

---

### Optimizer

Updates parameters to reduce loss.

Example:

* `torch.optim.SGD()` → stochastic gradient descent

---

### What Training Requires

* Training loop
* Testing loop
* Loss function
* Optimizer

(Implementation comes next lessons)

---

## 🧠 Key Mental Models

* Data → numbers → patterns
* Model = function with parameters
* Training = minimizing loss
* Inference ≠ training
* Visualization prevents silent failure

---

## 🧾 Key Functions (Quick Recall)

* `torch.arange()` → numeric range
* `tensor.unsqueeze(dim)` → add dimension
* `nn.Module` → model base class
* `nn.Parameter()` → learnable tensor
* `model.state_dict()` → model weights
* `torch.inference_mode()` → inference-only
* `plt.scatter()` → visualize data

---

## 🚧 What’s Coming Next

* Loss functions
* Optimizers
* Training loops
* Evaluation metrics
* Saving & loading models
* Full workflow integration

