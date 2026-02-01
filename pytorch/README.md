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

# 📌 ML / DL Problem Types

## 🔢 Regression 📈

**Predict a continuous value**

* **Input:** `(B, F)` → e.g. `(32, 10)`
* **Output:** `(B, 1)` → e.g. `(32, 1)`
* **Example:** house price = `350000`
* **Loss:** `MSELoss`, `L1Loss`
* **Models:** MLP, CNN, Transformer

---

## 🏷️ Classification 🏷️

### Binary Classification

* **Input:** `(B, F)`
* **Output:** `(B, 1)` → logits
* **Example:** spam = `1`
* **Loss:** `BCEWithLogitsLoss`

### Multiclass Classification

* **Input:** `(B, F)`
* **Output:** `(B, C)` → e.g. `(32, 10)`
* **Target:** class index `[0..C-1]`
* **Loss:** `CrossEntropyLoss`

---

## 🧩 Segmentation 🎨

### Semantic Segmentation

**Class per pixel**

* **Input:** `(B, C, H, W)` → `(4, 3, 224, 224)`
* **Output:** `(B, K, H, W)` → classes per pixel
* **Example:** road / car / person
* **Loss:** `CrossEntropyLoss`, `DiceLoss`
* **Models:** U-Net, DeepLab

### Instance Segmentation

* Adds **object separation**
* **Loss:** classification + bbox + mask loss
* **Models:** Mask R-CNN

---

## 📦 Object Detection 🎯

**Find + classify objects**

* **Input:** `(B, C, H, W)`
* **Output:** `(B, N, 4 + 1 + C)`

  * `N` = number of boxes
  * `4` = box coords
* **Loss:** box regression + classification
* **Models:** YOLO, Faster R-CNN

---

## 🔮 Time Series / Forecasting ⏱️

**Predict future values**

* **Input:** `(B, T, F)` → `(16, 30, 5)`
* **Output:** `(B, T')` → future steps
* **Example:** temperature forecast
* **Loss:** `MSELoss`
* **Models:** LSTM, GRU, Transformer

---

## 🎥 Video Understanding 🎬

**Learn from space + time**

* **Input:** `(B, C, T, H, W)`
* **Example:** `(2, 3, 16, 224, 224)`
* **Output:** `(B, C_classes)`
* **Tasks:** action recognition
* **Loss:** `CrossEntropyLoss`
* **Models:** 3D CNNs, TimeSformer

---

## 🧠 Representation Learning 🔎

**Learn embeddings, not labels**

* **Input:** any modality
* **Output:** `(B, D)` → embeddings
* **Example:** `(64, 128)`
* **Loss:** Contrastive, Triplet, NT-Xent
* **Models:** Autoencoders, SimCLR

---

## 🗣️ NLP Tasks 💬

### Text Classification

* **Input:** `(B, T)`
* **Output:** `(B, C)`
* **Loss:** `CrossEntropyLoss`

### Text Generation

* **Input:** `(B, T)`
* **Output:** `(B, T, V)`

  * `V` = vocab size
* **Loss:** `CrossEntropyLoss`
* **Models:** Transformer

---

## 🧠 Graph Learning (GNNs) 🕸️

**Learn from relationships**

### Node Classification

* **Input:** `(N, F)`
* **Output:** `(N, C)`
* **Loss:** `CrossEntropyLoss`

### Graph Classification

* **Input:** many graphs
* **Output:** `(B, C)`
* **Loss:** `CrossEntropyLoss`

---

# 🔤 Shape Legend (Memorise This)

* **B** = batch size
* **F** = features
* **C** = channels / classes
* **H, W** = height, width
* **T** = time / sequence length
* **N** = nodes / objects
* **D** = embedding dim
* **V** = vocabulary size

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

