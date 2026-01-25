# 📄 Paper Replication

## 🧠 From CNNs → Transformers (Big Picture)

**Linear models**

* Treat inputs independently
* ❌ No spatial or contextual understanding

**CNNs**

* Learn **local spatial patterns** via convolutions
* Strong **inductive bias** (locality + translation invariance)
* ❌ Biased toward nearby features
* ❌ Long-range dependencies are indirect

**Transformers / ViT**

* Treat inputs as a **sequence of vectors**
* Use **self-attention** to relate *any* part of the input to *any other*
* ✅ Global context from the first layer
* ❌ Weaker inductive bias → need more data or pretraining

👉 ViT trades CNN bias for **scale + flexibility**

---

## 🔢 What Is a Transformer (Abstract)

A **Transformer** is a neural architecture that:

* Operates on a **sequence of embeddings**
* Uses **attention instead of convolution or recurrence**
* Learns relationships via **content-based weighting**

> If you can turn data into a sequence of vectors → you can use a Transformer.

---

## 🧩 Core Building Blocks

### 1️⃣ Embeddings

Convert raw data into vectors of fixed size `D`

* **Text**: tokens → embeddings
  `(B, T) → (B, T, D)`
* **Vision (ViT)**: image patches → embeddings
  `(B, C, H, W) → (B, N, D)`
* **Audio**: frames / spectrogram patches → embeddings

---

### 2️⃣ Positional Encoding

Transformers have **no sense of order** by default.

Add position info:
$$
X = X_{embed} + X_{pos}
$$

* Learned (ViT) or sinusoidal (original Transformer)

---

### 3️⃣ Self-Attention (The Core Idea)

Each token asks:

> *“Which other tokens matter most to me?”*

#### Attention equations:

$$
Q = XW_Q,\quad K = XW_K,\quad V = XW_V
$$

$$
\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

**Shapes (example):**

* `X`: `(B, N, D)`
* `Q, K, V`: `(B, N, d_k)`
* Attention map: `(B, N, N)`

---

### 4️⃣ Multi-Head Attention

Instead of *one* attention space → learn **multiple subspaces**

$$
\text{MHA}(X) = \text{Concat}(head_1, \dots, head_h)W_O
$$

* Each head attends differently
* Improves expressiveness and stability

---

### 5️⃣ Feed-Forward Network (FFN)

Applied **independently** to each token:

$$
\text{FFN}(x) = \text{GELU}(xW_1 + b_1)W_2 + b_2
$$

---

### 6️⃣ Residuals + LayerNorm

Every block:

```
x = x + Attention(LN(x))
x = x + FFN(LN(x))
```

* Stabilizes deep training
* Enables gradient flow

---

## 🧱 Transformer Encoder vs Decoder

**Encoder**

* Self-attention only
* Used for: classification, embeddings, ViT

**Decoder**

* Masked self-attention + cross-attention
* Used for: generation (GPT, translation)

👉 **ViT uses encoder-only Transformers**

---

## 🖼️ Vision Transformer (ViT) Architecture

### Step-by-step flow:

1. Image → patches
   `(B, C, H, W) → (B, N, P²·C)`
2. Linear projection → embeddings
   `(B, N, D)`
3. Add positional embeddings
4. Prepend `[CLS]` token
5. Pass through Transformer encoders
6. Use `[CLS]` output for classification

---

### Typical Shapes

* Image: `(B, 3, 224, 224)`
* Patch size: `16×16`
* Tokens: `N = 196 + 1`
* Embedding dim: `D = 768`

---

## 🧠 Why ViT Can Beat CNNs

**Strengths**

* Global receptive field from layer $1$
* Captures long-range relationships
* Scales extremely well with data
* Unified architecture across modalities

**Weaknesses**

* Data-hungry from scratch
* Less built-in spatial bias
* More compute & memory

👉 Transfer learning makes ViT practical 💡

---

## 🔁 Transfer Learning with ViT (Cheat Code)

* Pretrained on **ImageNet-21k / JFT**
* Freeze encoder, train head
* Or fine-tune later blocks

Why it works:

* Attention learns reusable relationships
* Early layers ≈ general visual primitives

---

## 🌍 Transformers Everywhere

| Modality   | Input Shape                  | Models    |
| ---------- | ---------------------------- | --------- |
| Text       | `(B, T)` → `(B, T, D)`       | BERT, GPT |
| Vision     | `(B, C, H, W)` → `(B, N, D)` | ViT, DeiT |
| Audio      | `(B, T, F)` → `(B, N, D)`    | Whisper   |
| Multimodal | mixed                        | CLIP      |

---

## 📐 CNN vs ViT (Summary)

| Aspect      | CNN            | ViT         |
| ----------- | -------------- | ----------- |
| Bias        | Local          | Minimal     |
| Context     | Local → global | Global      |
| Data        | Efficient      | Needs scale |
| Flexibility | Vision-only    | Universal   |
| Transfer    | Good           | Excellent   |

---

## 🧪 What Paper Replication Teaches

* Papers are **systems**, not just models
* Small details matter (patch size, LR, init)
* Scaling laws > hand-crafted tricks
* Reproducing results ≠ copy-paste

---

## 📝 Practice Questions

1. Why does ViT need positional embeddings but CNNs don’t?
2. How does self-attention replace convolution?
3. What does the attention matrix represent geometrically?
4. Why does ViT benefit more from transfer learning than CNNs?
5. What inductive bias do CNNs have that ViT lacks?
6. How would patch size affect model capacity and compute?
7. Why does `[CLS]` work for classification?
8. How would ViT behave on small datasets without pretraining?

---

## 🧩 Extra Curriculum

**ViT PyTorch Models:** The `vit-pytorch` repository (lucidrains) provides clean, research-oriented ViT implementations and variants beyond the original paper.

**TorchVision ViT:** `torchvision.models` includes officially supported, pretrained ViT architectures designed for production-ready transfer learning.

**How Attention Works:** Inputs are embedded into vectors; attention computes pairwise relevance scores to aggregate global context, overcoming locality and long-range dependency limits of RNNs/CNNs.

**Layer Normalization:** Normalizes activations per sample across feature dimensions, improving training stability and convergence in deep transformer stacks.

**Self-Attention:** A mechanism where each token dynamically weights all other tokens in the sequence to build context-aware representations.

**Multi-Head Self-Attention:** Parallel self-attention projections enable the model to capture diverse relational patterns simultaneously.

**“Attention Is All You Need”:** The foundational paper introducing transformers, replacing recurrence and convolution with attention as the core computation.

**Vision Transformer (ViT):** Applies transformers to vision by treating image patches as tokenized sequences, enabling global reasoning over visual inputs.

---