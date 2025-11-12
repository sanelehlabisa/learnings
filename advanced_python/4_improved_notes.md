# 🧩 1. GIL (Global Interpreter Lock)

The **GIL** allows only **one thread** to execute Python **bytecode** at a time, even if you have multiple CPU cores.

**✅ Why it exists:**
- To prevent race conditions when accessing shared objects in memory.

**⚠️ Effect:**
- Multithreading **does not improve speed** for **CPU-bound** tasks.
- It **helps** for IO-bound tasks (like downloading files, reading DBs, APIs).

| Type | Description | Example | Best Tool |
| --- | --- | --- | --- |
| **CPU-bound** | Tasks that use a lot of computation | Video encoding, image processing, math-heavy tasks | multiprocessing |
| **IO-bound**	Tasks that spend time waiting for input/output	Network calls, DB queries, file operations	multithreading

---

# 🧵 2. Multithreading

Threads share the same memory space — lighter, but affected by GIL.

✅ When to Use:

When your program waits (IO-bound tasks).
Example: web scrapers, downloading many files, serving multiple requests.

⚙️ Quick Example
import threading, time, requests

def download(url):
    requests.get(url)

urls = ["https://www.python.org", "https://www.github.com", "https://www.wikipedia.org"]

# Sequential
start = time.time()
for url in urls:
    download(url)
print("Sequential:", time.time() - start)

# Multithreaded
threads = []
start = time.time()
for url in urls:
    t = threading.Thread(target=download, args=(url,))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
print("Multithreaded:", time.time() - start)


🔸 Expect: Threads much faster, because requests are IO-bound.

⚠️ Race Conditions

Two threads modify a shared variable at the same time — results become unpredictable.

import threading, time

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(1000):
        with lock:  # prevent race condition
            counter += 1

threads = [threading.Thread(target=increment) for _ in range(10)]
[t.start() for t in threads]
[t.join() for t in threads]
print("Counter:", counter)


🔹 Use Locks (mutex) to prevent data corruption.
🔹 Be careful of deadlocks — two threads waiting on each other’s locks.s