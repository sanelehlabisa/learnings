# 🧠 Introduction — AI, ML & Deep Learning

---

## 🌐 The Big Picture

**Artificial Intelligence (AI)**
➡️ The **goal**: make machines act intelligently
Examples: reasoning, decision-making, perception 🤖

**Machine Learning (ML)**
➡️ A **subset of AI**
➡️ Learns patterns from data instead of rules
Best for: structured/tabular data, smaller datasets, interpretability 📊

**Deep Learning (DL)**
➡️ A **subset of ML**
➡️ Uses neural networks to learn **representations + patterns**
Best for: images, text, audio, complex/high-dimensional data 🧠

> **Rule of thumb**
> Rules → AI
> Tabular/small data → ML
> Unstructured/complex data → DL

---

## 🧩 Problem Types (Core Tasks)

### 📈 Regression

Predict **continuous values**

* Examples: house prices, temperature
* Output shape: `(N, 1)` or `(N,)`

---

### 🏷️ Classification

Predict **categories**

**Binary classification**

* 2 classes (yes/no)
* Output: `(N, 1)`
* Loss: Binary Cross Entropy

**Multiclass classification**

* 1 class out of many
* Output: `(N, C)`
* Loss: Cross Entropy

**Multilabel classification**

* Multiple classes at once
* Output: `(N, C)`
* Loss: BCE with logits

---

### 🧠 Other Common Tasks

* **Clustering** → grouping without labels
* **Dimensionality reduction** → compress features
* **Anomaly detection** → find outliers
* **Sequence modeling** → time, text, audio

---

## 🎓 Learning Paradigms

### ✅ Supervised Learning

* Labeled data
* Regression & classification

### 🔍 Unsupervised Learning

* No labels
* Clustering, embeddings

### 🧠 Self-Supervised Learning

* Labels generated from data
* Pretraining large models

### 🔁 Transfer Learning

* Reuse pretrained models
* Faster + less data

### 🎮 Reinforcement Learning

* Learn via rewards
* Games, robotics

---

## 🧠 Neural Networks (High Level)

A neural network is a **parameterized function**:

```
Inputs → Layers → Representation → Outputs
```

Components:

* **Weights** → define lines/planes
* **Biases** → shift decision boundaries
* **Activations** → introduce non-linearity ⚡

Learning = adjusting parameters to reduce loss.

---

## 📦 Why Deep Learning Works

* Learns **features automatically**
* Reduces complex, high-dimensional data into separable representations
* Depth → curves & composition
* Width → more partitions (lines / regions)

> DL ≈ progressive **representation learning**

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

---

## 📊 Data Splits (Always!)

* **Train** → learn
* **Validation** → tune
* **Test** → final evaluation

Goal: **generalization**, not memorization 🎯

---

## 📉 Loss & Optimization (Preview)

* Loss = how wrong predictions are
* Backpropagation computes gradients
* Optimizers update parameters

Common optimizers:

* SGD
* Adam / AdamW

---

## ⚠️ Overfitting vs Underfitting

* **Underfitting** → model too simple
* **Overfitting** → model memorizes data

Fix with:

* Better architecture
* Regularization
* More data
* Early stopping

---

## 🧠 Final Mental Model

* AI → vision
* ML → pattern learning
* DL → representation learning
* Model → function
* Training → optimization
* PyTorch → flexible toolchain

> **Not magic ✨ — just math, data, and optimization.**