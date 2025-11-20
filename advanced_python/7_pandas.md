# 🐼 Data Analysis in Python — Pandas

## 📘 What is Pandas?

Pandas is a fast, flexible library built on NumPy for:

* Data cleaning
* Data transformation
* Table-like (Excel-style) operations
* Working with CSV/Excel/JSON/SQL files
* Handling missing data

**Install**

```bash
pip install pandas
```

**Import**

```python
import pandas as pd
```

---

## 📦 Creating Series & DataFrames

| Method            | Description       | Example                      |
| ----------------- | ----------------- | ---------------------------- |
| `pd.Series()`     | 1-D labeled data  | `pd.Series([10,20,30])`      |
| `pd.DataFrame()`  | 2-D labeled table | `pd.DataFrame({...})`        |
| `pd.read_csv()`   | Load CSV          | `pd.read_csv("file.csv")`    |
| `pd.read_excel()` | Load Excel        | `pd.read_excel("file.xlsx")` |
| `pd.read_json()`  | Load JSON         | `pd.read_json("data.json")`  |

### Example

```python
df = pd.DataFrame({"A":[1,2], "B":[3,4]})
df
#    A  B
# 0  1  3
# 1  2  4
```

---

## 🔍 Viewing & Inspecting Data

| Command         | Description           |
| --------------- | --------------------- |
| `df.head()`     | First rows            |
| `df.tail()`     | Last rows             |
| `df.info()`     | Column types + memory |
| `df.describe()` | Summary stats         |
| `df.shape`      | Rows, columns         |
| `df.columns`    | Column names          |
| `df.index`      | Index info            |

### Example

```python
df.head(2)
# First 2 rows
```

---

## 🎯 Selecting & Filtering Data

| Operation           | Code                           |
| ------------------- | ------------------------------ |
| Column              | `df["col"]` or `df.col`        |
| Multiple columns    | `df[["A","B"]]`                |
| Row by index        | `df.loc[0]`                    |
| Row by position     | `df.iloc[0]`                   |
| Condition           | `df[df["A"] > 5]`              |
| Multiple conditions | `df[(df.A > 5) & (df.B < 10)]` |

### Example

```python
df[df.A > 1]
#    A  B
# 1  2  4
```

---

## 🔧 Modifying Data

| Method            | Description         |
| ----------------- | ------------------- |
| `df["col"] = ...` | Add/update column   |
| `df.drop()`       | Remove columns/rows |
| `df.rename()`     | Rename columns      |
| `df.replace()`    | Replace values      |
| `df.astype()`     | Change datatype     |

### Example

```python
df["C"] = df.A + df.B
df
#    A  B  C
# 0  1  3  4
# 1  2  4  6
```

---

## 🧹 Handling Missing Data

| Method             | Description      |
| ------------------ | ---------------- |
| `df.isna()`        | Check missing    |
| `df.fillna()`      | Fill missing     |
| `df.dropna()`      | Remove missing   |
| `df.interpolate()` | Estimate missing |

### Example

```python
df.fillna(0)
# fills all NaN with 0
```

---

## 📊 Grouping & Aggregation

| Operation             | Code                            |
| --------------------- | ------------------------------- |
| Group                 | `df.groupby("col")`             |
| Aggregation           | `.sum()`, `.mean()`, `.count()` |
| Multiple aggregations | `.agg({"A":"sum","B":"mean"})`  |

### Example

```python
df.groupby("A").sum()
# sums rows grouped by A
```

---

## 🔁 Merging, Joining, Concatenating

| Method        | Description                      |
| ------------- | -------------------------------- |
| `pd.concat()` | Stack DF vertically/horizontally |
| `pd.merge()`  | SQL-style join                   |
| `df.join()`   | Join by index                    |

### Example

```python
pd.concat([df, df])
# doubles the table
```

---

## 📐 Sorting

| Method             | Description       |
| ------------------ | ----------------- |
| `df.sort_values()` | Sort by column    |
| `df.sort_index()`  | Sort by row index |

### Example

```python
df.sort_values("B")
```

---

## 🧮 Statistics & Math

| Method              | Description         |
| ------------------- | ------------------- |
| `df.sum()`          | Column-wise sum     |
| `df.mean()`         | Column-wise average |
| `df.std()`          | Standard deviation  |
| `df.corr()`         | Correlation matrix  |
| `df.value_counts()` | Frequency count     |

### Example

```python
df["A"].value_counts()
```

---

## 💾 Exporting Data

| Method          | Description   |
| --------------- | ------------- |
| `df.to_csv()`   | Save as CSV   |
| `df.to_excel()` | Save as Excel |
| `df.to_json()`  | Save as JSON  |

### Example

```python
df.to_csv("out.csv", index=False)
```

---

## 💡 Tip

Use:

```python
help(pd.DataFrame)
help(df.method_name)
```

to explore more options.

