# 📊 Experiment Tracking in PyTorch

---

## 🔬 What Experiment Tracking Is

**Experiment tracking** is the practice of **systematically recording**:

* 🧠 *What you tried*
* ⚙️ *With which settings*
* 📈 *What happened*
* 🔁 *So you can reproduce or compare later*

> ML progress comes from **comparisons**, not single runs.

---

## 🧪 Why Experiment Tracking Matters

Without tracking:

* Results are anecdotal ❌
* Improvements are unclear ❌
* Bugs hide in plain sight ❌

With tracking:

* 📊 You compare runs objectively
* 🔁 You reproduce results reliably
* 🧠 You learn *why* things work

> **Training without tracking = guessing**

---

## 🧰 Core Things Worth Tracking

At minimum, track:

### 📉 Metrics

* Training loss
* Validation loss
* Accuracy / F1 / etc.

### ⚙️ Hyperparameters

* Learning rate
* Batch size
* Optimizer
* Epochs
* Model variant

### 🧱 Model & Data Context

* Model architecture
* Frozen vs trainable layers
* Input resolution
* Dataset version

---

## 📈 TensorBoard as a Tracking Tool

**TensorBoard** is a lightweight experiment dashboard:

* 📉 Scalar plots (loss, accuracy)
* 🧠 Graph visualization (model structure)
* 🖼️ Image logging (predictions, errors)
* 🧪 Multiple runs comparison

Even though it’s no longer under active dev, it remains:

* Stable
* Fast
* Widely supported

> It does **exactly what experiment tracking needs**.

---

## ✍️ Logging Is a Side-Effect, Not the Goal

Key principle:

> **Training logic should not depend on logging**

Good design:

* Training works without TensorBoard
* Logging is optional and injectable

This keeps:

* Code clean 🧼
* Experiments reproducible ♻️
* Debugging easier 🔍

---

## 🧠 Where Logging Belongs (Architecture)

Typical separation:

* **engine / train loop** → emits values
* **logger / writer** → records values
* **experiment config** → defines what to log

This avoids:

* Hardcoded experiment logic
* Tight coupling between training and tracking

---

## 🧪 Comparing Experiments (The Real Power)

Tracking enables:

* Same model, different LR
* Same data, different augmentations
* Frozen vs fine-tuned models
* Optimizer A vs B

Visual comparison answers:

* *Which converges faster?*
* *Which overfits?*
* *Which is more stable?*

📌 **Curves tell stories numbers can’t**

---

## ⏱️ CPU-Only Experiment Reality

When GPUs aren’t available:

* Fewer epochs ⏳
* Smaller images 🖼️
* Fewer runs ⚖️

Tracking becomes **more important**, not less:

* You can’t afford blind runs
* Every experiment must teach you something

---

## 🧠 Experiment Naming & Organization

Good experiment hygiene:

* Structured run names
* Consistent logging keys
* One idea per experiment

Bad hygiene:

* “run_1”, “test2”, “final_final”
* Mixing multiple changes in one run

> If you can’t explain the run name, the run is wasted.

---

## 🔁 Experiment Tracking vs Debugging

They serve different roles:

* 🐞 Debugging → *Is the code correct?*
* 📊 Tracking → *Is the idea correct?*

You debug first.
You track once things run.

---

## 🔁 Extra Curriculum

* **The Bitter Lesson** 🧠
  Modern AI progress is driven more by **scale (data + compute + models)** than handcrafted features.

* **TensorBoard in PyTorch** 📊
  Native experiment tracking for **metrics, graphs, images, and embeddings** during training.

* **TensorBoard.dev** ☁️
  Share and compare experiments remotely by uploading log directories as **immutable experiments**.

* **PyTorch + VS Code** 🧩
  VS Code supports **Jupyter notebooks and Python scripts** in a unified ML workflow.

* **PyTorch Profiler** ⏱️
  Advanced tool for **performance analysis** (CPU/GPU ops, memory, bottlenecks) at scale.

* **Alternative Tracking Tools** 🔄
  **MLflow** provides experiment logging, artifact storage, and model versioning.

---

## 🧠 Mental Model

> **Training = execution**
> **Tracking = memory**

Without memory, learning doesn’t compound.

---

## 🏁 Key Takeaways

* Experiment tracking turns ML into engineering 🏗️
* TensorBoard is simple but powerful 📊
* Comparisons matter more than single scores
* Logging should be optional, not invasive
* CPU constraints make tracking *more* valuable

---

## 🧪 Practice Questions (Easy → Hard)

### 🟢 Easy

1. What is experiment tracking?
2. Why is accuracy alone not enough?
3. What types of values should always be logged?

### 🟡 Medium

4. Why should logging be decoupled from training logic?
5. How does experiment tracking reduce wasted compute?
6. What makes an experiment “comparable” to another?

### 🔴 Hard

7. How would you design an experiment to test overfitting?
8. What signals indicate unstable training from plots?
9. How would you track experiments across machines?
10. When does tracking become more important than model complexity?