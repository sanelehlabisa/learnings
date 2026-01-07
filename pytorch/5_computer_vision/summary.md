# 🧠 Computer Vision in PyTorch

---

## 📦 1. PyTorch CV Ecosystem

**Key libraries** 🧩

* `torch` → tensors, autograd, core NN
* `torchvision` → CV-specific utilities

  * `datasets` → standard vision datasets
  * `transforms` → image preprocessing & augmentation
  * `models` → pretrained CNNs (transfer learning)
* `DataLoader` → batching, shuffling, parallel loading

```python
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
```

---

## 🖼️ 2. Images as Tensors

**Image shape convention (PyTorch)**

```
[N, C, H, W]
```

* `N` → batch size
* `C` → channels (1=grayscale, 3=RGB)
* `H, W` → height & width

📌 CV models **expect this layout** — get it wrong and nothing works.

---

## 🔄 3. Transforms = Input Contract

Transforms define **how raw pixels become model input**.

Common ones:

* `ToTensor()` → `[0,255] → [0,1]`
* `Normalize(mean, std)` → stabilizes training
* `Resize`, `CenterCrop`, `RandomCrop`
* `RandomHorizontalFlip` (augmentation)

```python
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.5], std=[0.5])
])
```

🧠 Rule:

> **Models learn faster when inputs are normalized and consistent**

---

## 📊 4. Visualizing Data (Critical for CV)

What to look for 👀:

* Mean image → dataset bias
* Per-class mean → class similarity
* Max/Min → alignment & variation

📌 CV intuition comes from **statistics of pixels**, not single samples.

---

## 📦 5. DataLoader = Training Engine

Why batching matters ⚙️:

1. Fits data into memory
2. More frequent gradient updates
3. Better hardware utilization

```python
DataLoader(dataset, batch_size=32, shuffle=True)
```

🧠 Shuffle **only training data**, never test.

---

## 🧱 6. Baseline Models (Start Simple)

### Linear baseline

```python
nn.Sequential(
    nn.Flatten(),
    nn.Linear(28*28, 10)
)
```

Why baseline?

* Sets a **performance floor**
* Helps isolate what improvements actually help

📌 If a CNN barely beats this → something’s wrong.

---

## 🔁 7. Non-Linearity = Expressiveness

Adding `ReLU` allows:

* Non-linear decision boundaries
* Feature composition

```python
nn.Linear(...)
nn.ReLU()
```

🧠 Without non-linearity → network collapses into one linear layer.

---

## 🧠 8. CNNs: Why They Work

CNNs exploit **inductive bias**:

* Local connectivity
* Weight sharing
* Translation equivariance

### Core building blocks

* `Conv2d` → feature extraction
* `ReLU` → non-linearity
* `MaxPool2d` → spatial reduction
* `Flatten + Linear` → classification

```python
nn.Conv2d(in_channels, out_channels, kernel_size=3, padding=1)
```

---

## 🔍 9. Kernels & Feature Maps

* Each kernel learns **one pattern**
* Output = **feature map**
* More channels → more pattern detectors

🧠 Early layers:

* Edges, corners, blobs

🧠  Deeper layers:

* Textures → parts → objects

---

## 📉 10. Pooling = Information Compression

MaxPooling:

* Reduces spatial size
* Keeps strongest activations
* Adds translation robustness

```python
nn.MaxPool2d(2)
```

📌 Pooling trades **precision for invariance**

---

## ⚖️ 11. Loss, Optimizer, Metrics

### Classification defaults

* Loss → `CrossEntropyLoss`
* Optimizer → `SGD` or `Adam`
* Metric → Accuracy

```python
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
```

🧠 Logits in, **no softmax before loss**

---

## 🔄 12. Training Loop (Mental Model)

For each epoch:

1. Forward pass
2. Compute loss
3. Backprop
4. Update weights
5. Evaluate on test set

Key modes:

```python
model.train()
model.eval()
with torch.inference_mode():
```

📌 Forgetting `eval()` breaks evaluation.

---

## ⏱️ 13. Timing & Performance

Track:

* Training time
* Accuracy vs complexity

🧠 Faster convergence ≠ better final model

---

## 🧪 14. Evaluation Tools

### Confusion Matrix 🧩

Shows **where the model is confused**

Best for:

* Class imbalance
* Similar classes
* Error analysis

---

## 🧠 Final Mental Summary

* CV is **pattern learning**, not pixel learning
* Depth captures hierarchy
* Kernels define *what* can be seen
* Data visualization replaces decision-boundary plots
* CNN intuition grows from **statistics, not samples**

📌 PyTorch gives control — **your job is biasing the model correctly**