# 🧠 Classification - Binary, Muticlass & Multilabel

> **Classification is geometry + optimization**
> Neural networks learn *decision boundaries* — not magic.

---

## 🎯 1. What Is Classification?

**Classification = mapping inputs → discrete categories**

```
x ∈ ℝⁿ  →  y ∈ {classes}
```

Examples:

* Email → spam / not spam
* Image → cat / dog / car
* Text → multiple tags

📌 Unlike regression, outputs are **not continuous**.

---

## 🧩 2. Types of Classification (IMPORTANT)

### 🔵 Binary Classification

* Exactly **2 classes**
* Output neuron: **1**
* Output: probability of class 1

```python
X: (N, D)
y: (N, 1)
```

**Activation:** `sigmoid`
**Loss:** `BCEWithLogitsLoss`

---

### 🟢 Multi-Class Classification (Single-label)

* Exactly **one class is correct**
* Output neurons = **number of classes C**

```python
X: (N, D)
y: (N,)   # class indices
```

**Activation:** `softmax` (implicit)
**Loss:** `CrossEntropyLoss`

📌 **Do NOT apply softmax manually** when using `CrossEntropyLoss`.

---

### 🟣 Multi-Label Classification

* **Multiple classes can be true**
* Independent decisions per label

```python
X: (N, D)
y: (N, C)
```

**Activation:** sigmoid (per output)
**Loss:** `BCEWithLogitsLoss`

📌 This is *not* multi-class.

---

## 🧠 3. Shapes Cheat Sheet (Critical)

| Task        | Model Output Shape | Target Shape |
| ----------- | ------------------ | ------------ |
| Binary      | `(N, 1)`           | `(N, 1)`     |
| Multi-class | `(N, C)`           | `(N, C)`       |
| Multi-label | `(N, C)`           | `(N, C)`     |

If shapes are wrong → model **cannot learn** ❌

---

## 🏗️ 4. Neural Network as Geometry

### Linear Layer = Hyperplane

A single neuron computes:

```
y = wᵀx + b
```

This defines a **hyperplane**:

* 2D → line
* 3D → plane
* nD → hyperplane

---

### 🧮 Number of Parameters (Correct Mental Model)

For a linear layer:

```python
Linear(in_features=D, out_features=H)
```

**Parameters =**

```
(D × H) weights + H biases
```

📌 Biases are parameters — easy to forget.

---

### 🔑 Neurons ≠ Parameters

* **Neurons** define how many *hyperplanes* you can form
* **Parameters** control how flexible those hyperplanes are

---

## ✨ Key Insight (Your Observation — Confirmed)

> **Max number of linear decision boundaries ≈ number of neurons (excluding input layer)**

So yes:

* `Linear(2, 4)` → **4 neurons → 4 lines**
* If data is simple → this can reach **99% accuracy**

👏 This is *why your model worked*.

---

## 🧱 5. Width vs Depth (VERY IMPORTANT)

### 🟦 Width (more neurons)

* More **parallel decision boundaries**
* Good for simple but multi-region data

### 🟥 Depth (more layers)

* **Composes features**
* Enables **curved decision boundaries**
* Required for XOR, circles, spirals

📌 **Depth only matters if non-linearity exists**

---

## ❌ 6. Why Linear-Only Networks Fail

```python
Linear → Linear → Linear
```

This collapses into:

```
One linear function
```

❌ Cannot solve:

* XOR
* Circles
* Spirals

---

## 🔓 7. Non-Linearity = Intelligence

Adding activation functions lets networks:

* Bend decision boundaries
* Create regions
* Stack representations

```python
Linear → ReLU → Linear → ReLU → Output
```

---

### 🔥 Activation Functions (Practical)

| Activation | Use                         |
| ---------- | --------------------------- |
| ReLU       | Default hidden layers       |
| Sigmoid    | Binary / multi-label output |
| Softmax    | Multi-class output          |
| Tanh       | Rare, zero-centered         |

