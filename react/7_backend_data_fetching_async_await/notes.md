# Backend, Data Fetching & Async (Lesson 7)

> **Reflection:** This was a long lesson—and you stayed committed. That’s discipline 💪. Your future self *will* thank you.

> **Goal:** Understand how React talks to a backend and handles asynchronous data—*concepts over project details*.

---

## 🖥️ What is the Backend?

* Backend **manages data and business logic**.
* Typically responsible for:

  * Databases 🗄️
  * APIs 🌐
  * Authentication 🔐

> Frontend asks → Backend responds.

---

## 🌐 Data Fetching (Frontend ↔ Backend)

* Frontend fetches data from backend APIs.
* Data usually returned as **JSON**.

```js
fetch('/api/products')
```

* Data fetching is **asynchronous**.

---

## 📦 Axios (HTTP Client)

* Axios is a popular library for making HTTP requests.
* Cleaner than `fetch`.

```bash
npm install axios
```

```js
import axios from 'axios';

const response = await axios.get('/api/products');
setProducts(response.data);
```

Why Axios?

* Automatic JSON parsing
* Cleaner syntax
* Better error handling

---

## ⏳ Async & Await

* Used to write async code **like synchronous code**.

```js
async function loadData() {
  const response = await axios.get('/api/products');
  setProducts(response.data);
}
```

Key ideas:

* `async` → function returns a promise
* `await` → pause until promise resolves
* Makes code easier to read 🧠

---

## 🔄 Async Data + State

* Data from backend is stored in **state**.
* When data arrives → UI re-renders.

```js
const [products, setProducts] = useState([]);
```

---

## 🔁 useEffect for Data Fetching

* Side effects (like API calls) belong in `useEffect`.

```js
useEffect(() => {
  loadData();
}, []);
```

* `[]` ensures fetch runs **once on mount**.

---

## 🧩 Component Decomposition

* Large UI broken into **small components**.
* Each component has **one responsibility**.

Examples:

* ProductList
* ProductCard
* CartSummary

> Small components = easier thinking 🧠

---

## 🧱 Using Full Fragments

* React fragments avoid unnecessary wrapper elements.

```jsx
<>
  <Header />
  <Main />
</>
```

* Keeps DOM clean

---

## 🧠 Related Concepts (Important)

* API = contract between frontend & backend
* Network requests can **fail** ❗
* UI should handle loading states
* Backend is usually **stateless** per request

---

## 🧠 Mental Model

* Backend = data source
* Frontend = data consumer
* Async code = waiting for reality ⏳
* State updates = UI updates

---

## ✅ Lesson 7 Summary (TL;DR)

* 🖥️ Backend manages data
* 🌐 Frontend fetches data via APIs
* 📦 Axios simplifies HTTP requests
* ⏳ `async/await` makes async readable
* 🔄 Data stored in state triggers re-render
* 🧩 Components should stay small & focused