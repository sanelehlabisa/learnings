# 🧠 PyTorch Classification

## 🎯 What Is Classification?

**Classification = predicting categories**, not numbers.

> Input → **class label(s)**

This contrasts with **regression**, where outputs are continuous values.

---

## 🧩 Core Classification Problem Types

### 🔵 Binary Classification

* **2 classes**
* Output: *yes / no*, *0 / 1*
* Examples:

  * Disease vs healthy
  * Spam vs not spam

📌 Output neuron: **1**

---

### 🟢 Multi-Class Classification

* **Exactly one class out of many**
* Examples:

  * Digit recognition (0–9)
  * Image = cat / dog / car

📌 Output neurons: **number of classes**

---

### 🟣 Multi-Label Classification

* **Multiple classes can be true at once**
* Examples:

  * Article tags
  * Music genres
  * Image attributes

📌 Output neurons: **number of labels**

---

## 🧠 Classification vs Regression (Mental Model)

| Aspect       | Regression | Classification    |
| ------------ | ---------- | ----------------- |
| Output       | Continuous | Discrete          |
| Loss         | MSE / MAE  | Cross-entropy     |
| Output layer | Linear     | Sigmoid / Softmax |
| Metric       | RMSE       | Accuracy / F1     |

---

## 🏗️ Architecture of a Classification Neural Network

### Generic Structure

```
Input → Hidden Layers → Output
```

What changes is the **output layer + loss**, not the workflow.

---

### 🔧 Architecture Cheat Sheet

| Component         | Binary              | Multi-Class  |
| ----------------- | ------------------- | ------------ |
| Input             | #features           | #features    |
| Hidden layers     | ReLU                | ReLU         |
| Output neurons    | 1                   | #classes     |
| Output activation | Sigmoid             | Softmax      |
| Loss              | BCE / BCEWithLogits | CrossEntropy |
| Optimizer         | SGD / Adam          | Same         |

📌 **Hidden layers are identical** — only the *output logic changes*.

---

## ⚡ Output Activations (Critical)

### Sigmoid

* Maps → (0, 1)
* Interpretable as probability
* Binary & multi-label only

---

### Softmax

* Outputs sum to 1
* Mutual exclusivity
* Multi-class only

📌 **Never manually apply softmax when using `CrossEntropyLoss`**

---

## 🎯 Loss Functions (Classification)

### Binary

* `BCEWithLogitsLoss`
* Combines sigmoid + BCE (numerically stable)

---

### Multi-Class

* `CrossEntropyLoss`
* Expects:

  * Raw logits
  * Class indices (not one-hot)

---

### Multi-Label

* `BCEWithLogitsLoss`
* Independent sigmoid per label

---

## 📐 Metrics (Classification ≠ Regression)

Loss ≠ performance.

Common metrics:

* Accuracy
* Precision / Recall
* F1 score
* Confusion matrix

📌 Always evaluate **beyond loss**

---

## 🔄 The PyTorch Workflow (Classification)

```
Data → Model → Loss → Optimizer → Train → Evaluate → Improve
```

Same workflow as regression — **different math at the end**.

---

## 🧪 Why Linear Models Fail at Classification

A stack of linear layers without activation:

```
Linear → Linear → Linear
```

= still **linear** ❌

Can only learn:

* Straight lines
* Flat decision boundaries

---

## 🔑 Non-Linearity: The Breakthrough

Adding activations enables:

* Curved boundaries
* Complex regions
* Real decision surfaces

```
Linear → ReLU → Linear → ReLU → Output
```

📌 **Depth only matters with non-linearity**

---

## ⚡ Common Activations (Practical)

### ReLU (default)

* Fast
* Sparse
* Stable
* Use everywhere unless proven otherwise

---

### Sigmoid

* Output only (binary / multi-label)
* Avoid in hidden layers

---

### Tanh

* Zero-centered
* Rare but valid

---

## 🌀 Solving Non-Linear Data

Examples:

* Circles
* XOR
* Spirals

Solution:

* Add hidden layers
* Add non-linear activations

📌 Non-linear data **requires non-linear models**

---

## 🛠️ Improving a Classification Model (Systematic)

### 1️⃣ Increase Capacity

* More layers
* More neurons

Risk: overfitting ⚠️

---

### 2️⃣ Train Longer

* If loss still decreasing → continue
* If flat → capacity or LR issue

---

### 3️⃣ Tune Learning Rate

* Too high → unstable
* Too low → slow

Rule:

* SGD → lower LR
* Adam → higher LR

---

### 4️⃣ Regularization (Generalization)

#### L2 (Weight Decay)

* Penalizes large weights
* Encourages smoother decision boundaries

---

#### Dropout

* Random neuron deactivation
* Prevents co-adaptation
* Acts like ensemble learning

---

#### Early Stopping

* Stop when validation loss worsens

---

## 🧪 Debugging Strategy (Gold Standard)

**Overfit a tiny dataset**:

* If it can’t → bug exists
* If it can → problem is generalization

---

## 📊 Data Matters More Than Models

Improve data via:

* Normalization / standardization
* Better labels
* More samples
* Less noise

📌 Models amplify data quality.

---

## 🧠 Key Mental Models (Lock These In)

* Classification ≠ regression
* Output layer defines the task
* Loss + activation must match
* Non-linearity enables intelligence
* Regularization controls freedom
* Experimentation beats guessing
* Workflow stays constant across problems

---

## 🚧 What’s Next (Coming Soon)

* Decision boundaries visualization
* Multi-class end-to-end workflow
* Evaluation metrics in practice
* Model comparison strategies