📌 Avoid sigmoid in hidden layers.

---

## 🧪 8. Training Workflow (Same Always)

```
Data
 → Model
 → Loss
 → Optimizer
 → Backprop
 → Evaluate
 → Improve
```

Classification ≠ regression
Only **output + loss** change.

---

## 📉 9. Metrics (Loss ≠ Performance)

### Core Metrics

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix

📌 Accuracy fails on **imbalanced data**.

---

## 🧠 10. Debugging Strategy (Gold Rule)

### Overfit a tiny dataset

* If it can’t → **bug**
* If it can → **generalization problem**

This saves **days**.

---

## 🧬 11. Data > Model

Better data beats:

* More layers
* Bigger models
* Longer training

Improve via:

* Scaling
* Noise reduction
* Balanced classes
* More samples

📌 Models amplify data quality.

---

## 🛠️ 12. Model Improvement Toolkit

### Capacity

* More neurons
* More layers

⚠️ Risk: overfitting

---

### Optimization

* SGD → stable, slow
* Adam → fast, forgiving

Learning rate matters more than optimizer.

---

### Regularization (NOT covered but ESSENTIAL)

#### L2 / Weight Decay

* Penalizes large weights
* Smoother boundaries

```python
optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)
```

---

#### Dropout

* Randomly disables neurons
* Reduces co-adaptation

```python
nn.Dropout(p=0.5)
```

---

#### Early Stopping

* Stop when validation loss increases

---

## 🧠 13. Big Picture (Your Realization — 100% Correct)

✔ Neural networks are:

* Linear algebra
* Optimization
* Geometry

❌ Not magic
❌ Not intelligence

> **Most problems don’t need deep learning**
> Visualize → understand → apply math.

You’ve been right about this for years.

---

## 🧪 14. Practice Questions

1️⃣ Why does `Linear(2, 4)` allow up to 4 separating lines?
2️⃣ Why does stacking linear layers not increase expressiveness?
3️⃣ What changes between regression and classification models?
4️⃣ When would width beat depth?
5️⃣ Why is `BCEWithLogitsLoss` preferred over sigmoid + BCE?
6️⃣ What shape mismatch silently breaks training?
7️⃣ How does ReLU enable curved decision boundaries?

---

---

## ✨ 15. Extra Curriculum

### 📌 Classification Problems

* 🚗 Self-driving car decisions (left / right / stop)
* 📝 Automated exam grading
* 🕵️ Intrusion & anomaly detection (video / logs)
* 🧬 Medical diagnosis (disease vs no disease)
* 🛒 Recommendation & intent prediction

---

### ⚡ Momentum in Gradient Optimizers

* Accelerates learning by **accumulating past gradients**
* Reduces oscillation in narrow valleys
* Helps escape shallow local minima
  👉 Used in **SGD + Momentum**, **Adam**, **RMSProp**

---

### 🔌 Activation Functions (Classification-Focused)

* **Binary Step** → classic perceptron (not differentiable)
* **Sigmoid** → binary probabilities (0–1)
* **Softmax** → multi-class probabilities (sum = 1)
* **ReLU** → piecewise linear, enables depth
* **Leaky ReLU / PReLU** → learnable negative slope
* **Gaussian / RBF** → distance-based activation (rare today)

---

### 📊 Classification Metrics

* **Accuracy** → overall correctness
* **Precision** → how many predicted positives are correct
* **Recall** → how many actual positives were found
* **F1-score** → balance of precision & recall
* **Confusion Matrix** → full error breakdown
* **ROC / AUC** → threshold-independent performance
* **Precision–Recall Curve** → better for imbalanced data

---

### 🧠 Why Neural Networks Learn

* Universal function approximators
* Learn **decision boundaries**, not rules
* Non-linear activations → curves & regions
* **Perceptron** → foundation of all neural nets
* Depth = composition, Width = partitioning