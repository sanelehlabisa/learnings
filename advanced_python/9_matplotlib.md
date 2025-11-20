# 🎨 **Matplotlib — Data Visualization in Python**

Matplotlib is the **core plotting library** used in Python for creating static, animated, and interactive visualizations.

It forms the foundation for many higher-level libraries like **Seaborn** and  **Pandas plotting** .

---

## 📦 **Install**

```bash
pip install matplotlib
```

---

## ✨ **What Matplotlib Does**

* Creates  **line plots** ,  **scatter plots** ,  **histograms** ,  **bar charts** ,  **pie charts** , etc.
* Allows  **full control** : colors, styles, markers, axes, labels, grids.
* Integrates well with **NumPy** &  **Pandas** .
* Works in notebooks, scripts, and GUIs.

---

# 📘 **Main Concepts**

### 1️⃣ **Figure → Axes → Plot Model**

* **Figure** = the overall canvas
* **Axes** = area where data is drawn (one plot)
* **Artist** = actual lines, markers, text, etc.

Shortcut interface:

`plt.plot()` auto-creates a figure + axes.

---

# 📊 **Common Matplotlib Functions**

---

## **1. Creating Figures & Axes**

| Function              | Meaning                          |
| --------------------- | -------------------------------- |
| `plt.figure()`      | Create a new blank figure        |
| `plt.subplots()`    | Create figure + one or more axes |
| `fig.add_subplot()` | Add subplot to existing figure   |
| `plt.close()`       | Close figure                     |

### Example

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [2, 4, 1])
plt.show()
```

# (Produces a simple line plot)

---

## **2. Line Plots (Most Common)**

| Function                          | Description       |
| --------------------------------- | ----------------- |
| `plt.plot(x, y)`                | Basic line plot   |
| `plt.plot(..., marker='o')`     | Add markers       |
| `plt.plot(..., linestyle='--')` | Change line style |
| `plt.plot(..., label='Line A')` | Add legend label  |

### Example

```python
plt.plot([1, 2, 3], [1, 4, 9], marker='o', linestyle='--')
plt.title("Line Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()
```

# (Line with markers & dashed style)

---

## **3. Scatter Plots**

| Function              | Description        |
| --------------------- | ------------------ |
| `plt.scatter(x, y)` | Basic scatter plot |
| `c=`                | Colors             |
| `s=`                | Marker size        |
| `alpha=`            | Transparency       |

### Example

```python
plt.scatter([1,2,3], [5,1,7], s=100, alpha=0.6)
plt.title("Scatter Plot")
plt.show()
```

# (3 scattered points)

---

## **4. Bar Charts**

| Function       | Description      |
| -------------- | ---------------- |
| `plt.bar()`  | Vertical bars    |
| `plt.barh()` | Horizontal bars  |
| `width=`     | Adjust bar width |
| `color=`     | Bar color        |

### Example

```python
plt.bar(["A","B","C"], [4,7,1])
plt.title("Bar Chart")
plt.show()
```

# (Vertical bars A=4, B=7, C=1)

---

## **5. Histograms**

| Function           | Description              |
| ------------------ | ------------------------ |
| `plt.hist(data)` | Create histogram         |
| `bins=`          | Number of buckets        |
| `density=True`   | Normalize to probability |

### Example

```python
import numpy as np
data = np.random.randn(500)
plt.hist(data, bins=20)
plt.title("Histogram")
plt.show()
```

# (Histogram of normal distribution)

---

## **6. Pie Charts**

| Function            | Description      |
| ------------------- | ---------------- |
| `plt.pie(values)` | Simple pie chart |
| `labels=`         | Category names   |
| `autopct=`        | Show % values    |

### Example

```python
plt.pie([20, 30, 50], labels=["A","B","C"], autopct='%1.1f%%')
plt.show()
```

# (Pie chart with 3 slices)

---

## **7. Styling & Customization**

| Feature | Function                          |
| ------- | --------------------------------- |
| Titles  | `plt.title()`                   |
| Labels  | `plt.xlabel()`,`plt.ylabel()` |
| Legends | `plt.legend()`                  |
| Grid    | `plt.grid(True)`                |
| Limits  | `plt.xlim()`,`plt.ylim()`     |

### Example

```python
plt.plot([1,2,3],[3,1,4], label="Data")
plt.title("Styled Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.grid(True)
plt.legend()
plt.show()
```

# (Styled chart with grid + legend)

---

## **8. Subplots (Multiple Plots in One Figure)**

| Function                       | Meaning                |
| ------------------------------ | ---------------------- |
| `plt.subplots(nrows, ncols)` | Grid layout            |
| `ax[i].plot()`               | Plot on each axis      |
| `fig.suptitle()`             | Title for whole figure |

### Example

```python
fig, axs = plt.subplots(1, 2, figsize=(8,4))

axs[0].plot([1,2,3], [2,4,1])
axs[1].scatter([1,2,3],[3,1,5])

fig.suptitle("Two Subplots")
plt.show()
```

# (Left: line plot, Right: scatter)

---

## **9. Saving Figures**

| Function                    | Description      |
| --------------------------- | ---------------- |
| `plt.savefig("plot.png")` | Save plot as PNG |
| `dpi=`                    | Set resolution   |
| `bbox_inches='tight'`     | Clean spacing    |

### Example

```python
plt.plot([1,2,3],[3,2,6])
plt.savefig("lineplot.png", dpi=300)
```
