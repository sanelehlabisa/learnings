# React Basics (Lesson 1)

> **Goal:** Build a solid foundation of React using the *classic / older setup* (CDN + Babel) to understand core ideas before modern tooling.

---

## 🧠 What is React?

* A **JavaScript UI library** for building user interfaces.
* Focuses on **components** and **declarative rendering**.
* You describe *what* the UI should look like, React handles *how* to update the DOM.
* Uses a **virtual DOM** to efficiently update the real DOM.

> Think of React as: *UI = f(state)*.

---

## 📦 How React is Added to HTML (CDN way)

This is the **old-school / learning-friendly** way (no bundlers yet).

### 1️⃣ Core React library

```html
<script src="https://unpkg.com/supersimpledev@8.6.4/react.js"></script>
```

* Provides `React` APIs.
* Lets us define elements and components.

### 2️⃣ React DOM

```html
<script src="https://unpkg.com/supersimpledev@8.6.4/react-dom.js"></script>
```

* Responsible for rendering React elements **into the browser DOM**.
* Bridge between React and HTML.

---

## ✨ What is JSX?

* **JSX = JavaScript + XML-like syntax**.
* Lets us write HTML-like code inside JavaScript.

```jsx
const element = <h1>Hello React</h1>;
```

### Key points:

* JSX is **not valid JavaScript**.
* Browsers **cannot run JSX directly**.
* JSX makes UI code more **readable and expressive**.

---

## 🔄 What is Babel?

* A **JavaScript compiler / transpiler**.
* Converts JSX → plain JavaScript.

```html
<script src="https://unpkg.com/supersimpledev/babel.js"></script>
```

### Why we need it:

* Browser understands JS, **not JSX**.
* Babel runs in the browser (for learning only ⚠️).

```html
<script type="text/babel">
  const el = <p>Hello</p>;
</script>
```

> In production, Babel runs during build time, **not in the browser**.

---

## 🧪 JSX Rules (from exercises)

* Must return **one parent element**.
* JavaScript expressions go inside `{}`.
* You can embed calculations, variables, and expressions.

```jsx
<p>2 + 2 = {2 + 2}</p>
```

✅ Expressions allowed
❌ Statements (`if`, `for`) not allowed directly

---

## 🧩 Rendering with ReactDOM

### Target container

```html
<div class="js-container"></div>
```

```js
const container = document.querySelector('.js-container');
ReactDOM.createRoot(container).render(element);
```

* `createRoot` creates a React root.
* `.render()` injects React elements into the DOM.

---

## 📘 Full Example (Lesson Code)

```html
<!DOCTYPE html>
<html>
  <head>
    <title>React Basics</title>
  </head>
  <body>
    <div class="js-container"></div>

    <!-- React -->
    <script src="https://unpkg.com/supersimpledev/react.js"></script>
    <script src="https://unpkg.com/supersimpledev/react-dom.js"></script>

    <!-- Babel -->
    <script src="https://unpkg.com/supersimpledev/babel.js"></script>

    <script type="text/babel">
      const button = <button>Click me!</button>;
      const paragraph = <p>This is a paragraph</p>;

      const div = (
        <div>
          <button>Click me!</button>
          <p>This is a paragraph {2 + 2}</p>
        </div>
      );

      const container = document.querySelector('.js-container');
      ReactDOM.createRoot(container).render(div);
    </script>
  </body>
</html>
```

---

## 📝 Mental Model (Important)

* JSX → Babel → JavaScript
* React elements are **objects**, not HTML strings
* React updates UI **by re-rendering**, not manual DOM manipulation

---

## ✅ Lesson 1 Summary (TL;DR)

* ⚛️ React is a UI library for building interfaces
* 📄 React + ReactDOM added via `<script>` tags
* ✨ JSX makes UI code readable
* 🔄 Babel converts JSX to JavaScript
* 🎯 `ReactDOM.createRoot(...).render(...)` displays UI
* 🧠 `{}` lets you embed JS expressions in JSX