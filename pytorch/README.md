# 🧠 AI → ML → DL

## 🤖 Artificial Intelligence (AI)

**Goal:** Make machines act intelligently

* Rule-based systems
* Search & planning
* ML & DL are subsets

---

## 📊 Machine Learning (ML)

**Goal:** Learn patterns from data
**Key idea:** Features + algorithms

### Types of Learning

* **Supervised** 🏷️ (X, y known)
* **Unsupervised** 🧩 (no labels)
* **Self-supervised** 🔁 (labels from data)
* **Reinforcement Learning** 🎮 (reward-based)

---

## 🧠 Deep Learning (DL)

**Goal:** Learn features automatically
**Key idea:** Neural networks + big data + compute

---

# 📌 ML / DL Problem Types (with Shapes)

## 🔢 Regression

* **Task:** Predict a number
* **Input:** `(B, F)`
* **Output:** `(B, 1)`
* **Loss:** `MSELoss`, `L1Loss`
* **Models:** MLP, CNN, Transformer

---

## 🏷️ Classification

### Binary

* **Output:** `(B, 1)`
* **Loss:** `BCEWithLogitsLoss`

### Multiclass

* **Output:** `(B, C)`
* **Loss:** `CrossEntropyLoss`

---

## 🧩 Segmentation

### Semantic

* **Input:** `(B, C, H, W)`
* **Output:** `(B, K, H, W)`
* **Models:** U-Net, DeepLab

### Instance

* Adds object separation (Mask R-CNN)

---

## 📦 Object Detection

* **Output:** boxes + labels
* `(B, N, [x,y,w,h,c])`
* **Models:** YOLO, Faster R-CNN

---

## 🔮 Time Series / Forecasting

* **Input:** `(B, T, F)`
* **Output:** `(B, T’)`
* **Models:** LSTM, GRU, Transformer

---

## 🎥 Video Understanding

* **Input:** `(B, C, T, H, W)`
* **Tasks:** action recognition, tracking
* **Models:** 3D CNNs, TimeSformer

---

## 🧠 Representation Learning

* **Output:** embeddings `(B, D)`
* **Loss:** Contrastive, Triplet
* **Models:** Autoencoders, SimCLR

---

## 🗣️ NLP Tasks

* **Classification:** sentiment
* **Generation:** text → text
* **Input:** `(B, T)`
* **Output:** `(B, T, V)`
* **Models:** Transformer

---

# 📥 Data Modalities (Input Types)

| Data Type  | Shape             |
| ---------- | ----------------- |
| Tabular    | `(B, F)`          |
| Image      | `(B, C, H, W)`    |
| Video      | `(B, C, T, H, W)` |
| Text       | `(B, T)`          |
| Audio      | `(B, T)`          |
| Graph      | `(N, E)`          |
| Multimodal | Mixed             |

---

# 🏗️ Base Model Families

## 🔗 MLP (Fully Connected)

* Tabular
* Regression / classification

## 🖼️ CNN

* Images → `Conv2d`
* Video → `Conv3d`

## 🔁 RNN / LSTM / GRU

* Sequential data
* Time series, speech

## 🔦 Transformer

* Attention-based
* Text, vision, video
* Encoder / Decoder

## 🧠 Autoencoders

* Compression
* Anomaly detection

## 🧬 GNNs

* Graph data
* Nodes + edges

---

# 🧰 Tools of the Trade

* **PyTorch** 🔥
* TorchVision / TorchAudio / TorchText
* NumPy, Pandas
* CUDA / MPS
* Weights & Biases
* Hugging Face 🤗
* Gradio / FastAPI

---

# 🔥 PyTorch Core Summary

## 01. PyTorch Workflow Fundamentals

**Data → Model → Loss → Optimizer → Train → Eval**

```python
model.train()
loss.backward()
optimizer.step()
```

---

## 02. Neural Network Classification

* `nn.Linear`
* `nn.ReLU`
* `CrossEntropyLoss`
* Softmax **inside loss**

---

## 03. Computer Vision

* `Conv2d`, `Conv3d`
* `torchvision.datasets`
* Transforms
* Pretrained CNNs

---

## 04. Custom Datasets

```python
class MyDataset(Dataset):
    def __getitem__(self, idx):
        return x, y
```

---

## 05. Going Modular

* `data.py`
* `model.py`
* `engine.py`
* `train.py`

📦 Scalable + clean

---

## 06. Transfer Learning

* Load pretrained
* Freeze backbone
* Replace head

```python
for p in model.parameters():
    p.requires_grad = False
```

---

## 07. Experiment Tracking

* Seeds 🎯
* Metrics 📈
* Logging 📝
* Reproducibility

---

## 08. Paper Replicating

* Read architecture
* Match shapes
* Match loss
* Match training loop

📄 → 🔁 → ✅

---

## 09. Model Deployment

* `model.eval()`
* `torch.inference_mode()`
* Export / serve
* Gradio / HF Spaces 🚀

---

# 🧠 Final Mental Model

> **Data → Tensors → Shapes → Model → Loss → Gradients → Deployment**

If you understand **shapes**, you understand deep learning.

