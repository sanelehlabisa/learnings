# 🧠 Introduction - Deep Learning with PyTorch

## 🌐 AI vs ML vs DL

### 🤖 Artificial Intelligence (AI)

**AI** is the goal:

> Make machines perform tasks that normally require human intelligence.

Examples:

* Playing games
* Understanding language
* Making decisions

AI can be:

* Rule-based
* Statistical
* Learning-based

---

### 📊 Machine Learning (ML)

**ML** is a subset of AI.

Core idea:

> Learn patterns from data instead of hard-coding rules.

How it works:

```
Data → Features → Algorithm → Model → Predictions
```

Examples:

* Spam detection
* Credit scoring
* Demand forecasting

Popular ML algorithms:

* Linear / Logistic Regression
* Decision Trees
* Random Forest
* XGBoost
* k-NN
* SVM

Best for:

* Structured / tabular data
* Smaller datasets
* Explainability

---

### 🧠 Deep Learning (DL)

**DL** is a subset of ML.

Core idea:

> Learn features + patterns automatically using neural networks.

How it works:

```
Raw data → Neural network → Learned representation → Output
```

Examples:

* Image recognition
* Speech recognition
* Translation
* Chatbots

Best for:

* Unstructured data (images, text, audio)
* Large datasets
* Complex patterns

---

## 🧩 When to Use What

| Problem       | Best Tool |
| ------------- | --------- |
| Simple rules  | Rules     |
| Tabular data  | ML        |
| Images / text | DL        |
| Small data    | ML        |
| Massive data  | DL        |

> **Rule of thumb:**
> If rules scale → don’t use DL.

---

## 🧠 Neural Networks

A **neural network** is a **parameterized function**.

```
Input → Layers → Representation → Output
```

Components:

* **Input layer** → receives data
* **Hidden layers** → learn patterns
* **Output layer** → prediction

Learning = adjusting parameters to reduce error.

---

## 🧬 Neural Networks by Problem Type

### 👁️ Vision

* CNN (Convolutional Neural Network)
* ResNet
* EfficientNet
* Vision Transformers (ViT)

Used for:

* Image classification
* Object detection
* Segmentation

---

### 🗣️ Language & Sequences

* RNN
* LSTM / GRU
* Transformers

Used for:

* Translation
* Text generation
* Speech recognition

---

### 🔢 Structured / General

* Fully Connected (Dense) Networks
* MLPs

Used for:

* Regression
* Classification

---

## 🎓 Types of Learning (Well Defined)

### ✅ Supervised Learning

* Data is labeled
* Learn input → output mapping

Examples:

* Image classification
* Regression

Models:

* Linear models
* CNNs
* Transformers

---

### 🔍 Unsupervised Learning

* No labels
* Discover structure

Examples:

* Clustering
* Dimensionality reduction

Models:

* K-Means
* Autoencoders
* PCA

---

### 🧠 Self-Supervised Learning

* Labels generated from data itself
* Pretraining strategy

Examples:

* Masked language modeling
* Contrastive learning

Models:

* BERT
* SimCLR

---

### 🔁 Transfer Learning

* Reuse pretrained models
* Fine-tune on new task

Benefits:

* Faster training
* Less data required

---

### 🎮 Reinforcement Learning

* Agent interacts with environment
* Learns via rewards

Examples:

* Robotics
* Games

Models:

* Q-Learning
* Policy Gradient
* Deep Q-Networks

---

## 🔥 What Is PyTorch?

**PyTorch** is a Python deep learning framework.

Designed for:

* Research
* Prototyping
* Production

Key strengths:

* Dynamic graphs
* Pythonic API
* GPU acceleration
* Full ML workflow

---

## 🧱 The PyTorch Mental Model

Everything is built on:

* **Tensors**
* **Models**
* **Loss**
* **Optimization**

---

## 🔢 Tensors

A **tensor** is:

> A multi-dimensional numerical container with shape, dtype, and device.

Examples:

* Scalar → 0D
* Vector → 1D
* Matrix → 2D
* Tensor → 3D+

Tensors power:

* Data
* Parameters
* Gradients

---

## ⚡ Accelerators (Why Training Is Fast)

### 🖥️ CPU

* General purpose
* Slow for DL

### 🚀 GPU

* Massive parallelism
* Matrix multiplication
* CUDA support

### ⚡ TPU

* Specialized tensor hardware
* Optimized for DL workloads

> DL = matrix math → parallel hardware wins.

---

## 🔁 The PyTorch Workflow (End-to-End)

```
Data → Model → Loss → Optimizer → Train → Evaluate → Save → Use
```

---

## 📊 Data Splits (Generalization)

* **Training set** → learns patterns
* **Validation set** → tune hyperparameters
* **Test set** → final evaluation

Purpose:

> Measure generalization, not memorization.

---

## 🎯 Loss Functions (What Is Error?)

Loss = how wrong predictions are.

Examples:

* `MSELoss` → regression
* `CrossEntropyLoss` → classification
* `BCELoss` → binary classification

Lower loss = better fit.

---

## 🔁 Training Process (What Actually Happens)

1. Forward pass
2. Compute loss
3. Backpropagation
4. Update parameters
5. Repeat

This loop = **learning**.

---

## 🔄 Backpropagation (Core Idea)

Backpropagation:

> Efficiently computes gradients of loss w.r.t parameters.

Powered by:

* Automatic differentiation
* Computational graphs

PyTorch handles this automatically.

---

## ⚙️ Optimizers (How Models Learn)

Optimizers update parameters using gradients.

Popular ones:

* SGD
* Adam
* AdamW
* RMSprop

---

## 📉 Overfitting vs Underfitting

* **Underfitting** → model too simple
* **Overfitting** → model memorizes data

Solutions:

* More data
* Regularization
* Better architecture
* Early stopping

---

## 🧯 Regularization Techniques

* Weight decay
* Dropout
* Data augmentation
* Early stopping

Goal:

> Improve generalization.

---

## 📈 Evaluation Metrics

### Regression

* MSE
* MAE
* RMSE
* R²

### Classification

* Accuracy
* Precision
* Recall
* F1-score
* ROC-AUC

---

## 🧩 Common Layer Types

* `Linear` → dense connections
* `Conv2d` → image features
* `BatchNorm` → stabilize training
* `Dropout` → regularization
* `Embedding` → discrete inputs

---

## 🧠 Best Practices (High Level)

* Start simple
* Visualize early
* Track experiments
* Fix data before models
* Shapes matter
* Generalization > accuracy

---

## 🧭 Final Mental Models

* AI → goal
* ML → learning from data
* DL → learning representations
* Model → function
* Training → optimization
* PyTorch → structure + flexibility