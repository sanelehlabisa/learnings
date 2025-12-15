# Components & Props (Lesson 2)

> **Goal:** Learn how to split UI into reusable pieces and pass data between them.

---

## 🧩 What is a Component?

* A **user-defined, reusable piece of UI**.
* Implemented as a **JavaScript function**.
* Returns JSX.

```jsx
function ChatInput() {
  return <button>Send</button>;
}
```

> Think: components = building blocks 🧱

---

## 🛠️ Creating a Component

Steps:

1. Declare a **function**.
2. Return JSX.
3. Use it like an HTML tag.

```jsx
<ChatInput />
```

* Component names **must start with a capital letter**.

---

## 📦 What are Props?

* **Props = inputs** passed to components.
* They make components **dynamic and reusable**.

```jsx
<ChatMessage message="Hi" sender="user" />
```

Inside the component:

```jsx
function ChatMessage({ message, sender }) {
  return <p>{message}</p>;
}
```

---

## ✂️ Props Destructuring

Cleaner way to access props:

```jsx
function ChatMessage({ message, sender }) {
  return <p>{message}</p>;
}
```

Instead of:

```js
props.message
props.sender
```

---

## 🔀 Conditional Rendering (Guard Operator)

* Use `&&` to **conditionally show UI**.
* If condition is `true`, JSX renders.

```jsx
{sender === "robot" && <img src="robot.png" />}
```

* No `if` statements inside JSX ❌
* Use expressions instead ✅

---

## 🧠 Example: Chat App Structure

### Components:

* `ChatInput` → input + button
* `ChatMessage` → single message bubble
* `App` → parent component

```jsx
function App() {
  return (
    <>
      <ChatInput />
      <ChatMessage message="Hello" sender="user" />
      <ChatMessage message="Hi!" sender="robot" />
    </>
  );
}
```

---

## 🎯 Key React Ideas in This Lesson

* UI is split into **small components**
* Data flows **top → down** via props
* JSX supports **expressions**, not statements
* Parent component controls layout

---

## ✅ Lesson 2 Summary (TL;DR)

* 🧩 Components = reusable UI pieces
* 📦 Props = data passed into components
* ✂️ Destructuring makes props cleaner
* 🔀 `&&` used for conditional rendering
* 🧠 Components must start with capital letters
* ⚛️ App component is the root