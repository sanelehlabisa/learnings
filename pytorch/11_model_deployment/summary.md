# 🚀 PyTorch Model Deployment

## 🎯 What is Model Deployment?

Model deployment is the process of **making a trained model accessible to real users or systems** so it can perform inference on *new, unseen data*. It closes the loop between **training → feedback → iteration**.

> Training optimizes weights. Deployment validates *usefulness*.

---

## 🧠 Why Deployment Matters

* ✅ Evaluate models on **real-world data**, not curated datasets
* 🔁 Enable continuous improvement via user feedback
* ⚠️ Surface edge cases, bias, latency, and failure modes
* 📈 Turn models into *products*, not experiments

---

## 🏗️ Deployment Pipeline (High-Level)

```
Data → Model → Preprocess → Inference → Postprocess → Output
```

* **Preprocessing** must exactly match training
* **Inference** runs in `model.eval()` + `torch.no_grad()`
* **Postprocessing** maps raw outputs → human-readable results

---

## 📦 Model Artifacts

### What gets deployed?

* Trained weights: `model.state_dict()`
* Model architecture definition
* Preprocessing logic (critical!)
* Class labels / metadata

```python
model.eval()
with torch.no_grad():
    y_pred = model(x)
```

---

## 🧪 Inference vs Training

| Training          | Inference        |
| ----------------- | ---------------- |
| `model.train()`   | `model.eval()`   |
| Gradients ON      | Gradients OFF    |
| Dropout active    | Dropout disabled |
| BatchNorm updates | BatchNorm frozen |

Inference optimizes for **speed, stability, and memory**.

---

## 🖼️ Computer Vision Deployment Example

**Input**: Image → Tensor

```
[B, C, H, W]
```

**Output** (classification):

```
[B, num_classes]
```

Postprocess:

```python
probs = torch.softmax(logits, dim=1)
pred_class = probs.argmax(dim=1)
```

---

## ⚡ Lightweight Deployment Principles

* Prefer **smaller models** (EfficientNet, MobileNet)
* Reduce input resolution if possible
* Use batch size = 1 for real-time apps
* CPU-first mindset unless GPU is guaranteed

---

## 🌐 Deployment Interfaces

### Gradio

* Rapid prototyping
* Python-native
* Ideal for demos & internal tools

```python
import gradio as gr
g = gr.Interface(fn=predict, inputs="image", outputs="label")
g.launch()
```

### Hugging Face Spaces

* Free hosting for demos
* Git-based workflow
* Supports Gradio & Streamlit

---

## 📊 Monitoring After Deployment

Deployment ≠ done.

Track:

* Input distribution drift
* Prediction confidence
* Failure cases
* Latency & throughput

> Real users are the hardest dataset.

---

## 🔄 Iteration Loop

```
Deploy → Observe → Collect Data → Retrain → Redeploy
```

This is where ML systems *compound value*.

---

## ⚠️ Common Deployment Pitfalls

* ❌ Mismatched preprocessing
* ❌ Forgetting `model.eval()`
* ❌ Assuming training accuracy = real accuracy
* ❌ Overly large models for constrained hardware

---

## 🧠 Deployment vs Research Mindset

| Research         | Deployment          |
| ---------------- | ------------------- |
| Accuracy-focused | Reliability-focused |
| Offline metrics  | Online behavior     |
| Clean data       | Messy inputs        |

Both are required to be a strong ML engineer.

---

## 🧩 Extra Curriculum (Revised)

**Model Deployment:** Turning trained models into reliable, scalable systems is an engineering problem, not just ML.

**Git & GitHub:** Enable version control, collaboration, reproducibility, and safe experimentation.

**Gradio:** Rapidly build ML user interfaces and deploy models easily (e.g., Hugging Face Spaces).

**Real-Time Inference:** Deployment targets include edge devices (e.g., Raspberry Pi, microcontrollers), not just servers.

**People + AI Guidebook:** Google’s framework for designing human-centered ML systems and responsible AI.

**TorchScript:** Optimizes PyTorch models for production, often speeding up CPU inference (~2×).

**TorchServe:** A production tool for serving, scaling, and managing multiple PyTorch models.

**Browser Deployment:** Running models in-browser reduces latency by eliminating network round-trips.

---

## 📝 Practice Questions

1. Why must preprocessing be identical between training and deployment?
2. What failures can appear only after deployment?
3. How would you reduce latency without retraining the model?
4. Why is `torch.no_grad()` critical during inference?
5. When would you deploy a smaller, less accurate model?
6. How does deployment enable better dataset creation?
7. What signals tell you a deployed model needs retraining?

---

🔥 **Key Takeaway**: A model that isn’t deployed is just a hypothesis. Deployment turns learning into impact.
