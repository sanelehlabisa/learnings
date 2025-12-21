# Data Mutation & Requests (Lesson 8)

> **Win moment:** Shorter lesson, same discipline 🏆
> **Goal:** Understand how frontends *change* backend data and how React coordinates side‑effects and navigation.

---

## 🔄 What is Data Mutation?

* **Data mutation = changing backend data**.
* Happens when users:

  * Add items 🛒
  * Update profiles ✏️
  * Delete records 🗑️

> Frontend sends intent → Backend updates data → Frontend refreshes state.

---

## 🌐 HTTP Request Types (Core)

### GET — Read data

```js
axios.get('/api/products');
```

* Fetch data
* No data change

---

### POST — Create data

```js
axios.post('/api/products', newProduct);
```

* Add new resource

---

### PUT / PATCH — Update data

```js
axios.put(`/api/products/${id}`, updatedProduct);
```

* Modify existing data

---

### DELETE — Remove data

```js
axios.delete(`/api/products/${id}`);
```

* Permanently removes data

---

## 🧠 Mental Model (CRUD)

* **C**reate → POST
* **R**ead → GET
* **U**pdate → PUT / PATCH
* **D**elete → DELETE

This maps directly to UI actions.

---

## 🔁 useEffect Dependency Array (IMPORTANT)

Controls **when side effects run**.

```js
useEffect(() => {
  fetchData();
}, []);
```

### Patterns:

* `[]` → run once (on mount)
* `[value]` → run when value changes
* No array → run every render ❌ (usually bad)

> Dependency array = *when* logic executes ⏱️

---

## 🧭 useNavigate (Routing Control)

Used for **programmatic navigation**.

```js
import { useNavigate } from 'react-router-dom';

const navigate = useNavigate();

navigate('/cart');
```

Common use cases:

* Redirect after form submit
* Navigate after login
* Go back after delete

---

## 🪝 Hooks Used So Far (Why They Exist)

### useState 🧠

* Stores UI data
* Triggers re-render

### useEffect 🔄

* Handles side effects
* Syncs UI with backend

### useRef 📌

* Access DOM / persistent values
* No re-render

### useNavigate 🧭

* Control navigation via code
* Decouples UI from routing

> Hooks = small, focused tools ⚛️

---

## 🧠 Big Picture

* UI triggers request
* Backend mutates data
* Frontend updates state
* React re-renders
* Router updates view

---

## ✅ Lesson 8 Summary (TL;DR)

* 🔄 Data mutation changes backend data
* 🌐 GET / POST / PUT / DELETE map to CRUD
* 🔁 Dependency array controls `useEffect`
* 🧭 `useNavigate` handles redirects
* 🪝 Hooks separate logic cleanly