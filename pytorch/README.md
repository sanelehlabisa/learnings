# Deep Learning with PyTorch

> **Philosophy:** Frameworks change. Fundamentals don't. This guide teaches you the *thinking* behind deep learning, with PyTorch as the vehicle. If you understand shapes, data flow, and the training loop, you can work with any framework.

---

## Table of Contents

1. [The AI → ML → DL Hierarchy](#1-the-ai--ml--dl-hierarchy)
2. [Types of Learning](#2-types-of-learning)
3. [Data — The Foundation of Everything](#3-data--the-foundation-of-everything)
4. [Problem Types & Output Shapes](#4-problem-types--output-shapes)
5. [PyTorch Core — Tensors](#5-pytorch-core--tensors)
6. [The Universal Training Loop](#6-the-universal-training-loop)
7. [Building Neural Networks](#7-building-neural-networks)
8. [Loss Functions](#8-loss-functions)
9. [Optimizers](#9-optimizers)
10. [Activation Functions](#10-activation-functions)
11. [All Major Layer Types](#11-all-major-layer-types)
12. [Model Families — When to Use What](#12-model-families--when-to-use-what)
13. [Domain Libraries](#13-domain-libraries)
14. [Transfer Learning](#14-transfer-learning)
15. [Custom Datasets & DataLoaders](#15-custom-datasets--dataloaders)
16. [Experiment Tracking & Reproducibility](#16-experiment-tracking--reproducibility)
17. [Model Deployment](#17-model-deployment)
18. [Reinforcement Learning (Conceptual)](#18-reinforcement-learning-conceptual)
19. [Shape Legend & Quick Reference](#19-shape-legend--quick-reference)

---

## 1. The AI → ML → DL Hierarchy

```
Artificial Intelligence (AI)
└── Machine Learning (ML)
    └── Deep Learning (DL)
```

| Layer | Goal | Key Idea |
|---|---|---|
| **AI** | Make machines act intelligently | Rule-based, search, planning, ML |
| **ML** | Learn patterns from data | Hand-crafted features + algorithms |
| **DL** | Learn features *automatically* | Neural networks + big data + compute |

**The core insight of deep learning:** you don't engineer features by hand. You let the network discover them from raw data. This is why the same architectures can work on images, text, audio, and graphs with minimal changes.

---

## 2. Types of Learning

### 2.1 Supervised Learning 🏷️

You have labelled pairs `(X, y)`. The model learns to map inputs to outputs.

```
Input X ──► Model ──► Prediction ŷ ──► Loss(ŷ, y) ──► Update weights
```

**Examples:** image classification, house price prediction, spam detection.

**Models:** MLP, CNN, RNN, Transformer, XGBoost (shallow).

---

### 2.2 Unsupervised Learning 🧩

No labels. The model finds structure in the data itself.

**Tasks:**
- Clustering (K-Means, DBSCAN, Gaussian Mixture Models)
- Dimensionality reduction (PCA, t-SNE, UMAP)
- Density estimation
- Anomaly detection

**Deep learning variants:** Autoencoders, VAEs, GANs.

```python
# Autoencoder: compress then reconstruct
class Autoencoder(nn.Module):
    def __init__(self, input_dim, latent_dim):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 128), nn.ReLU(),
            nn.Linear(128, latent_dim)
        )
        self.decoder = nn.Sequential(
            nn.Linear(latent_dim, 128), nn.ReLU(),
            nn.Linear(128, input_dim)
        )
    def forward(self, x):
        z = self.encoder(x)       # (B, latent_dim)
        return self.decoder(z)    # (B, input_dim)
```

---

### 2.3 Self-Supervised Learning 🔁

Labels are generated *from the data itself*. No human annotation needed. This is how GPT and BERT are pre-trained.

**Examples:**
- Predict the next word given previous words (GPT / causal LM)
- Predict masked words (BERT / masked LM)
- Predict if two image patches are from the same image (SimCLR)

**Why it matters:** self-supervised pre-training on huge unlabelled datasets, then fine-tune on small labelled datasets → best of both worlds.

---

### 2.4 Semi-Supervised Learning

Small labelled set + large unlabelled set. Common in the real world where labelling is expensive.

**Approaches:**
- **Pseudo-labelling:** train on labelled data, predict labels for unlabelled, retrain.
- **Consistency regularisation:** apply data augmentation; enforce the model gives the same prediction for perturbed inputs.
- **Label propagation:** propagate labels through a graph of similar samples.

---

### 2.5 Reinforcement Learning 🎮

An **agent** interacts with an **environment**, receives **rewards**, and learns a **policy** to maximise cumulative reward. No dataset — experience is generated online.

```
Agent ──► Action ──► Environment ──► State + Reward ──► Agent (repeat)
```

**Key concepts:**
| Term | Meaning |
|---|---|
| State `s` | Current situation |
| Action `a` | What the agent does |
| Reward `r` | Feedback signal (+/-) |
| Policy `π(a|s)` | Probability of action given state |
| Value function `V(s)` | Expected future reward from state |
| Q-function `Q(s,a)` | Expected future reward from state+action |

**Algorithms:**
- **Q-Learning / DQN** — learn Q-values with a neural network (DeepMind's Atari).
- **Policy Gradient (REINFORCE)** — directly optimise the policy.
- **PPO / A3C** — actor-critic methods, widely used in practice (ChatGPT's RLHF).
- **AlphaGo / AlphaZero** — Monte Carlo Tree Search + RL.

**PyTorch is used** to implement the neural networks inside RL agents (the policy network and/or value network). The training loop differs — no static dataset.

---

## 3. Data — The Foundation of Everything

### 3.1 Data Modalities

| Type | Shape | Examples |
|---|---|---|
| Tabular | `(B, F)` | CSV, sensor readings, medical records |
| Image | `(B, C, H, W)` | Photos, X-rays, satellite imagery |
| Video | `(B, C, T, H, W)` | YouTube, CCTV, medical scans |
| Text / Sequence | `(B, T)` | NLP, DNA sequences |
| Audio | `(B, T)` or `(B, F, T)` spectrogram | Speech, music, ECG |
| Graph | nodes `(N, F)`, edges `(E, F)` | Social networks, molecules |
| Point Cloud | `(B, N, 3)` | LiDAR, 3D scans |
| Multimodal | Mixed | Image + text (CLIP), video + audio |

> **B** = batch, **C** = channels, **H/W** = height/width, **T** = time/sequence, **F** = features, **N** = nodes/points, **E** = edges.

---

### 3.2 Splitting Data

The golden rule: **never let the model see test data during training**.

```
All Data
├── Training set     (~70-80%) — model learns from this
├── Validation set   (~10-15%) — tune hyperparameters, early stopping
└── Test set         (~10-15%) — final unbiased evaluation (touch once!)
```

```python
from sklearn.model_selection import train_test_split

X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42)
X_val, X_test, y_val, y_test     = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

# In PyTorch — simple index split:
train_split = int(0.8 * len(X))
X_train, X_test = X[:train_split], X[train_split:]
```

**Special cases:**
- **Time series:** never shuffle. Split by time (past → future).
- **Imbalanced classes:** use stratified splitting to maintain class ratios.
- **K-Fold cross-validation:** when data is scarce, rotate which fold is the test set.

---

### 3.3 Data Quality Checklist

Before training anything, ask:

1. **Missing values** — impute or drop? (`df.isnull().sum()`)
2. **Outliers** — clip, remove, or log-transform?
3. **Class imbalance** — oversample minority, undersample majority, or use weighted loss?
4. **Leakage** — does any feature leak the target? (e.g. "approved_at" when predicting approval)
5. **Distribution shift** — is train distribution similar to production distribution?
6. **Scale** — normalise/standardise numerical features.
7. **Duplicates** — remove identical rows.

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df.shape)
print(df.isnull().sum())
print(df.describe())
print(df.dtypes)
print(df.duplicated().sum())
```

---

### 3.4 Normalisation vs Standardisation

| Technique | Formula | When |
|---|---|---|
| Min-Max Normalisation | `(x - min) / (max - min)` → [0,1] | Bounded inputs, images |
| Standardisation (Z-score) | `(x - μ) / σ` → ~N(0,1) | Tabular data, most cases |
| Log transform | `log(x + 1)` | Skewed distributions |

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)  # fit on train only!
X_test_scaled  = scaler.transform(X_test)        # transform test with same params
```

> ⚠️ **Critical:** always fit the scaler on training data only. Fitting on test data is leakage.

---

## 4. Problem Types & Output Shapes

### 4.1 Regression 📈

Predict a **continuous** value.

| | Shape |
|---|---|
| Input | `(B, F)` |
| Output | `(B, 1)` or `(B,)` |
| Loss | `MSELoss`, `L1Loss`, `HuberLoss` |
| Activation | **None** (raw logit) |

```python
# Output layer for regression
nn.Linear(hidden_dim, 1)  # single continuous value
```

**Example output:** house price = `350_000.0`

---

### 4.2 Binary Classification 🔀

Predict one of **two** classes.

| | Shape |
|---|---|
| Input | `(B, F)` |
| Output | `(B, 1)` — raw logit |
| Loss | `BCEWithLogitsLoss` (applies sigmoid internally) |
| Probability | `torch.sigmoid(logit)` |

```python
nn.Linear(hidden_dim, 1)  # output: raw logit
# probability = sigmoid(logit)
# predicted class = (prob > 0.5).long()
```

---

### 4.3 Multiclass Classification 🏷️

Predict one of **N** classes.

| | Shape |
|---|---|
| Input | `(B, F)` |
| Output | `(B, C)` — raw logits per class |
| Target | `(B,)` — integer class index [0..C-1] |
| Loss | `CrossEntropyLoss` (applies softmax internally) |
| Probability | `torch.softmax(logit, dim=1)` |

```python
nn.Linear(hidden_dim, num_classes)  # output: (B, C)
# predicted class = logits.argmax(dim=1)
```

---

### 4.4 Multi-label Classification

Each sample can belong to **multiple** classes simultaneously (e.g., an image tagged as both "cat" and "indoor").

| | Shape |
|---|---|
| Output | `(B, C)` — one logit per class |
| Target | `(B, C)` — binary mask |
| Loss | `BCEWithLogitsLoss` applied element-wise |

---

### 4.5 Semantic Segmentation 🎨

Assign a class label to **every pixel**.

| | Shape |
|---|---|
| Input | `(B, 3, H, W)` |
| Output | `(B, K, H, W)` — K class scores per pixel |
| Loss | `CrossEntropyLoss`, `DiceLoss` |
| Models | U-Net, DeepLab, SegFormer |

---

### 4.6 Object Detection 🎯

Find and classify objects with bounding boxes.

| | Shape |
|---|---|
| Input | `(B, 3, H, W)` |
| Output | `(B, N, 4 + 1 + C)` — N boxes, 4 coords, 1 objectness, C class scores |
| Loss | Box regression loss + classification loss |
| Models | YOLO, Faster R-CNN, DETR |

---

### 4.7 Time Series / Forecasting ⏱️

| | Shape |
|---|---|
| Input | `(B, T, F)` — batch, time steps, features |
| Output | `(B, T')` — future time steps |
| Loss | `MSELoss`, `MAELoss` |
| Models | LSTM, GRU, Temporal Transformer |

---

### 4.8 Text Generation (Language Models)

| | Shape |
|---|---|
| Input | `(B, T)` — token indices |
| Output | `(B, T, V)` — logits over vocabulary per position |
| Loss | `CrossEntropyLoss` on next token |
| Models | Transformer (GPT-style decoder) |

---

### 4.9 Embeddings / Representation Learning 🔎

Output is a dense vector, not a label. Used for similarity search, clustering, retrieval.

| | Shape |
|---|---|
| Input | Any modality |
| Output | `(B, D)` — embedding vector |
| Loss | Contrastive, Triplet, NT-Xent (SimCLR) |
| Models | Autoencoders, SimCLR, CLIP |

```python
# Cosine similarity between two embeddings
similarity = nn.functional.cosine_similarity(emb_a, emb_b, dim=1)
```

---

## 5. PyTorch Core — Tensors

### 5.1 Setup

```python
import torch
from torch import nn
import torch.nn.functional as F

print(torch.__version__)

# Device-agnostic setup (always do this first)
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"       # Apple Silicon GPU
else:
    device = "cpu"

print(f"Using: {device}")
```

---

### 5.2 Creating Tensors

```python
# From data
t = torch.tensor([[1, 2], [3, 4]], dtype=torch.float32)

# Zeros, ones, identity
torch.zeros(3, 4)           # (3, 4) of 0s
torch.ones(3, 4)            # (3, 4) of 1s
torch.eye(3)                # 3x3 identity matrix

# Random
torch.rand(3, 4)            # uniform [0, 1)
torch.randn(3, 4)           # standard normal N(0,1)
torch.randint(0, 10, (3,4)) # random integers

# Range
torch.arange(0, 10, step=2) # [0, 2, 4, 6, 8]
torch.linspace(0, 1, 5)     # [0.0, 0.25, 0.5, 0.75, 1.0]

# Like another tensor
torch.zeros_like(t)
torch.ones_like(t)
torch.rand_like(t)
```

---

### 5.3 Tensor Attributes

```python
t = torch.rand(3, 4)

t.shape        # torch.Size([3, 4])
t.dtype        # torch.float32
t.device       # cpu / cuda:0 / mps:0
t.ndim         # 2
t.numel()      # 12 (total elements)
t.requires_grad  # False by default
```

---

### 5.4 Shape Operations (Critical!)

```python
t = torch.rand(3, 4)

# Reshape
t.view(12)            # (12,)    — shares memory with t
t.view(2, 6)          # (2, 6)
t.reshape(2, -1)      # (2, 6)   — -1 = infer this dim

# Add/remove dimensions
t.unsqueeze(0)        # (1, 3, 4) — add dim at position 0
t.unsqueeze(-1)       # (3, 4, 1) — add dim at last position
t.squeeze()           # remove all dims of size 1

# Permute / transpose
t = torch.rand(3, 4, 5)
t.permute(2, 0, 1)    # (5, 3, 4)
t.transpose(0, 1)     # (4, 3, 5)

# Flatten
t.flatten()           # all elements into 1D
nn.Flatten()(t)       # (B, C*H*W) — useful in models
```

---

### 5.5 Tensor Operations

```python
a = torch.rand(3, 4)
b = torch.rand(3, 4)

# Element-wise
a + b          # addition
a - b          # subtraction
a * b          # element-wise multiply (Hadamard)
a / b          # division
a ** 2         # power
torch.sqrt(a)
torch.log(a)
torch.exp(a)

# Reductions
a.sum()                # scalar
a.sum(dim=0)           # sum along rows → (4,)
a.sum(dim=1)           # sum along cols → (3,)
a.mean()
a.min(), a.max()
a.argmin(), a.argmax() # index of min/max
a.std(), a.var()

# Matrix operations
a @ b.T                # matrix multiply: (3,4) @ (4,3) → (3,3)
torch.matmul(a, b.T)   # same thing
torch.mm(a, b.T)       # 2D only version
torch.einsum('bi,bj->bij', a, b)  # Einstein summation (very flexible)

# Concatenate & stack
torch.cat([a, b], dim=0)   # (6, 4) — join along dim 0
torch.cat([a, b], dim=1)   # (3, 8) — join along dim 1
torch.stack([a, b], dim=0) # (2, 3, 4) — new dimension

# Comparison
a > 0.5                    # boolean tensor
torch.where(a > 0.5, a, torch.zeros_like(a))  # conditional select
```

---

### 5.6 Moving Between Devices & NumPy

```python
# CPU → GPU
t_gpu = t.to(device)
t_gpu = t.cuda()     # shortcut for CUDA

# GPU → CPU → NumPy
arr = t_gpu.cpu().detach().numpy()

# NumPy → Tensor
import numpy as np
arr = np.array([1.0, 2.0, 3.0])
t = torch.from_numpy(arr)           # shares memory!
t = torch.tensor(arr)               # copies memory
```

---

### 5.7 Reproducibility (Seeds)

```python
torch.manual_seed(42)           # CPU
torch.cuda.manual_seed(42)      # GPU
torch.cuda.manual_seed_all(42)  # all GPUs

import numpy as np, random
np.random.seed(42)
random.seed(42)
```

---

## 6. The Universal Training Loop

This pattern works for **every** type of supervised deep learning model. Only the model architecture and loss function change.

```
Data → Forward Pass → Loss → Backward Pass → Update Weights → Repeat
```

```python
torch.manual_seed(42)

# 0. Send everything to device
model = MyModel().to(device)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.CrossEntropyLoss()

for epoch in range(num_epochs):

    # ── TRAINING PHASE ──────────────────────────────
    model.train()                        # enables dropout, batch norm training mode

    for X_batch, y_batch in train_loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)

        # 1. Forward pass
        y_pred = model(X_batch)

        # 2. Compute loss
        loss = loss_fn(y_pred, y_batch)

        # 3. Zero gradients (must do before backward!)
        optimizer.zero_grad()

        # 4. Backward pass (compute gradients)
        loss.backward()

        # 5. Update weights
        optimizer.step()

    # ── EVALUATION PHASE ────────────────────────────
    model.eval()                         # disables dropout, uses running stats for BN

    with torch.inference_mode():         # no gradient tracking needed
        for X_val, y_val in val_loader:
            X_val, y_val = X_val.to(device), y_val.to(device)
            val_pred = model(X_val)
            val_loss = loss_fn(val_pred, y_val)

    print(f"Epoch {epoch}: train_loss={loss:.4f}, val_loss={val_loss:.4f}")
```

> **Why `optimizer.zero_grad()`?** PyTorch accumulates gradients by default. You must zero them each step or they pile up incorrectly.

> **`model.train()` vs `model.eval()`** — these switch layers like Dropout and BatchNorm into different modes. Always set them correctly.

---

## 7. Building Neural Networks

All models inherit from `nn.Module`. You must implement `__init__` and `forward`.

### 7.1 The nn.Module Pattern

```python
class MyModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        # Define layers here
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        # Define the computation: how data flows through layers
        x = self.fc1(x)   # (B, input_dim) → (B, hidden_dim)
        x = self.relu(x)
        x = self.fc2(x)   # (B, hidden_dim) → (B, output_dim)
        return x
```

### 7.2 Sequential (for simple stacks)

```python
model = nn.Sequential(
    nn.Linear(784, 256),
    nn.ReLU(),
    nn.Dropout(0.3),
    nn.Linear(256, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)
```

### 7.3 Inspecting a Model

```python
# Print architecture
print(model)

# Count parameters
total = sum(p.numel() for p in model.parameters())
trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"Total params: {total:,}, Trainable: {trainable:,}")

# See weights
print(model.state_dict())  # ordered dict of all weights/biases
```

---

## 8. Loss Functions

Choose based on your **output type**:

| Problem | Loss | Notes |
|---|---|---|
| Regression | `nn.MSELoss()` | Penalises large errors heavily |
| Regression | `nn.L1Loss()` | MAE — robust to outliers |
| Regression | `nn.HuberLoss()` | Mix of L1 and L2 |
| Binary classification | `nn.BCEWithLogitsLoss()` | Includes sigmoid — more numerically stable |
| Multiclass classification | `nn.CrossEntropyLoss()` | Includes softmax — pass raw logits |
| Multilabel | `nn.BCEWithLogitsLoss()` | Per-class sigmoid |
| Contrastive | `nn.TripletMarginLoss()` | Embeddings |
| Segmentation | `nn.CrossEntropyLoss()` + DiceLoss | Pixel-wise |

```python
loss_fn = nn.CrossEntropyLoss()

# Note: CrossEntropyLoss expects:
# preds: (B, C) raw logits
# targets: (B,)  integer class indices — NOT one-hot
loss = loss_fn(logits, targets)
```

> ⚠️ **Never apply softmax before `CrossEntropyLoss`** or sigmoid before `BCEWithLogitsLoss` — they do it internally.

---

## 9. Optimizers

```python
# SGD — simple, needs tuning
optimizer = torch.optim.SGD(model.parameters(), lr=0.01, momentum=0.9, weight_decay=1e-4)

# Adam — most commonly used, adaptive learning rates
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, betas=(0.9, 0.999))

# AdamW — Adam with decoupled weight decay (preferred for Transformers)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-4, weight_decay=0.01)

# RMSprop — good for RNNs
optimizer = torch.optim.RMSprop(model.parameters(), lr=1e-3)
```

### Learning Rate Schedulers

```python
# Decay LR every N epochs
scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=10, gamma=0.5)

# Cosine annealing — widely used
scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=100)

# Warmup then decay (common for Transformers)
scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=1e-3, total_steps=1000)

# In the training loop:
for epoch in range(epochs):
    train(...)
    scheduler.step()
```

---

## 10. Activation Functions

Non-linearities allow networks to learn complex, non-linear functions. Without them, stacking linear layers is still just one linear layer.

```python
# Rectified Linear Unit — most common hidden layer activation
nn.ReLU()           # f(x) = max(0, x)

# Leaky ReLU — fixes "dying ReLU" problem
nn.LeakyReLU(0.01)  # f(x) = x if x>0, else 0.01x

# GELU — used in Transformers (smoother than ReLU)
nn.GELU()

# Sigmoid — squashes to (0,1) — use for binary output probabilities
nn.Sigmoid()        # f(x) = 1 / (1 + e^-x)

# Tanh — squashes to (-1,1) — used in RNNs
nn.Tanh()

# Softmax — converts logits to probabilities summing to 1
nn.Softmax(dim=1)   # applied along class dimension

# Swish / SiLU — smooth activation, used in modern models
nn.SiLU()           # f(x) = x * sigmoid(x)
```

**Rule of thumb:**
- Hidden layers → `ReLU` or `GELU`
- Regression output → no activation
- Binary output → `Sigmoid` (or raw logit with `BCEWithLogitsLoss`)
- Multiclass output → `Softmax` (or raw logit with `CrossEntropyLoss`)

---

## 11. All Major Layer Types

### 11.1 Linear / Fully Connected

```python
nn.Linear(in_features=784, out_features=256)
# Input:  (B, 784)
# Output: (B, 256)
# Params: 784*256 weights + 256 biases
```

### 11.2 Convolutional Layers

```python
# 1D — for sequences, time series, text
nn.Conv1d(in_channels=1, out_channels=32, kernel_size=3, padding=1)
# Input:  (B, 1, T)
# Output: (B, 32, T)  [with padding=1]

# 2D — for images (most common)
nn.Conv2d(in_channels=3, out_channels=64, kernel_size=3, stride=1, padding=1)
# Input:  (B, 3, H, W)
# Output: (B, 64, H, W)  [with padding=1]

# 3D — for video or volumetric data
nn.Conv3d(in_channels=3, out_channels=64, kernel_size=3, padding=1)
# Input:  (B, 3, T, H, W)
# Output: (B, 64, T, H, W)

# Transposed Conv (upsampling) — used in generators, segmentation decoders
nn.ConvTranspose2d(64, 32, kernel_size=2, stride=2)
# Doubles spatial resolution
```

**Output size formula for Conv2d:**
```
H_out = floor((H_in + 2*padding - kernel_size) / stride + 1)
```

### 11.3 Pooling Layers

```python
nn.MaxPool2d(kernel_size=2, stride=2)     # halves H and W, takes max
nn.AvgPool2d(kernel_size=2, stride=2)     # halves H and W, takes average
nn.AdaptiveAvgPool2d((1, 1))              # any input → (B, C, 1, 1) — used before FC
nn.AdaptiveMaxPool2d((7, 7))              # any input → (B, C, 7, 7)
```

### 11.4 Normalisation Layers

```python
nn.BatchNorm1d(num_features)     # for tabular, after Linear
nn.BatchNorm2d(num_features)     # for images, after Conv2d
nn.LayerNorm(normalised_shape)   # for Transformers — normalise across features
nn.GroupNorm(num_groups, num_channels)  # good when batch size is small
nn.InstanceNorm2d(num_features)  # used in style transfer
```

> **When to use which:**
> - **BatchNorm** — CNNs, when batch size > 8
> - **LayerNorm** — Transformers, RNNs, any variable-length input
> - **GroupNorm** — when batch size is small (e.g., object detection)

### 11.5 Recurrent Layers

```python
# LSTM — long short-term memory (best for long sequences)
lstm = nn.LSTM(input_size=10, hidden_size=64, num_layers=2, batch_first=True)
# Input:  (B, T, input_size)
# Output: (B, T, hidden_size), (h_n, c_n)

# GRU — gated recurrent unit (faster, slightly less powerful)
gru = nn.GRU(input_size=10, hidden_size=64, num_layers=2, batch_first=True)
# Input:  (B, T, input_size)
# Output: (B, T, hidden_size), h_n

# Using RNN output for classification:
output, (h_n, c_n) = lstm(x)
# Use last hidden state:
final_hidden = h_n[-1]      # (B, hidden_size)
logits = classifier(final_hidden)
```

### 11.6 Transformer Layers

```python
# Full Transformer (encoder + decoder)
transformer = nn.Transformer(
    d_model=512, nhead=8, num_encoder_layers=6, num_decoder_layers=6
)

# Just the encoder layer (BERT-style)
encoder_layer = nn.TransformerEncoderLayer(
    d_model=768, nhead=12, dim_feedforward=3072, dropout=0.1, batch_first=True
)
encoder = nn.TransformerEncoder(encoder_layer, num_layers=6)
# Input:  (B, T, 768)
# Output: (B, T, 768)

# Multi-head attention standalone
attn = nn.MultiheadAttention(embed_dim=768, num_heads=12, batch_first=True)
output, weights = attn(query, key, value)  # query, key, value: (B, T, D)
```

### 11.7 Embedding Layers

```python
# Token embedding — maps integer indices to dense vectors
embedding = nn.Embedding(num_embeddings=10000, embedding_dim=256)
# Input:  (B, T)       — integer indices
# Output: (B, T, 256)  — dense vectors

# With padding index (tokens to ignore in attention/loss)
embedding = nn.Embedding(10000, 256, padding_idx=0)
```

### 11.8 Regularisation Layers

```python
nn.Dropout(p=0.5)        # randomly zero out 50% of neurons during training
nn.Dropout2d(p=0.2)      # for Conv2d channels
nn.AlphaDropout(p=0.1)   # self-normalising networks (SELU)
```

### 11.9 Other Useful Layers

```python
nn.Flatten()              # (B, C, H, W) → (B, C*H*W)
nn.Unflatten(1, (C, H, W)) # reverse of flatten
nn.Identity()             # pass-through, useful in ablation studies
nn.PixelShuffle(r)        # upsample by rearranging (B, C*r², H, W) → (B, C, H*r, W*r)
nn.Upsample(scale_factor=2, mode='bilinear')  # learnable-free upsampling
```

---

## 12. Model Families — When to Use What

### 12.1 MLP (Multi-Layer Perceptron)

**For:** tabular data, any low-dimensional structured data.

```python
class MLP(nn.Module):
    def __init__(self, input_dim, hidden_dims, output_dim):
        super().__init__()
        dims = [input_dim] + hidden_dims + [output_dim]
        layers = []
        for i in range(len(dims) - 1):
            layers.append(nn.Linear(dims[i], dims[i+1]))
            if i < len(dims) - 2:
                layers += [nn.ReLU(), nn.BatchNorm1d(dims[i+1]), nn.Dropout(0.3)]
        self.net = nn.Sequential(*layers)

    def forward(self, x):  # x: (B, input_dim)
        return self.net(x)  # (B, output_dim)
```

---

### 12.2 CNN — Convolutional Neural Network

**For:** images, audio spectrograms, 1D sequences.

```python
class SimpleCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1), nn.ReLU(), nn.BatchNorm2d(32),
            nn.MaxPool2d(2),                             # (B,32,H/2,W/2)
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.BatchNorm2d(64),
            nn.MaxPool2d(2),                             # (B,64,H/4,W/4)
            nn.Conv2d(64, 128, 3, padding=1), nn.ReLU(), nn.BatchNorm2d(128),
            nn.AdaptiveAvgPool2d((1, 1)),                # (B,128,1,1)
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),                                # (B,128)
            nn.Linear(128, num_classes)
        )

    def forward(self, x):  # x: (B, 3, H, W)
        return self.classifier(self.features(x))        # (B, num_classes)
```

**Pretrained CNNs (transfer learning):**

```python
from torchvision import models

# ResNet50 pretrained on ImageNet
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)

# VGG, EfficientNet, ViT, ConvNeXt also available
model = models.efficientnet_b0(weights="DEFAULT")
```

---

### 12.3 RNN / LSTM / GRU

**For:** sequences where order matters and long-range dependencies exist.

```python
class LSTMClassifier(nn.Module):
    def __init__(self, input_size, hidden_size, num_layers, num_classes):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers,
                            batch_first=True, dropout=0.3)
        self.fc = nn.Linear(hidden_size, num_classes)

    def forward(self, x):          # x: (B, T, input_size)
        out, (h_n, _) = self.lstm(x)
        return self.fc(h_n[-1])    # use last layer's hidden state: (B, num_classes)
```

---

### 12.4 Transformer

**For:** text, vision (ViT), audio, any modality requiring global attention.

```python
class TransformerClassifier(nn.Module):
    def __init__(self, vocab_size, d_model, nhead, num_layers, num_classes, max_len=512):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, d_model)
        self.pos_embed = nn.Embedding(max_len, d_model)
        encoder_layer = nn.TransformerEncoderLayer(d_model, nhead, batch_first=True)
        self.encoder = nn.TransformerEncoder(encoder_layer, num_layers)
        self.head = nn.Linear(d_model, num_classes)

    def forward(self, x):          # x: (B, T) token indices
        B, T = x.shape
        pos = torch.arange(T, device=x.device).unsqueeze(0)    # (1, T)
        x = self.embedding(x) + self.pos_embed(pos)             # (B, T, d_model)
        x = self.encoder(x)                                      # (B, T, d_model)
        return self.head(x.mean(dim=1))                          # (B, num_classes)
```

---

### 12.5 Autoencoder

**For:** unsupervised representation learning, anomaly detection, denoising.

```python
class Autoencoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Conv2d(1, 32, 3, stride=2, padding=1),  # (B,32,14,14)
            nn.ReLU(),
            nn.Conv2d(32, 64, 3, stride=2, padding=1), # (B,64,7,7)
            nn.ReLU(),
        )
        self.decoder = nn.Sequential(
            nn.ConvTranspose2d(64, 32, 3, stride=2, padding=1, output_padding=1), # (B,32,14,14)
            nn.ReLU(),
            nn.ConvTranspose2d(32, 1, 3, stride=2, padding=1, output_padding=1),  # (B,1,28,28)
            nn.Sigmoid(),
        )

    def forward(self, x):
        return self.decoder(self.encoder(x))  # reconstruct the input
```

---

### 12.6 U-Net (Encoder-Decoder with Skip Connections)

**For:** semantic segmentation, image-to-image translation, medical imaging.

The key idea: skip connections between encoder and decoder preserve spatial detail.

```
Input ──► [Enc1] ──────────────────────────────► [Dec1] ──► Output
              └──► [Enc2] ──────────────► [Dec2] ──┘
                       └──► [Bottleneck] ──┘
```

---

### 12.7 Graph Neural Networks (GNNs)

**For:** molecules, social networks, knowledge graphs, point clouds.

PyTorch Geometric (`torch_geometric`) is the standard library.

```python
from torch_geometric.nn import GCNConv, global_mean_pool

class GCN(nn.Module):
    def __init__(self, in_channels, hidden, num_classes):
        super().__init__()
        self.conv1 = GCNConv(in_channels, hidden)
        self.conv2 = GCNConv(hidden, num_classes)

    def forward(self, x, edge_index, batch):
        # x: (N, in_channels), edge_index: (2, E)
        x = self.conv1(x, edge_index).relu()
        x = self.conv2(x, edge_index)
        return global_mean_pool(x, batch)  # (B, num_classes) for graph classification
```

---

## 13. Domain Libraries

### 13.1 TorchVision 🖼️

```python
from torchvision import datasets, models, transforms
from torchvision.transforms import v2  # newer API

# Transforms
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.RandomHorizontalFlip(),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])   # ImageNet stats
])

# Built-in datasets
train_data = datasets.ImageFolder(root="data/train", transform=transform)
mnist = datasets.MNIST(root=".", train=True, download=True, transform=transforms.ToTensor())
cifar = datasets.CIFAR10(root=".", train=True, download=True, transform=transform)

# Pretrained models
resnet = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
vit    = models.vit_b_16(weights=models.ViT_B_16_Weights.DEFAULT)
```

---

### 13.2 TorchAudio 🎵

```python
import torchaudio
from torchaudio import datasets, transforms

# Load audio file
waveform, sample_rate = torchaudio.load("audio.wav")
# waveform: (channels, time_samples) e.g. (1, 44100)

# Transforms — convert raw waveform to features
mel_transform = transforms.MelSpectrogram(
    sample_rate=16000,
    n_fft=1024,
    hop_length=256,
    n_mels=128
)
mel_spec = mel_transform(waveform)   # (C, n_mels, T_frames)

# MFCC — compact audio features
mfcc = transforms.MFCC(sample_rate=16000, n_mfcc=40)(waveform)

# Resampling
resample = transforms.Resample(orig_freq=44100, new_freq=16000)
waveform_16k = resample(waveform)

# Built-in datasets
speech = datasets.SPEECHCOMMANDS(root=".", download=True)
libri  = datasets.LIBRISPEECH(root=".", url="train-clean-100")
```

**Audio model example:**

```python
class AudioCNN(nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        self.mel = torchaudio.transforms.MelSpectrogram(sample_rate=16000, n_mels=64)
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d((1, 1))
        )
        self.head = nn.Linear(64, num_classes)

    def forward(self, waveform):                   # (B, 1, T)
        x = self.mel(waveform)                     # (B, 1, n_mels, T_frames)
        x = self.features(x)                       # (B, 64, 1, 1)
        return self.head(x.squeeze(-1).squeeze(-1))# (B, num_classes)
```

---

### 13.3 TorchText 📝

```python
import torchtext
from torchtext.data.utils import get_tokenizer
from torchtext.vocab import build_vocab_from_iterator

tokenizer = get_tokenizer("basic_english")

# Build vocabulary
def yield_tokens(data_iter):
    for _, text in data_iter:
        yield tokenizer(text)

vocab = build_vocab_from_iterator(yield_tokens(train_iter), specials=["<unk>", "<pad>"])
vocab.set_default_index(vocab["<unk>"])

# Convert text to tensor
text_pipeline = lambda x: vocab(tokenizer(x))
token_ids = text_pipeline("Hello, how are you?")
t = torch.tensor(token_ids)  # (T,)
```

---

### 13.4 TorchRec 🛒

For large-scale recommendation systems with sparse features (embedding tables too large for a single GPU).

```python
# Conceptual only — requires specific setup
import torchrec
from torchrec.modules.embedding_modules import EmbeddingBagCollection
```

---

### 13.5 PyTorch Geometric (for GNNs)

```python
import torch_geometric
from torch_geometric.data import Data

# Create a graph
edge_index = torch.tensor([[0,1,1,2],[1,0,2,1]], dtype=torch.long)  # (2, E)
x = torch.randn(3, 16)  # 3 nodes, 16 features each
data = Data(x=x, edge_index=edge_index)
```

---

## 14. Transfer Learning

One of the most important practical techniques. Use a model pre-trained on millions of examples, fine-tune on your small dataset.

```
ImageNet (1.2M images) → pretrained ResNet → YOUR dataset (500 images) ✅
```

### Strategy 1: Feature Extractor (freeze all, replace head)

```python
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)

# Freeze all backbone weights
for param in model.parameters():
    param.requires_grad = False

# Replace the classification head with your own
model.fc = nn.Linear(model.fc.in_features, num_classes)
# Only model.fc parameters will be updated!

optimizer = torch.optim.Adam(model.fc.parameters(), lr=1e-3)
```

### Strategy 2: Fine-tuning (unfreeze some or all layers)

```python
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
model.fc = nn.Linear(model.fc.in_features, num_classes)

# Fine-tune entire model with lower LR for backbone
optimizer = torch.optim.Adam([
    {"params": model.fc.parameters(), "lr": 1e-3},     # new head: higher LR
    {"params": [p for name, p in model.named_parameters()
                if "fc" not in name], "lr": 1e-5},       # backbone: lower LR
])
```

### Saving & Loading Models

```python
# Save
torch.save(model.state_dict(), "model.pth")

# Load
model = MyModel()
model.load_state_dict(torch.load("model.pth", map_location=device))
model.eval()

# Save entire model (not recommended — brittle)
torch.save(model, "model_full.pth")
model = torch.load("model_full.pth")
```

---

## 15. Custom Datasets & DataLoaders

### 15.1 Custom Dataset

```python
from torch.utils.data import Dataset, DataLoader
from PIL import Image

class ImageDataset(Dataset):
    def __init__(self, image_paths, labels, transform=None):
        self.image_paths = image_paths
        self.labels = labels
        self.transform = transform

    def __len__(self):
        return len(self.image_paths)        # total samples

    def __getitem__(self, idx):
        image = Image.open(self.image_paths[idx]).convert("RGB")
        label = self.labels[idx]
        if self.transform:
            image = self.transform(image)
        return image, label


# Wrap in DataLoader for batching, shuffling, parallelism
train_loader = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True,
    num_workers=4,              # parallel loading
    pin_memory=True,            # faster GPU transfer
    drop_last=True              # drop incomplete last batch
)

# Tabular dataset
class TabularDataset(Dataset):
    def __init__(self, X, y):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.long)

    def __len__(self): return len(self.X)
    def __getitem__(self, idx): return self.X[idx], self.y[idx]
```

### 15.2 Audio Dataset

```python
class AudioDataset(Dataset):
    def __init__(self, audio_paths, labels, sample_rate=16000, max_len=16000):
        self.audio_paths = audio_paths
        self.labels = labels
        self.sample_rate = sample_rate
        self.max_len = max_len
        self.resample = torchaudio.transforms.Resample(44100, sample_rate)

    def __len__(self): return len(self.audio_paths)

    def __getitem__(self, idx):
        waveform, sr = torchaudio.load(self.audio_paths[idx])
        if sr != self.sample_rate:
            waveform = self.resample(waveform)
        # Pad or truncate to fixed length
        if waveform.shape[-1] < self.max_len:
            waveform = F.pad(waveform, (0, self.max_len - waveform.shape[-1]))
        else:
            waveform = waveform[:, :self.max_len]
        return waveform, self.labels[idx]
```

### 15.3 Video Dataset (TorchVision)

```python
from torchvision.io import read_video

class VideoDataset(Dataset):
    def __init__(self, video_paths, labels, num_frames=16):
        self.video_paths = video_paths
        self.labels = labels
        self.num_frames = num_frames

    def __len__(self): return len(self.video_paths)

    def __getitem__(self, idx):
        # Returns (T, H, W, C) — need to permute to (C, T, H, W) for Conv3d
        video, _, _ = read_video(self.video_paths[idx], output_format="TCHW")
        # Sample num_frames uniformly
        step = max(1, len(video) // self.num_frames)
        video = video[::step][:self.num_frames]  # (T, C, H, W)
        video = video.permute(1, 0, 2, 3)        # (C, T, H, W)
        return video.float() / 255.0, self.labels[idx]
```

---

## 16. Experiment Tracking & Reproducibility

### 16.1 Reproducibility Checklist

```python
import torch, random, numpy as np

def set_seed(seed=42):
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    np.random.seed(seed)
    random.seed(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

set_seed(42)
```

### 16.2 Metrics

```python
from torchmetrics import Accuracy, F1Score, AUROC

acc = Accuracy(task="multiclass", num_classes=10).to(device)
f1  = F1Score(task="multiclass", num_classes=10, average="macro").to(device)

# In eval loop:
for X, y in val_loader:
    preds = model(X.to(device))
    acc.update(preds, y.to(device))

print(f"Val Accuracy: {acc.compute():.4f}")
acc.reset()
```

### 16.3 Weights & Biases (W&B)

```python
import wandb

wandb.init(project="my-project", config={
    "lr": 1e-3, "epochs": 50, "batch_size": 32, "architecture": "ResNet50"
})

for epoch in range(epochs):
    train_loss = train(...)
    val_loss = evaluate(...)
    wandb.log({"train_loss": train_loss, "val_loss": val_loss, "epoch": epoch})

wandb.finish()
```

### 16.4 Early Stopping

```python
class EarlyStopping:
    def __init__(self, patience=10, min_delta=1e-4):
        self.patience = patience
        self.min_delta = min_delta
        self.counter = 0
        self.best_loss = float('inf')

    def __call__(self, val_loss):
        if val_loss < self.best_loss - self.min_delta:
            self.best_loss = val_loss
            self.counter = 0
        else:
            self.counter += 1
        return self.counter >= self.patience  # True = stop

early_stop = EarlyStopping(patience=10)
for epoch in range(epochs):
    val_loss = evaluate(...)
    if early_stop(val_loss):
        print("Early stopping triggered")
        break
```

---

## 17. Model Deployment

```python
# Switch to eval mode and disable gradient tracking
model.eval()

with torch.inference_mode():
    prediction = model(input_tensor)

# Export to TorchScript (for deployment without Python)
scripted = torch.jit.script(model)
scripted.save("model_scripted.pt")

# Export to ONNX (interoperability with other frameworks)
dummy_input = torch.randn(1, 3, 224, 224)
torch.onnx.export(model, dummy_input, "model.onnx",
                  input_names=["input"], output_names=["output"])

# Quantisation (reduce model size, speed up inference)
quantized_model = torch.quantization.quantize_dynamic(
    model, {nn.Linear, nn.LSTM}, dtype=torch.qint8
)
```

**Serving options:** Gradio (quick demo), FastAPI, HuggingFace Spaces, TorchServe.

---

## 18. Reinforcement Learning (Conceptual)

Though not covered in the course, RL is an important branch. Here is the conceptual mapping to PyTorch:

```python
# Policy network — maps state to action probabilities
class PolicyNet(nn.Module):
    def __init__(self, state_dim, action_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128), nn.ReLU(),
            nn.Linear(128, action_dim), nn.Softmax(dim=-1)
        )
    def forward(self, state):
        return self.net(state)   # action probabilities

# Value network — maps state to expected reward
class ValueNet(nn.Module):
    def __init__(self, state_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128), nn.ReLU(),
            nn.Linear(128, 1)
        )
    def forward(self, state):
        return self.net(state)   # scalar value estimate
```

**Key algorithms and their PyTorch pattern:**

| Algorithm | Type | Loss |
|---|---|---|
| DQN | Q-Learning | `MSELoss(Q(s,a), r + γ·max Q(s'))` |
| REINFORCE | Policy Gradient | `-log π(a|s) * G` (returns) |
| PPO | Actor-Critic | Clipped surrogate objective |
| SAC | Off-policy A-C | Entropy-regularised Q-loss |

**Libraries:** `stable-baselines3`, `tianshou`, `cleanrl` all use PyTorch underneath.

---

## 19. Shape Legend & Quick Reference

### Shape Notation

| Symbol | Meaning |
|---|---|
| **B** | Batch size |
| **F** | Number of features |
| **C** | Channels (conv) or Classes (output) |
| **H, W** | Height, Width (spatial dims) |
| **T** | Time steps / sequence length |
| **N** | Nodes (graph) or objects (detection) |
| **D** | Embedding dimension |
| **V** | Vocabulary size |
| **K** | Number of segmentation classes |
| **E** | Edges (graph) |

---

### Problem → Loss → Output Quick Reference

| Problem | Output shape | Loss | Final activation |
|---|---|---|---|
| Regression | `(B, 1)` | `MSELoss` | None |
| Binary classification | `(B, 1)` | `BCEWithLogitsLoss` | `Sigmoid` at inference |
| Multiclass classification | `(B, C)` | `CrossEntropyLoss` | `Softmax` at inference |
| Multi-label | `(B, C)` | `BCEWithLogitsLoss` | `Sigmoid` per class |
| Segmentation | `(B, K, H, W)` | `CrossEntropyLoss` | `argmax` per pixel |
| Embedding | `(B, D)` | Contrastive/Triplet | `L2 normalise` |
| Language model | `(B, T, V)` | `CrossEntropyLoss` | `argmax` or sample |

---

### The Complete Mental Model

```
RAW DATA
   │
   ├── Understand modality → pick right shape
   ├── Clean & split (train/val/test)
   ├── Normalise/preprocess
   │
   ▼
TENSORS (on device)
   │
   ▼
MODEL (nn.Module)
   │  ├── Choose architecture for modality (MLP/CNN/RNN/Transformer)
   │  ├── Match input/output shapes
   │  └── Add regularisation (Dropout, BatchNorm)
   │
   ▼
LOSS FUNCTION
   │  └── Choose based on output type
   │
   ▼
OPTIMIZER + SCHEDULER
   │
   ▼
TRAINING LOOP
   │  1. Forward pass
   │  2. Compute loss
   │  3. zero_grad()
   │  4. backward()
   │  5. optimizer.step()
   │
   ▼
EVALUATE on val/test
   │
   ▼
DEPLOY (eval mode, inference_mode, TorchScript/ONNX)
```

> **If you understand shapes, you understand deep learning.**
> Every bug in a model eventually reveals itself as a shape mismatch.

---

### Useful Resources

- [PyTorch Docs](https://pytorch.org/docs/stable/index.html)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [learnpytorch.io](https://www.learnpytorch.io) — the Zero to Mastery course companion
- [Hugging Face](https://huggingface.co) — pretrained models for everything
- [Papers With Code](https://paperswithcode.com) — find implementations of any paper
- [PyTorch Cheatsheet (official)](https://pytorch.org/tutorials/beginner/ptcheat.html)
