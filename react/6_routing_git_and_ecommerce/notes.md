# Routing, Git & E‑commerce Foundations (Lesson 6)

> **Goal:** Learn client-side routing, basic Git workflow, and how React projects start scaling into real apps (e‑commerce mindset).

---

## 🧭 Client-Side Routing (React)

### Why Routing?

* Single Page Application (SPA)
* Change **views without reloading** the page
* URL reflects app state

---

## 🧩 React Router (Concept)

Most common routing library in React.

```bash
npm install react-router-dom
```

---

### Basic Router Setup

```jsx
import { BrowserRouter, Routes, Route } from 'react-router-dom';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/products" element={<Products />} />
        <Route path="/cart" element={<Cart />} />
      </Routes>
    </BrowserRouter>
  );
}
```

Key ideas:

* `BrowserRouter` → enables routing
* `Routes` → route container
* `Route` → path → component mapping

---

## 🔗 Navigation with Links

```jsx
import { Link } from 'react-router-dom';

<Link to="/products">Products</Link>
```

* Use `Link`, not `<a>` ❌
* Prevents full page reload

---

## 📦 Pages vs Components

Typical separation:

* `pages/` → routed views (Home, Product, Cart)
* `components/` → reusable UI (Navbar, Card)

> Pages = routes, Components = building blocks 🧱

---

## 🌱 Starting an E‑commerce App (Concepts)

Core features:

* Product list 🛍️
* Product details
* Cart state
* Routing between pages

Mental model:

* Data (products, cart) lives **high in the tree**
* UI reacts to state

---

## 🧠 State & Routing Together

* Routes change **what is shown**
* State controls **what data is shown**

```jsx
<Route path="/product/:id" element={<Product />} />
```

* Dynamic routes via params

---

## 🧬 Git Basics (Workflow)

### Initialize Repo

```bash
git init
```

### Track Changes

```bash
git status
git add .
git commit -m "Initial setup"
```

---

## 🌍 Remote Repository

```bash
git branch -M main
git remote add origin <repo-url>
git push -u origin main
```

Why Git matters:

* Version control
* Safe experimentation
* Collaboration

---

## 🧠 Mental Model

* Routing = navigation logic
* Git = project timeline
* E‑commerce = state + routing + UI

---

## ✅ Lesson 6 Summary (TL;DR)

* 🧭 React Router enables SPA navigation
* 🔗 Use `Link` instead of `<a>`
* 📦 Pages handle routes, components are reusable
* 🛍️ E‑commerce apps are state-driven
* 🧬 Git tracks and protects your progress