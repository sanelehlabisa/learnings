# 🧠 Neural Network Classification — Core Concepts

## What is a Classification Problem?

A **classification problem** predicts a **category / class**, not a number.

> Output = *label*, not a continuous value.

This is different from **regression**, where the output is a **real number**.

---

## 📊 Regression vs Classification (Clear Contrast)

| Aspect           | Regression        | Classification     |
| ---------------- | ----------------- | ------------------ |
| Output           | Continuous number | Discrete class(es) |
| Example          | House price       | Spam vs Not spam   |
| Output shape     | `(N, 1)`          | `(N, C)` or `(N,)` |
| Final activation | None / Linear     | Sigmoid / Softmax  |
| Loss             | MSE, L1           | BCE, CrossEntropy  |

---

## 🧩 Types of Classification Problems

### 1️⃣ Binary Classification

**Two possible classes**

* Output: **0 or 1**
* Examples:

  * Disease vs No disease
  * Fraud vs Not fraud

**Model traits**

* Output neurons: `1`
* Activation: `Sigmoid`
* Loss: `Binary Cross Entropy`

---

### 2️⃣ Multi-Class Classification

**One class out of many**

* Output: **exactly one class**
* Examples:

  * Image = cat / dog / horse
  * Handwritten digit (0–9)

**Model traits**

* Output neurons: `number_of_classes`
* Activation: `Softmax`
* Loss: `CrossEntropyLoss`

---

### 3️⃣ Multi-Label Classification

**Multiple classes at once**

* Output: **multiple independent labels**
* Examples:

  * Article tags (AI, Math, Physics)
  * Image with person + car + dog

**Model traits**

* Output neurons: `number_of_labels`
* Activation: `Sigmoid` (per label)
* Loss: `BCEWithLogitsLoss`

⚠️ **Key distinction**
Multi-class = *one correct answer*
Multi-label = *many can be correct*

---

## 🧠 Classification Mental Model

```
Inputs → Linear layers → Non-linearity → Class probabilities
```

The model learns a **decision boundary** separating classes.

---

## 🔁 PyTorch Workflow (Classification Edition)

Same workflow as regression, **different choices**:

```
Data → Model → Activation → Loss → Optimizer → Train → Evaluate
```

What changes:

* Output layer
* Loss function
* Evaluation metrics

---

## 🏗️ Architecture of a Classification Neural Network

### General Structure

| Component     | Description               |
| ------------- | ------------------------- |
| Input layer   | Number of input features  |
| Hidden layers | Learn representations     |
| Output layer  | Encodes class predictions |

---

### Architecture Cheat Sheet

| Problem     | Output Units | Activation | Loss                    |
| ----------- | ------------ | ---------- | ----------------------- |
| Binary      | 1            | Sigmoid    | BCELoss / BCEWithLogits |
| Multi-class | C            | Softmax    | CrossEntropyLoss        |
| Multi-label | L            | Sigmoid    | BCEWithLogitsLoss       |

---

### Typical Hidden Layer Setup

* Layers: 1 → many
* Neurons: 10–512
* Activation: `ReLU` (default choice)

```python
nn.Linear → nn.ReLU → nn.Linear
```

---

## ⚡ Why Non-Linearity Matters

Without non-linearity:

* Model = linear classifier
* Can only draw straight decision boundaries

With non-linearity:

* Curves
* Complex regions
* Real-world patterns

Common activations:

* `ReLU` → default
* `Tanh` → bounded
* `Sigmoid` → probabilities

---

## 🎯 Loss Functions (Classification)

| Loss                | Used For                           |
| ------------------- | ---------------------------------- |
| `BCELoss`           | Binary (sigmoid output)            |
| `BCEWithLogitsLoss` | Binary / Multi-label (recommended) |
| `CrossEntropyLoss`  | Multi-class (includes softmax)     |

⚠️ **Important**
`CrossEntropyLoss` expects **raw logits**, not softmax output.

---

## 📐 Evaluation Metrics (Classification)

Loss ≠ performance.

Common metrics:

* Accuracy
* Precision
* Recall
* F1-score
* ROC-AUC

Choice depends on:

* Class imbalance
* Cost of false positives vs negatives

---

## 🧪 What This Unit Will Build Toward

You will learn to:

* Generate classification datasets
* Build classification-specific models
* Use correct activations & losses
* Train & evaluate classifiers
* Extend binary → multi-class
* Visualize decision boundaries

---

## 🧭 Where This Fits in ML Problem Space

| Problem Category | Output        | Typical Models        |
| ---------------- | ------------- | --------------------- |
| Regression       | Number        | Linear, MLP           |
| Classification   | Class         | MLP, CNN              |
| Sequence         | Sequence      | RNN, Transformer      |
| Detection        | Boxes + class | CNN-based             |
| Clustering       | Groups        | KMeans (unsupervised) |

---

## 🧠 Key Takeaways (Lock These In)

* Classification predicts **categories**, not numbers
* Binary ≠ Multi-class ≠ Multi-label
* Output layer + loss must match problem type
* Non-linearity is **mandatory** for real data
* Same PyTorch workflow, different ingredients