# CSS & Hooks in React (Lesson 4)

> **Goal:** Style React components and understand the most common hooks used in real apps.

---

## 🎨 CSS in React (Basics)

### Adding a CSS File

* CSS is linked **normally**, just like classic HTML.

```html
<link rel="stylesheet" href="styles.css" />
```

* Class names are added using `className` (not `class`).

```jsx
<div className="chat-container">Hello</div>
```

---

## 🔀 Conditional Styling (Ternary Operator)

* Use ternary operator for **dynamic styles**.

```jsx
<div className={isUser ? 'user-msg' : 'robot-msg'}>
  {message}
</div>
```

* Works well for themes, active states, visibility, etc.

---

## 📐 Flexbox (Quick Reminder)

Used heavily in React layouts.

```css
.container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

Common uses:

* Chat layouts 💬
* Navigation bars
* Button alignment

---

## 🪝 What are Hooks?

* Hooks are **functions** that let components use React features.
* Only work in **function components**.
* Must be called at the **top level**.

> Hooks = reusable logic without classes ⚛️

---

## 🧠 useState

* Stores **component state**.
* Triggers re-render on update.

```jsx
const [count, setCount] = React.useState(0);
```

```jsx
<button onClick={() => setCount(count + 1)}>
  {count}
</button>
```

Use cases:

* Counters
* Form inputs
* Toggle UI

---

## 🔄 useEffect

* Runs **side effects**.
* Executes after render.

```jsx
React.useEffect(() => {
  console.log('Component rendered');
}, []);
```

Patterns:

* `[]` → run once (on mount)
* `[value]` → run when value changes
* No array → run on every render

Use cases:

* Fetch data 🌐
* Timers ⏱️
* Subscriptions

---

## 📌 useRef (IMPORTANT)

* Stores a **mutable value** that does NOT cause re-render.
* Commonly used to access DOM elements.

```jsx
const inputRef = React.useRef(null);
```

```jsx
<input ref={inputRef} />
<button onClick={() => inputRef.current.focus()}>
  Focus Input
</button>
```

Key points:

* `.current` holds the value
* Value persists between renders
* Updating ref does NOT re-render

Use cases:

* Focus inputs ✍️
* Measure elements
* Store previous values

---

## 🧠 Mental Model

* CSS controls **appearance**
* State controls **data**
* Effects control **side behavior**
* Refs control **imperative access**

---

## ✅ Lesson 4 Summary (TL;DR)

* 🎨 Use `className` to style React components
* 🔀 Ternary operator for conditional styles
* 📐 Flexbox for layout
* 🧠 `useState` → reactive data
* 🔄 `useEffect` → side effects
* 📌 `useRef` → DOM access & persistent values