# 🧠 Custom Datasets in PyTorch

---

## 📦 1. Why Custom Datasets Exist

Built-in datasets (`ImageFolder`, `MNIST`, etc.) assume:

* Fixed directory layouts
* Clean labels
* Standard file formats

**Real data is messy** 🧹
Custom datasets exist to bridge **raw data → model-ready tensors**.

> A dataset is a **contract** between storage and learning.

---

## 🧩 2. The Dataset Abstraction

All PyTorch datasets follow **one interface**:

```python
class Dataset:
    def __len__(self): ...
    def __getitem__(self, idx): ...
```

🧠 Key idea:

* `__len__` → dataset size
* `__getitem__` → *one* sample at a time

Everything else is optional.

---

## 🔄 3. Dataset vs DataLoader (Mental Model)

| Component    | Responsibility           |
| ------------ | ------------------------ |
| `Dataset`    | *What* is one sample     |
| `DataLoader` | *How* samples are served |

📌 Dataset = **data definition**
📌 DataLoader = **data engine**

---

## 🗂️ 4. File-Based Datasets (Common Pattern)

Most CV datasets follow:

```
root/
 ├── class_a/
 │    ├── img1.jpg
 │    └── img2.jpg
 ├── class_b/
 │    └── img3.jpg
```

From this structure we infer:

* **Label** = parent folder name
* **Sample** = file path → image tensor

🧠 Labels are *metadata*, not pixels.

---

## 🧭 5. Path Management (Critical Detail)

Best practice ✅:

* Use `pathlib.Path`
* Store **paths**, not loaded images

```python
self.paths = list(Path(root).glob("*/*.jpg"))
```

Why?

* Lazy loading
* Lower memory usage
* Faster startup

📌 Load images **only inside `__getitem__`**

---

## 🖼️ 6. Loading Images Safely

Golden rules 🏆:

* Load per sample
* Convert color explicitly
* Never preload everything

```python
Image.open(path).convert("RGB")
```

🧠 Different images ≠ same mode (`L`, `RGB`, `RGBA`)
Always normalize input format.

---

## 🔄 7. Transforms Belong to the Dataset

Transforms define **input semantics**:

* Shape
* Scale
* Augmentation

```python
def __getitem__(self, idx):
    img = self.transform(img)
```

📌 Dataset decides *what a sample means*
📌 Model should not care about raw files

---

## 🏷️ 8. Class Encoding Strategy

Common approach:

```python
class_to_idx = {"cat": 0, "dog": 1}
```

Derived from:

* Folder names
* CSV files
* JSON metadata

🧠 Labels should be:

* Deterministic
* Stable
* Explicit

---

## ⚠️ 9. Common Bugs (and How to Avoid Them)

🚫 Passing paths instead of indices
🚫 Loading images in `__init__`
🚫 Mutating the dataset in place
🚫 Mixing tensor + PIL types
🚫 Forgetting `convert("RGB")`

📌 If you see:

```
list indices must be integers
```

You passed the wrong thing.

---

## 🧠 10. Custom Dataset Design Checklist

Before training, ask:

* What defines **one sample**?
* Where do labels come from?
* Is loading lazy?
* Are transforms applied once?
* Can DataLoader batch it?

If yes → ready to train 🚀

---

## 🧩 11. When to Use a Custom Dataset

Use one when:

* Labels come from CSV / JSON
* Multiple modalities (image + text)
* Non-standard directory structure
* On-the-fly preprocessing
* Synthetic or generated data

📌 Production ML almost always uses custom datasets.

---

## 🔍 12. Dataset = Bias Injection Point

Datasets encode:

* Label definitions
* Sampling strategy
* Augmentation policy

🧠 **Models learn what datasets allow them to see**

---

## 📦 13. Scaling Considerations

As datasets grow:

* Use `num_workers`
* Avoid Python bottlenecks
* Keep `__getitem__` lightweight
* Profile loading time

📌 Slow datasets = underutilized GPUs

---

## 🧩 14. Extra Curriculum

### 📦 Datasets & DataLoaders

* `Dataset` defines **one sample** (data + label).
* `DataLoader` defines **how samples are loaded** (batching, shuffle, workers).
* Separates *data semantics* from *iteration mechanics*.

---

### 🔄 TorchVision Transforms

* Convert raw data → model-ready tensors.
* Handle normalization and augmentation.
* Define the model’s **input contract**.

---

### 🗂️ TorchVision Datasets

* Built-in dataset wrappers for common formats.
* Reduce boilerplate and errors.
* Use when possible, customize only if needed.

---

### 🚀 Data Pipeline Performance

* Data loading can bottleneck training.
* Reduce memory transfers and Python loops.
* Prefer batched tensor ops + multi-worker loading.

---

## 🧠 Final Mental Model

> A dataset is a **lazy iterator over meaning**, not files.

* Dataset = semantics
* DataLoader = throughput
* Transforms = invariances
* Paths = metadata
* Tensors = learning interface

---

# 🧪 Practice Questions (Easy → Hard)

### 🟢 Easy

1. What is the role of `__getitem__`?
2. Why shouldn’t images be loaded in `__init__`?
3. What shape does a CV model expect?

### 🟡 Medium

4. How would you support multiple image extensions?
5. How would you load labels from a CSV?
6. Why should transforms live in the dataset?

### 🔴 Hard

7. Design a dataset returning `(image, mask)` for segmentation
8. How would you cache decoded images safely?
9. How would you balance classes at the dataset level?
10. How would you extend a dataset to support video frames?

---

## 🧠 Key Takeaway

Custom datasets are **not boilerplate**.
They are where **data, assumptions, and model bias meet**.

Master this → everything else scales. 🚀
