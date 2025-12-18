# Proper React Setup (Lesson 5)

> **Goal:** Understand the *modern* React setup, project structure, and module system (without focusing on a specific demo app).

---

## 🚀 Why Proper Setup?

* CDN + Babel is great for learning ❌ not for production
* Modern React uses:

  * Build tools
  * Module imports
  * Optimized bundling

> Proper setup = scalability, performance, maintainability ⚛️

---

## 🧰 Creating a React App (CLI)

### Using Vite (recommended 🔥)

```bash
npm create vite@latest my-app
cd my-app
npm install
npm run dev
```

Why Vite?

* ⚡ Super fast dev server
* 📦 Modern ES modules
* 🧠 Minimal configuration

---

### (Alternative) Create React App (legacy but common)

```bash
npx create-react-app my-app
cd my-app
npm start
```

> CRA is slower and heavier, but still good to recognize.

---

## 📁 Project Structure (Conceptual)

```text
src/
 ├─ main.jsx       # entry point
 ├─ App.jsx        # root component
 ├─ components/    # reusable UI pieces
 ├─ styles/        # CSS files
 └─ assets/        # images, icons
```

Key idea:

* **One component per file**
* Keep UI small and reusable

---

## 📦 ES Modules in React

Modern React uses **ES module imports**, not global scripts.

```js
import React from 'react';
import ReactDOM from 'react-dom/client';
```

Benefits:

* Clear dependencies
* Tree-shaking 🌳
* Better tooling support

---

## 📤 Exporting Components

### Default Export (most common)

```jsx
export default function App() {
  return <h1>Hello</h1>;
}
```

```js
import App from './App';
```

---

### Named Export

```jsx
export function Button() {
  return <button>Click</button>;
}
```

```js
import { Button } from './Button';
```

Rule of thumb:

* ✅ Default export → one main thing per file
* ✅ Named exports → multiple utilities/components

---

## 🧩 Importing CSS

```js
import './styles.css';
```

* CSS becomes part of the bundle
* Scoped by convention (not global scripts)

---

## 🧠 JSX Needs Import (Conceptually)

* JSX is transformed into JS during build.
* Build tool handles this automatically.

```jsx
function App() {
  return <div>React</div>;
}
```

> No `<script type="text/babel">` anymore 🎉

---

## ⚙️ Development vs Production

* **Dev** → fast reload, debugging
* **Build** → optimized, minified output

```bash
npm run build
```

---

## 🧠 Mental Model Shift

| Old Way          | Modern Way     |
| ---------------- | -------------- |
| Script tags      | ES imports     |
| Babel in browser | Babel at build |
| One file         | Modular files  |

---

## ✅ Lesson 5 Summary (TL;DR)

* 🚀 Use Vite or CRA for proper React setup
* 📁 Organize code into modules
* 📦 Use ES module imports/exports
* 📤 Default vs named exports matter
* 🎨 CSS is imported into JS
* ⚛️ Build tools handle JSX & optimization