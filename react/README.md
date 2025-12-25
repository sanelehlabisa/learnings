# ⚛️ React 19 Cheat Sheet (Vite + TypeScript + Vitest)

> **Purpose:** A fast, practical reference for building modern React apps with TypeScript, testing, and production-ready tooling.
> **Audience:** Beginners → Advanced developers
> **Stack:** React 19, Vite, TypeScript, Vitest, CSS

---

## 📦 1. Project Setup (Modern Way)

### Create React + TypeScript App (Vite)

```bash
npm create vite@latest my-app -- --template react-ts
cd my-app
npm install
npm run dev
```

**Why Vite?**

* ⚡ Extremely fast dev server
* 🧠 Modern defaults
* 🛠️ Native TypeScript support

---

## 🗂️ 2. Typical Project Structure

```txt
src/
├── components/
│   ├── ChatInput.tsx
│   ├── ChatMessage.tsx
├── hooks/
│   └── useChat.ts
├── types/
│   └── chat.ts
├── tests/
│   └── ChatMessage.test.tsx
├── App.tsx
├── main.tsx
├── index.css
```

---

## 🧩 3. Components (Core Concept)

### Function Component

```tsx
function Button() {
  return <button>Click</button>;
}
```

### Export & Import

```tsx
export function Button() {}
```

```tsx
import { Button } from "./Button";
```

---

## 🧱 4. Props (Typed with Interface ✅)

```ts
interface MessageProps {
  message: string;
  sender: "user" | "robot";
}
```

```tsx
function ChatMessage({ message, sender }: MessageProps) {
  return <div>{message}</div>;
}
```

✔ `interface` is recommended for props
✔ Can live in `types/` folder

---

## 🪝 5. Hooks (Essential)

### useState

```tsx
const [count, setCount] = useState<number>(0);
```

---

### useEffect

```tsx
useEffect(() => {
  fetchData();
}, []); // dependency array controls execution
```

* `[]` → run once
* `[value]` → run when value changes

---

### useRef

```tsx
const inputRef = useRef<HTMLInputElement | null>(null);
```

Used for:

* DOM access
* Mutable values without re-render

---

## 🌍 6. State Management Patterns

### Lifting State Up

```tsx
<App>
  <Chat />
</App>
```

Parent owns state → passes via props

---

### Global State (No Prop Drilling)

* Context API
* LocalStorage (persistence)

```tsx
const ChatContext = createContext(null);
```

---

## 🔁 7. Rendering Lists

```tsx
messages.map(msg => (
  <ChatMessage key={msg.id} {...msg} />
));
```

✔ Always use `key`

---

## 🎯 8. Event Handling

```tsx
<input
  value={text}
  onChange={(e) => setText(e.target.value)}
/>
```

Typed automatically with React events.

---

## 🎨 9. Styling

### CSS File

```tsx
import "./ChatInput.css";
```

### Conditional Classes

```tsx
className={isActive ? "active" : "inactive"}
```

---

## 🌐 10. Data Fetching

### Async / Await

```ts
const response = await fetch("/api/data");
```

### Axios (Optional)

```ts
axios.get("/api/data");
```

---

## 🔄 11. Data Mutation (CRUD)

* `GET` → fetch
* `POST` → create
* `PUT` → update
* `DELETE` → remove

---

## 🧪 12. Testing with Vitest

### Install

```bash
npm install -D vitest @testing-library/react
```

---

### Test File (`*.test.tsx`)

```tsx
import { render, screen } from "@testing-library/react";

it("renders message", () => {
  render(<ChatMessage message="Hi" sender="user" />);
  expect(screen.getByText("Hi")).toBeInTheDocument();
});
```

---

### Run Tests

```bash
npm test
```

---

## 🎭 13. Mocking APIs

```ts
vi.mock("axios");

axios.get.mockResolvedValue({
  data: []
});
```

---

## 🏗️ 14. Build for Production

```bash
npm run build
```

Output:

```txt
dist/
├── index.html
├── assets/
```

✔ Optimized
✔ Static files
✔ Ready for deployment

---

## 🚀 15. Deployment Options

* GitHub Pages (static)
* VPS + Nginx
* Docker + Docker Compose
* Cloud platforms

React build = **HTML + CSS + JS**

---

## ⚡ 16. React 19 & Compiler

* Automatic optimizations
* Fewer unnecessary re-renders
* Less manual memoization

---

## 🧠 17. Advanced (Not Always Covered)

Important concepts:

* Context API
* Error Boundaries
* Code splitting
* Performance profiling
* Accessibility (a11y)
* Server vs UI state
* `useReducer`

---

## 🤖 18. AI as Dev Assistant

AI can help with:

* Boilerplate
* Type generation
* Refactoring
* Debugging

> AI assists — **you design**

---

## ✅ Final Summary

* ⚛️ React is component-based
* 🧩 Props pass data
* 🪝 Hooks manage logic
* 🧠 TypeScript adds safety
* 🧪 Tests protect code
* 🚀 Build → Deploy → Scale

---

## 🏁 Conclusion

This README serves as:

* 📘 Learning guide
* ⚡ Quick reference
* 🧠 Mental model for React 19