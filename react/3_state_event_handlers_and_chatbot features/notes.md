
# State & Event Handling (Lesson 3)

> **Goal:** Make components interactive by storing data and responding to user actions.

---

## 🧠 What is State?

* **State = component’s internal data**.
* When state changes ➜ React **re-renders** the UI.
* Used for values that **change over time** (input text, counters, lists).

```jsx
const [count, setCount] = React.useState(0);
```

* `count` → current state value
* `setCount` → function to update state

---

## ✂️ Array Destructuring (useState)

* `useState` returns an **array**.
* We destructure it for clean syntax.

```js
const [value, setValue] = React.useState('');
```

Equivalent to:

```js
const stateArray = React.useState('');
const value = stateArray[0];
const setValue = stateArray[1];
```

---

## 🖱️ Event Handling

React uses **camelCase** event names.

### onClick

```jsx
<button onClick={() => setCount(count + 1)}>
  Click
</button>
```

### onChange (inputs)

```jsx
<input 
  value={text}
  onChange={(e) => setText(e.target.value)}
/>
```

* `e` = synthetic event
* Always update state using the setter

---

## 🔁 Rendering Lists with `.map()`

* Used to render **arrays of data**.
* Each item becomes JSX.

```jsx
messages.map((msg, index) => (
  <ChatMessage key={index} message={msg.text} />
));
```

Key points:

* `.map()` returns a **new array**
* Each element needs a `key`

---

## 🔼 State Lifting

* When **multiple components** need the same state.
* Move state to the **closest common parent**.

```jsx
function App() {
  const [messages, setMessages] = React.useState([]);
  return <Chat messages={messages} />;
}
```

* Parent owns state
* Child receives data + setters via props

---

## 🧠 Mental Model

* State lives in **components**
* Events trigger **state updates**
* State updates trigger **re-render**
* Data flows **top → down**

---

## ✅ Lesson 3 Summary (TL;DR)

* 🧠 State stores changing data
* ✂️ `useState` uses array destructuring
* 🖱️ `onClick`, `onChange` handle user input
* 🔁 `.map()` renders lists
* 🔼 Lift state to share it between components
* ⚛️ UI updates automatically on state change
