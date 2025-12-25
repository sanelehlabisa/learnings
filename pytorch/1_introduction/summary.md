# 🧠 AI, ML & DL — Big Picture

## 🤖 Artificial Intelligence (AI)

**AI** is the broad goal:

> Making machines perform tasks that normally require human intelligence.

Examples: reasoning, perception, decision-making, language understanding.

---

## 📊 Machine Learning (ML)

**ML** is a subset of AI where systems **learn patterns from data instead of hard-coded rules**.

Core idea:

* Data → numbers
* Algorithms → discover patterns
* Models → improve with experience

Example:
Spam filter learns from labeled emails instead of rule lists.

---

## 🧠 Deep Learning (DL)

**DL** is a subset of ML using **multi-layer neural networks**.

Why it matters:

* Excels at **unstructured data** (images, text, audio)
* Scales with more data + compute (GPUs)
* Learns features automatically (less manual feature engineering)

Example:
Image pixels → edges → shapes → objects.

---

## 🔁 Programming vs Learning

**Traditional Programming**

```
Input + Rules → Output
```

**Machine Learning**

```
Input + Output → Rules (learned by model)
```

This inversion is the core mental shift.

---

# 🔥 What is PyTorch?

**PyTorch** is an open-source **deep learning framework** built on Python.

Why it’s popular:

* 🧠 Dynamic computation graphs (easy debugging)
* ⚡ GPU / CUDA acceleration
* 🧪 Research-friendly, production-ready
* 📖 Pythonic & readable

Used for:

* Model building
* Training loops
* Automatic differentiation
* Deployment pipelines

---

## 🏭 Where PyTorch is Used

* 🚗 Autonomous driving (computer vision)
* 📸 Image & video processing
* 🗣️ NLP & speech systems
* 🧪 Academic research
* 🏢 Industry ML pipelines

---

# 🧰 Deep Learning Ecosystem (Quick View)

## 🧪 Other DL Frameworks

* **TensorFlow / Keras** — production & deployment heavy
* **JAX** — high-performance research
* **MXNet** — legacy / niche
* **ONNX** — model interchange format

---

## 🗣️ Common Languages

* **Python** — dominant for DL
* **C++** — performance & deployment
* **CUDA** — GPU kernels

---

# 🧠 Popular Deep Learning Models (Tip of the Iceberg)

### 👁️ Computer Vision

* CNNs
* ResNet
* EfficientNet
* Vision Transformers (ViT)

### 🗣️ NLP

* RNN / LSTM / GRU
* Transformers
* BERT
* GPT-style models

### 🔊 Audio / Time Series

* RNNs
* 1D CNNs
* Transformers

---

# 📚 Course Focus (PyTorch Deep Learning)

## What You’ll Learn

* 🔢 Tensors & autograd
* 🔄 End-to-end ML workflows
* 🧠 Neural networks from scratch
* 👁️ Computer vision with PyTorch
* 🧪 Training, evaluation & experiments
* 📦 Custom datasets & DataLoaders
* 🚀 Transfer learning & deployment concepts

---

## 🧑‍💻 Main Project

**🍔 FoodVision**
Build an image classifier to recognize food categories using deep learning.

---

## 👨‍🏫 Instructor

**Daniel Bourke** — Machine Learning Engineer
Focus: **practical ML, clean workflows, real-world intuition**.

---

# 🌍 Official Learning Resources

* 📘 **Course Book:**
  [https://www.learnpytorch.io/](https://www.learnpytorch.io/)

* 💻 **Code, Slides & Projects:**
  [https://github.com/mrdbourke/pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning)

* 💬 **Questions & Discussions:**
  [https://github.com/mrdbourke/pytorch-deep-learning/discussions](https://github.com/mrdbourke/pytorch-deep-learning/discussions)

* 🐞 **Issues / Bugs:**
  [https://github.com/mrdbourke/pytorch-deep-learning/issues](https://github.com/mrdbourke/pytorch-deep-learning/issues)

* 💬 **Community Support (Discord):**
  Course Discord (accountability + Q&A)

---

# 🧠 Mental Models

* **AI ⊃ ML ⊃ DL**
* Models learn **functions**, not facts
* Data quality > model complexity
* DL = feature learning at scale
* PyTorch = experiment fast, debug easily

---

# 🧾 Key Terms

* **Tensor** — multi-dimensional array
* **Model** — function with learnable parameters
* **Training** — optimizing parameters via data
* **Inference** — using a trained model
* **Backpropagation** — gradient computation
* **GPU** — parallel compute for tensors
* **Dataset / DataLoader** — data pipelines