# 🧠 Computer Vision with PyTorch

---

## 1 What *is* a Computer Vision (CV) Problem?

A problem is **computer vision** when:

* **Input** is visual: images, video frames, depth maps, medical scans
* **Output** is semantic information derived from pixels

Typical CV task types:

### 🖼️ Image-level tasks

* **Binary classification** → "Is this X or not?"
* **Multiclass classification** → "Which category is this image?"
* **Multilabel classification** → "Which categories does this image belong to?"

### 📦 Spatial tasks

* **Object detection** → *What* and *where*
* **Segmentation** → pixel-level understanding

  * Semantic segmentation (class per pixel)
  * Instance / panoptic segmentation

### 🎥 Temporal vision

* Video classification
* Action recognition
* Tracking (multi-frame consistency)

📌 Rule of thumb:

> If **spatial structure matters**, it’s a CV problem.

---

## 2 Images as Data: Tensors, Not Pictures

An image is a **structured tensor**, not a grid of colors.

### PyTorch convention (important):

```
[N, C, H, W]
```

* `N` → batch size
* `C` → channels (1 = grayscale, 3 = RGB)
* `H, W` → spatial dimensions

📌 Many bugs come from **wrong tensor layout**.

---

## 3 CV Input Pipeline = A Contract

Transforms define the *rules* of the model’s input.

Common responsibilities:

* **Type conversion** → image → tensor
* **Scaling** → `[0,255] → [0,1]`
* **Normalization** → comparable distributions
* **Augmentation** → controlled randomness

🧠 Key idea:

> The model only understands *numbers* — transforms decide what those numbers mean.

---

## 4 Normalization & Comparability

Normalization:

* Stabilizes gradients
* Makes samples comparable
* Accelerates convergence

Especially important when:

* Comparing images statistically (mean, min, max)
* Visualizing dataset-wide properties

📌 For grayscale CV tasks: **always normalize** unless you have a strong reason not to.

---

## 5 Visualizing Data: Replacing Decision Boundaries

In classic ML → visualize decision boundaries.

In CV → visualize **pixel statistics**.

Useful views:

* Dataset **mean image** → bias & alignment
* Per-class mean → class similarity
* Min / max → variation & noise

🧠 Insight:

> CNN intuition comes from **aggregate statistics**, not individual samples.

---

## 6 DataLoader: The Hidden Engine

Why batching matters:

* Memory constraints
* More stable gradient estimates
* Hardware efficiency

Rules:

* Shuffle **training** data
* Never shuffle **test** data

📌 Batch size affects optimization *dynamics*, not model capacity.

---

## 7 Establishing a Baseline (Critical)

### Why baselines matter

* Set a **performance floor**
* Expose broken pipelines
* Prevent overengineering

Start with:

* Linear model (flatten → linear)
* Minimal CNN

📌 If a CNN barely beats a linear model → revisit data or training.

---

## 8 Why CNNs Work (Inductive Bias)

CNNs encode assumptions:

* **Locality** → nearby pixels matter
* **Weight sharing** → same pattern everywhere
* **Hierarchy** → simple → complex

This bias makes CNNs:

* Data-efficient
* Translation-aware
* Scalable to large images

---

## 9 Convolution Layers (Generalized)

### Conv1D

* Input: sequences / signals
* Uses: audio, sensors, time-series

### Conv2D

* Input: images
* Uses: most vision problems

### Conv3D

* Input: volumes / videos
* Uses: medical imaging, action recognition

🧠 Convolution = sliding feature detector.

---

## 🔍 10 Kernels, Channels & Depth

### Kernel size (receptive field)

* Small (3×3): edges, corners
* Large (5×5, 7×7): global patterns

### Channels (width)

* Each channel = one feature type
* More channels → richer representation

### Depth (layers)

* Early → geometry
* Middle → motifs
* Deep → semantics

📌 Rule of thumb:

* **Large images** → deeper networks
* **Complex patterns** → more channels

---

## 🧱 11 Pooling & Spatial Compression

Pooling:

* Reduces spatial resolution
* Adds translation tolerance
* Trades precision for robustness

📌 Pooling answers: *Where approximately*, not *where exactly*.

---

## 🧠 12 Designing a Baseline CNN (Heuristic)

A practical mental model:

1. Match **input scale**
2. Use small kernels early
3. Increase channels gradually
4. Reduce spatial size slowly
5. End with linear classifier

🧠 Feature complexity ↑ → channels ↑
🧠 Spatial complexity ↑ → depth ↑

---

## 🧪 13 Evaluation Beyond Accuracy

Accuracy hides structure.

Better tools:

* **Confusion matrix** → class-level errors
* Wrong-sample visualization
* Per-class performance

Insights:

* Similar classes → systematic confusion
* Some errors reflect **label ambiguity**, not model failure

---

## 🔄 14 Data-Centric Thinking

Ways to improve models **without changing architecture**:

* Data augmentation
* Better class balance
* Remove noisy samples
* Merge indistinguishable classes

📌 Many CV gains come from **data fixes**, not deeper models.

---

## 🔁 15 Transfer Learning (First Principles)

Using predefined filters or pretrained weights:

* Accelerates early training
* Injects prior structure
* Acts as a strong initialization

Key insight:

> Initialization shapes *how fast* you learn, not *what* you can learn.

---

## 🧠 16 Overfitting in Vision

Symptoms:

* Training ↑, test ↓
* Memorized textures

Fixes:

* Augmentation
* Regularization
* More diverse data

🧠 Vision models overfit **appearance**, not labels.

---

## 🏗️ 17 Common CNN Architectures (Mental Map)

### Classification backbones

* VGG → simple, heavy
* ResNet → skip connections
* EfficientNet → scale-aware
* ConvNeXt → modern CNN design

### Detection & segmentation

* Faster R-CNN, SSD, RetinaNet
* FCN, DeepLab, LRASPP

### Transformers in vision

* ViT
* Hybrid CNN–Transformer models

---

## 🧭 18 Applications of Computer Vision

* Autonomous driving
* Medical imaging
* Industrial inspection
* OCR & document understanding
* Robotics & perception
* Surveillance & tracking

---

## 🧠 Final Mental Model

* CV = structured pattern learning
* Kernels define *what can be seen*
* Channels define *how many things*
* Depth defines *abstraction level*
* Visualization replaces intuition

📌 **Design simple → measure → refine**

---

## 🧪 Practitioner Mottos

> "Visualize everything"

> "Experiment relentlessly"

> "Bias the model, don’t micromanage it"
