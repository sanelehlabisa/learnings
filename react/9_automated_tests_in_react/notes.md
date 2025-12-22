# Automated Testing in React (Lesson 9)

> **Mindset:** Tests protect your code, your time, and your future self 🛡️
> **Goal:** Learn how automated tests validate React logic without manual clicking.

---

## 🧪 Why Automated Tests?

* Prevent breaking existing features
* Catch bugs early 🐛
* Reduce repetitive manual testing
* Focus on **important edge cases**

> World‑class devs test *what matters*, not everything 😉

---

## ⚙️ Testing Tool: Vitest

### Install

```bash
npm install -D vitest
```

* Fast ⚡
* Modern
* Works great with Vite

---

## 🧰 Core Vitest APIs

### describe() — group tests

```js
describe('Cart logic', () => {
  // tests here
});
```

---

### it() — define a test

```js
it('adds item to cart', () => {
  // test logic
});
```

---

### expect() — assertion

```js
expect(total).toBe(3);
```

* Determines pass ✅ or fail ❌

---

## 🧩 Types of Tests

### Unit Tests

* Test **one small piece** of code
* Fast and focused

```js
expect(add(1, 2)).toBe(3);
```

---

### Integration Tests

* Test **multiple pieces together**
* More realistic behavior

> UI + logic + data flow

---

## 🖥️ Testing React Components

### render()

* Renders a component in test environment

```js
render(<ProductList />);
```

---

### screen

* Query rendered output

```js
screen.getByText('Add to Cart');
```

Common queries:

* `getByText`
* `getByRole`
* `getByTestId`

---

## 🎭 Mocking (IMPORTANT)

### Why Mock?

* Avoid real network calls 🌐❌
* Make tests predictable

---

### Mocking axios

```js
vi.mock('axios');

axios.get.mockResolvedValue({
  data: [{ id: 1, name: 'Item' }]
});
```

* Controls returned data
* Tests frontend logic only

---

## 🧠 Testing Philosophy

* Test **behavior**, not implementation
* Focus on:

  * Edge cases ⚠️
  * Critical paths
* Fewer, better tests > many weak tests

---

## 🧠 Mental Model

* Tests simulate user & system behavior
* Code changes → tests validate safety
* Mocks isolate what you’re testing

---

## ✅ Lesson 9 Summary (TL;DR)

* 🧪 Automated tests prevent regressions
* ⚙️ Vitest is fast and modern
* 🧰 `describe`, `it`, `expect` are core tools
* 🧩 Unit vs Integration tests
* 🖥️ `render` + `screen` test components
* 🎭 Mock APIs like `axios.get`