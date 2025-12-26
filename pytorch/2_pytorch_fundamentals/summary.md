# 🧠 Deep Learning & PyTorch Fundamentals (Condensed Notes)

## 🤔 Why Deep Learning?

Deep Learning shines when **rules become too many or too complex** to write by hand.

> If rules explode in number, humans lose — models win.

---

## 🧩 Simple Rule (Golden Principle)

> **If a simple rule-based system works, use it.**
> Deep learning is powerful, but it’s not the first tool — it’s the *last resort*.

---

## ✅ What Deep Learning Is Good At

* 🧠 Problems with **long or unknown rule sets**
* 🌍 **Changing environments** (models can adapt)
* 📊 **Huge datasets** where patterns aren’t obvious
* 👁️ Unstructured data: images, text, audio

Example:
Classifying 101 food types → impossible with rules, natural for DL.

---

## ❌ What Deep Learning Is *Not* Good At

* 🧾 When **explainability** is required
* 🧠 When a **simple traditional solution** works
* 🚫 When **errors are unacceptable**
* 📉 When **data is limited**

Rule of thumb:

> No data → no learning.

---

## ⚖️ Machine Learning vs Deep Learning

### 📊 Machine Learning (ML)

Best for **structured/tabular data**.
Usually faster to train, easier to explain.

Common models:

* Random Forest
* Gradient Boosting (XGBoost)
* Naive Bayes
* k-NN
* Support Vector Machines

---

### 🧠 Deep Learning (DL)

Best for **unstructured data**.
Learns features automatically.

Common models:

* Neural Networks
* Fully Connected Networks
* Convolutional Neural Networks (CNNs)
* Recurrent Neural Networks (RNNs)
* Transformers

---

## 🧠 What Is a Neural Network?

A neural network is a **function approximator** made of layers.

Flow:

```
Real-world data → Numbers → Layers → Learned representation → Prediction
```

Core parts:

* **Input layer**: receives data
* **Hidden layers**: learn patterns
* **Output layer**: produces usable results

The model doesn’t “understand” — it **maps numbers to numbers**.

---

## 🎓 Types of Learning

* **Supervised Learning**
  Learn from labeled data (input → output)

* **Unsupervised / Self-Supervised Learning**
  Learn structure from unlabeled data

* **Transfer Learning**
  Reuse knowledge from a pre-trained model

* **Reinforcement Learning**
  Agent interacts with environment → reward-based learning

---

## 🌍 Common Deep Learning Use Cases

* 🎯 Recommendation systems
* 🌐 Translation (Seq2Seq)
* 🗣️ Speech-to-text
* 👁️ Object detection & classification
* 📧 Spam detection

---

## 🔥 What Is PyTorch?

**PyTorch** is a Python-based deep learning framework focused on **speed, flexibility, and research**.

Why it’s loved:

* 🧪 Easy experimentation
* ⚡ GPU & multi-GPU support
* 🧠 Clean, readable code
* 📦 Full pipeline: data → model → deploy

Used by: Meta, Tesla, Microsoft, OpenAI, researchers worldwide.

---

## 🖥️ GPU vs TPU (High Level)

* **GPU**: Parallel number cruncher (via CUDA)
* **TPU**: Specialized accelerator (mainly Google)

Deep learning = lots of matrix math → parallel hardware wins.

---

## 🔢 What Is a Tensor?

A **tensor** is just **numbers with shape**.

Think:

* Scalar → single number (0D)
* Vector → list (1D)
* Matrix → table (2D)
* Tensor → stack of tables (3D+)

Tensors are the **language of PyTorch**.

---

## 🎲 Why Random Tensors Matter

Neural networks start **random**, then learn by adjustment.

> Learning = slowly turning randomness into structure.

---

## ⚪ Zeros, Ones & Data Types

* Zeros → placeholders, masking
* Ones → initialization, scaling
* Default datatype: `float32`

Precision vs speed is always a tradeoff.

---

## 📘 What This Chapter Covers

### Now

* Tensor basics
* Shapes & dimensions
* Tensor creation
* Randomness

### Later

* Data preprocessing
* Model building
* Training & evaluation
* Saving/loading models
* Making predictions on custom data

---

## 🧭 How to Approach the Course

* Code along ✍️
* Experiment freely 🧪
* Visualize confusion 👁️
* Ask questions 💬
* Do exercises 🏋️
* Share progress 🚀

---

## 🚫 How *Not* to Learn

* Don’t overthink
* Don’t self-limit
* Don’t wait to “feel ready”

Learning happens **while doing**, not before.

---

## 🔗 Core Resources

* 📘 Book: [https://learnpytorch.io](https://learnpytorch.io)
* 💻 Code & material: [https://github.com/mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning)
* 💬 Q&A: [https://github.com/mrdbourke/pytorch-deep-learning/discussions](https://github.com/mrdbourke/pytorch-deep-learning/discussions)
* 🐞 Issues: [https://github.com/mrdbourke/pytorch-deep-learning/issues](https://github.com/mrdbourke/pytorch-deep-learning/issues)
* 🔥 PyTorch docs: [https://pytorch.org](https://pytorch.org)
