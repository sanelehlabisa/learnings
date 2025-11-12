# 🧠 Concurrency vs Parallelism

| Concept         | Meaning                                                          | Python Tool       |
| --------------- | ---------------------------------------------------------------- | ----------------- |
| **Concurrency** | Multiple tasks *appear* to run at once by interleaving execution | Threads / asyncio |
| **Parallelism** | Multiple tasks *actually* run simultaneously on different CPUs   | Multiprocessing   |

---

# ⚙️ The GIL (Global Interpreter Lock)

- Only **one thread** can execute **Python bytecode** at a time.
- **Why:** Protects shared memory (reference counting).
- **Impact:**
    - Threads are **great for I/O-bound** tasks (waiting for network, files, etc).
    - Threads are **useless for CPU-bound** tasks (e.g., heavy computation).
    - Use **multiprocessing** to bypass GIL.

---

# 🧵 Multithreading

Threads share memory → lightweight, but must use locks for safety.

**Common Thread Tools**
| Tool                         | Purpose                       |
| ---------------------------- | ----------------------------- |
| `threading.Thread()`         | Create/start threads          |
| `.start()` / `.join()`       | Begin and wait for completion |
| `threading.Lock()`           | Prevent race conditions       |
| `threading.Event()`          | Thread-safe signaling         |
| `threading.Semaphore()`      | Limit concurrent access       |
| `threading.Timer()`          | Delay execution               |
| `threading.current_thread()` | Get current thread info       |

---

**Pattern:**
```python
import threading

def worker(x):
    print(f"Processing {x}")

t = threading.Thread(target=worker, args=(10,))
t.start()
t.join()
```

**Use Case:**
- ✅ I/O-bound: web requests, file reads, sockets
- ⚠️ Protect shared variables with Lock

---

# 💥 Race Conditions & Deadlocks

- **Race condition:** Two threads modify the same variable simultaneously → inconsistent state.
→ fix with `Lock()`.
- **Deadlock:** Two threads wait forever for each other’s locks.
→ fix with **lock hierarchy** or `threading.RLock()` (re-entrant lock).

---

# 🧮 Multiprocessing

Each process = independent interpreter → **no GIL issue**.
Perfect for **CPU-bound** work (math, image, ML tasks).

**Common Process Tools**

| Tool                          | Purpose                          |
| ----------------------------- | -------------------------------- |
| `multiprocessing.Process()`   | Create process                   |
| `Process.start()` / `.join()` | Run and wait                     |
| `Queue`, `Pipe`               | Communication                    |
| `Value`, `Array`              | Shared memory                    |
| `Lock()`                      | Synchronization                  |
| `Pool()`                      | Manage multiple processes easily |

**Example:**
```py
from multiprocessing import Process

def work(x):
    print(f"Square: {x*x}")

p = Process(target=work, args=(5,))
p.start()
p.join()
```

---

# 🔗 Inter-Process Communication (IPC)

- **Pipe:** two-way communication between two processes.
- **Queue:** multiple producers/consumers (like a thread-safe FIFO).
- **Value/Array:** share small pieces of memory directly.
Use `Lock()` to avoid corruption.

---

# 🧩 Pooling

`multiprocessing.Pool` abstracts away manual process creation — ideal for data-parallel tasks.
```py
from multiprocessing import Pool

def square(x): return x*x

with Pool(4) as pool:
    results = pool.map(square, range(8))
print(results)
```

- ✅ Auto-balances load across cores
- ✅ Manages worker lifecycle

---

# ⚡ Performance Rules of Thumb

| Task Type                     | Best Tool                        | Why                            |
| ----------------------------- | -------------------------------- | ------------------------------ |
| CPU-bound (heavy computation) | `multiprocessing`                | Bypasses GIL, true parallelism |
| I/O-bound (network, file, DB) | `threading`                      | Overlaps waiting time          |
| Async networking              | `asyncio`                        | Event loop-based concurrency   |
| Mix of CPU + I/O              | Hybrid (`thread + process pool`) | Combine strengths              |

---

# 🚀 Modern Alternatives

| Library                                | Description                                                                          |
| -------------------------------------- | ------------------------------------------------------------------------------------ |
| `concurrent.futures`                   | High-level API for threads & processes (`ThreadPoolExecutor`, `ProcessPoolExecutor`) |
| `asyncio`                              | Single-threaded cooperative multitasking (async/await)                               |
| `joblib`                               | Simple parallel loops, used in ML                                                    |
| `ray`, `dask`, `multiprocessing.dummy` | Distributed or drop-in concurrency tools                                             |

**Example:**
```py
from concurrent.futures import ThreadPoolExecutor

def fetch(url): ...
with ThreadPoolExecutor(max_workers=5) as ex:
    ex.map(fetch, urls)
```

---

# 🔍 Summary Table

| Feature             | Threading               | Multiprocessing |
| ------------------- | ----------------------- | --------------- |
| Memory space        | Shared                  | Separate        |
| Communication       | Shared vars (need lock) | Queues, Pipes   |
| GIL impact          | Yes                     | No              |
| Overhead            | Low                     | High            |
| Ideal for           | I/O-bound               | CPU-bound       |
| Start speed         | Fast                    | Slow            |
| Shared state safety | Risky                   | Safe            |
