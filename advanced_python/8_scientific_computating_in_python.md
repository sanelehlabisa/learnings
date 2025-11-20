# 🔬 Scientific Computing in Python — SciPy

## 📘 What is SciPy?

SciPy is a collection of **scientific and technical computing** tools built on top of NumPy.
It provides ready-made functions for:

* Optimization
* Statistics
* Signal processing
* Linear algebra
* Integration
* Interpolation
* FFT, sparse matrices, clustering, etc.

**Install**

```bash
pip install scipy
```

**Import**

```python
import scipy
from scipy import stats, optimize, integrate, linalg, signal
```

---

## 🧮 1. Linear Algebra (scipy.linalg)

| Method               | Description                  |
| -------------------- | ---------------------------- |
| `linalg.inv(A)`      | Matrix inverse               |
| `linalg.det(A)`      | Determinant                  |
| `linalg.eig(A)`      | Eigenvalues/eigenvectors     |
| `linalg.solve(A, b)` | Solve linear system          |
| `linalg.norm(A)`     | Vector/matrix norm           |
| `linalg.svd(A)`      | Singular Value Decomposition |

### Example

```python
import numpy as np
from scipy import linalg

A = np.array([[3,1],[2,4]])
linalg.det(A)          # 10.0
linalg.solve(A, [9,8]) # [2.  1.5]
```

---

## 🧪 2. Optimization (scipy.optimize)

| Method                 | Description               |
| ---------------------- | ------------------------- |
| `optimize.minimize()`  | Minimize general function |
| `optimize.curve_fit()` | Fit parameters to data    |
| `optimize.root()`      | Solve equations for roots |
| `optimize.fminbound()` | Minimize on an interval   |

### Example

```python
from scipy import optimize

f = lambda x: (x-3)**2
optimize.minimize(f, x0=10).x
# array([3.])
```

---

## 📈 3. Statistics (scipy.stats)

| Method / Feature                    | Description               |
| ----------------------------------- | ------------------------- |
| `stats.mean()` / `stats.median()`   | Basic stats               |
| `stats.mode()`                      | Most frequent value       |
| `stats.norm`, `stats.uniform`, etc. | Probability distributions |
| `stats.ttest_ind()`                 | T-test (two samples)      |
| `stats.ttest_rel()`                 | Paired T-test             |
| `stats.chi2_contingency()`          | Chi-square test           |
| `stats.pearsonr()`                  | Correlation               |
| `stats.zscore()`                    | Standard scores           |

### Example

```python
from scipy import stats

data = [10,11,9,12,10]
stats.zscore(data)
# array([-0.267,  0.802, -1.337,  1.871, -1.069])
```

---

## 📉 4. Integration & Differential Equations (scipy.integrate)

| Method                  | Description               |
| ----------------------- | ------------------------- |
| `integrate.quad()`      | Integrate single function |
| `integrate.dblquad()`   | Double integral           |
| `integrate.solve_ivp()` | Solve ODE systems         |
| `integrate.trapz()`     | Trapezoid rule            |
| `integrate.simps()`     | Simpson’s rule            |

### Example

```python
import numpy as np
from scipy.integrate import quad

quad(lambda x: x**2, 0, 3)
# (9.0, error_estimate)
```

---

## 📐 5. Interpolation (scipy.interpolate)

| Method                             | Description              |
| ---------------------------------- | ------------------------ |
| `interpolate.interp1d()`           | 1D interpolation         |
| `interpolate.interp2d()`           | 2D interpolation         |
| `interpolate.griddata()`           | Grid-based interpolation |
| `interpolate.splrep()` / `splev()` | Spline interpolation     |

### Example

```python
from scipy.interpolate import interp1d

x = [0,1,2]
y = [0,2,4]
f = interp1d(x, y)

float(f(1.5))  # 3.0
```

---

## 🎛️ 6. Signal Processing (scipy.signal)

| Method                 | Description          |
| ---------------------- | -------------------- |
| `signal.convolve()`    | Convolution          |
| `signal.correlate()`   | Correlation          |
| `signal.spectrogram()` | Spectrogram          |
| `signal.butter()`      | Butterworth filter   |
| `signal.filtfilt()`    | Zero-phase filtering |
| `signal.find_peaks()`  | Peak detection       |

### Example

```python
from scipy.signal import find_peaks

data = [0,1,3,7,3,1,0]
find_peaks(data)
# (array([3]), {})
```

---

## ⚡ 7. FFT — Fast Fourier Transform (scipy.fft)

| Method          | Description    |
| --------------- | -------------- |
| `fft.fft()`     | Forward FFT    |
| `fft.ifft()`    | Inverse FFT    |
| `fft.fftfreq()` | Frequency bins |
| `fft.rfft()`    | Real FFT       |

### Example

```python
from scipy import fft

fft.fft([1,2,3,4])
# array of frequency domain values
```

---

## 🌲 8. Sparse Matrices (scipy.sparse)

| Method                | Description           |
| --------------------- | --------------------- |
| `sparse.csr_matrix()` | Compressed row matrix |
| `sparse.csc_matrix()` | Column format         |
| `sparse.lil_matrix()` | List-of-lists         |
| `sparse.save_npz()`   | Save sparse matrix    |
| `sparse.load_npz()`   | Load sparse matrix    |

### Example

```python
from scipy.sparse import csr_matrix
csr_matrix([[0,0,5],[0,1,0]])
```

---

## 💡 Tip

Use:

```python
help(scipy.module.method)
```

to explore full arguments and options.