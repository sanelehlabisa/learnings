# ⚡ Asyncio

## 🌐 Introduction

**Definition** Asynchronous I/O for highly concurrent Python programs.

**Core Concepts:**
- *Event Loop* Runs coroutines, manages scheduling, switches tasks when they `await`.
- *Coroutine* A special function defined with `async` `def` that can pause with `await`.
- *`async`* Marks a function as asynchronous; it returns a coroutine object, not a value.
- *`await`* Pauses execution until an awaitable finishes.
- *Task* A coroutine scheduled for execution.
- *Future* Represents a result that will be available later.
- *Locks and Syncronization* `asyncio.Lock()` ensures only one coroutine accesses shared data when needed.

**Example Use Cases:**
- Web servers, network clients, message queues, data streaming, sensor polling, chat apps, etc.

**When to use and when not to use *Asyncio*:**
- Use **Asyncio** when dealing with IO-bound tasks, e.g. network requests, reading/writing files, database access, or anything that spends time waiting.
- Avoid **Asyncio** for CPU-bound workloads e.g. image processing, simulations, or large computations that keeps the CPI busy. For those, you can use mutiprocessing to leverage multiple cores or threads if there are shared resources.

---

## 🧪 Exercise 1: Get Familiar with Asyncio Syntax

**Aim:** write a coroutine that prints "Hellow...", and waits for `5` seconds, then print "...world!".

```python
import asyncio
import time


# Note the async keyword
async def my_coroutine(ident):
    print(f"[{ident}] Hello...")
    await asyncio.sleep(5) #  A delay that mimics IO bound
    print(f"[{ident}] ...World!")

loop = asyncio.get_event_loop()   # gets the running event loop or creates one if doesn't exist
start = time.perf_counter() # gets current time in seconds
t1 = loop.create_task(my_coroutine(1))
t2 = loop.create_task(my_coroutine(2))
await t2
time_taken = time.perf_counter() - start
print(f"Time taken {time_taken:.2f} seconds")
```

**Lessons:**
- A coroutine is defined with `async def`.
- `await` pauses the coroutine and lets the event loop run other tasks.
- To run coroutines manually:
    - `loop = asyncio.get_event_loop()`
    - `task = loop.create_task(coro())`
    - `await task`
- Never use **blocking calls** like `time.sleep()` inside async functions.

---

## 🧪 Exercise 2: Wait for Multiple Coroutines to Finish

**Aim:** getting familiar with the `asyncio.gather(...)` to run awaitable objects e.g., coroutine and task until completion.

```python
import asyncio

async def download_file(filename):
    print(f"Starting download of {filename}...")
    await asyncio.sleep(2)  # Simulate download time
    print(f"{filename} downloaded!")

async def main():
    # Run tasks concurrently
    await asyncio.gather(
        download_file("file1.txt"),
        download_file("file2.txt"),
        download_file("file3.txt")
    )

loop = asyncio.get_event_loop()
start = time.perf_counter()

await loop.create_task(main())

time_taken = time.perf_counter() - start
print(f"Time taken {time_taken:.2f} seconds")
```

**Lessons:**
- `asyncio.gather(...)` runs multiple coroutines **concurrently** and waits for all to finish.
- All tasks start immediately.
- If one fails, gather propagates the error by default.

---

## 🧪 Exercise 3: Error Handling

**Aim:** to demonstrate that handled errors is not going to interupt other task's execution.

```python
import asyncio

async def error_prone_task(name, should_fail):
    print(f"Task {name} started")
    await asyncio.sleep(1)
    if should_fail:
        raise ValueError(f"Task {name} encountered an error")
    print(f"Task {name} finished")

async def main():
    tasks = [
        error_prone_task("A", False),
        error_prone_task("B", True),
        error_prone_task("C", False)
    ]
    try:
        await asyncio.gather(*tasks)
    except ValueError as e:
        print(f"Caught an error: {e}")
        return

    print("No error raised")

loop = asyncio.get_event_loop()
await loop.create_task(main())
```

**Lessons:**
- Errors inside gathered tasks bubble up.
- Catch exceptions using try/except around `await asyncio.gather(...)`.
- Other tasks continue running unless the whole gather is cancelled.

---

## Exercise 4: Cancel Tasks

**Aim:** demonstrate how to cancel an `asyncio` task.

```python
mport asyncio
import time

async def slow_task():
    print("Task started...")
    try:
        # Simulate a long operation
        await asyncio.sleep(10)
        print("Task completed!")
    except asyncio.CancelledError:
        # This runs if the task is cancelled
        print("Task was cancelled!")
        raise  # Always re-raise so asyncio marks it as cancelled


# Start the long-running task
task = asyncio.create_task(slow_task())

# Let it run for a short while
await asyncio.sleep(2)

print("Cancelling the task now...")
task.cancel()  # Request cancellation

try:
    await task  # Important: await it to let it clean up properly
except asyncio.CancelledError:
    print("Caught cancellation in main()")
```

**Lessons:**
- Use `task.cancel()` to request cancellation.
- The coroutine must handle `asyncio.CancelledError`.
- You must `await task` after cancellation so it cleans up properly.

---

## Exercise 5: Timeouts

**Aim:** to demonstrate how to set timeout to very long task.

```python
import asyncio

async def slow_task():
    print("Task started...")
    try:
        # Simulate a long operation
        await asyncio.sleep(10)
        print("Task completed!")
    except asyncio.CancelledError:
        # This runs if the task is cancelled
        print("Task was cancelled from wait_for!")
        raise  # Always re-raise so asyncio marks it as cancelled


# Start the long-running task
task = asyncio.create_task(slow_task())


await asyncio.wait_for(task, 2)


print("Done waiting for task...")
```

**Lessons**
- `asyncio.wait_for(task, timeout=X)` cancels a task if it runs longer than X seconds.
- Cancellation triggers a `CancelledError`.

---

## Exercise 6: Benchmark Threading vs Asyncio

**Aim:** demonstrate that `asyncio` is better that `threads` in I/O-bound tasks like donwloading files.

```python
import time
import threading
import requests

# delay_url = "https://httpbin.org/delay/2"
delay_url = "https://google.com"
concurrent_request = 1000

def download(index):
    print(f"[{time.time()}] [{index}] Downloading {delay_url}")
    response = requests.get(delay_url)
    print(f"[{time.time()}] [{index}] Done : {delay_url}")

def threaded_download():
    threads = []
    for i in range(concurrent_request):
        t = threading.Thread(target=download, args=(i,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

start = time.perf_counter()
threaded_download()
time_taken = time.perf_counter() - start
print(f"Threaded version took {time_taken:.2f} seconds")
```

```python
import asyncio
import aiohttp
import time

delay_url = "https://google.com"
concurrent_request = 1000

async def download(session, index):
    print(f"[{time.time()}] [{index}] Downloading {delay_url}")
    async with session.get(delay_url) as response:
        await response.text()
    print(f"[{time.time()}] [{index}] Done: {delay_url}")

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [asyncio.create_task(download(session, i)) for i in range(concurrent_request)]
        await asyncio.gather(*tasks)

start = time.perf_counter()
await main()
time_taken = time.perf_counter() - start
print(f"Asyncio version took {time_taken:.2f} seconds")
```

**Lessons:**
- Advantages of `asyncio` over `threads`.
    - Cheaper *context switching* (no OS-level switching).
    - Lower *memory usage* (no stack per thread).
    - Fewer *race conditions* (single-threaded).
    - Made for *high-volume network I/O*
    - *Lightweight* → thousands of tasks possible

---

## Exercise 7: Futures

**Aim:** demonstrate how to use the `future` to keep track of evental results of an `async` operation.

```python
import asyncio

async def waiter(fut, name):
    print(f"[{name}] Waiting for the future...")
    result = await fut  # Suspends here until the future is resolved
    print(f"[{name}] Got the result:", result)

async def main():
    loop = asyncio.get_event_loop()
    fut = loop.create_future()

    # Create multiple waiters
    t1 = asyncio.create_task(waiter(fut, "Alice"))
    t2 = asyncio.create_task(waiter(fut, "Bob"))

    delay = 7
    print(f"Simulating work for {delay} seconds...")
    await asyncio.sleep(delay)

    fut.set_result("Pizza is ready!")

    try:
        # Apply timeout to the entire gather operation
        results = await asyncio.wait_for(
            asyncio.gather(t1, t2),
            timeout=5
        )
    except asyncio.TimeoutError:
        print("Timeout: Not all tasks completed in time!")

await main()
```

**Lessons:**
- A **Future** is a low-level building block used by tasks.
- Multiple coroutines can `await` the same future.
- `future.set_result(value)` resolves the future and wakes all waiters.

---

## Exercise 8: Locks

**Aim:** to demonstrate why it's hard to encounter racing conditions in `asyncio`.

```python
import asyncio
import random

# Shared resource
counter = 0
lock = asyncio.Lock()

async def safe_increment(name):
    global counter
    for _ in range(100):
        # async with lock:  # only one task enters here at a time
        await asyncio.sleep(random.random() * 0.01)
        current = counter
        await asyncio.sleep(0.0005)  # developer has fine control of when you yield control back to event loop
        counter = current + 1
        # outside the lock, other tasks can run
        await asyncio.sleep(0.001)

async def main():
    tasks = [asyncio.create_task(safe_increment("A")),
             asyncio.create_task(safe_increment("B"))]
    await asyncio.gather(*tasks)
    print(f"Final counter = {counter}")

await main()
```

**Lessons:**
- Even though AsyncIO is single-threaded, tasks may yield while accessing shared resources.
- Race conditions **can** still happen if yields occur in between operations.
- Use `asyncio.Lock()` to ensure exclusive access when necessary.

---

## Exercise 9: Handling Blocking Operations in Event Loops

- **Aim:** demonstrate how to apply `asyncio` in cases where there are both blocking and non-blocking a.k.a I/O-bound task.

```python
import asyncio
import time


# --- Simulated blocking operation ---
def blocking_cpu_operation(task_id):
    print(f"[Task {task_id}] Start blocking operation (in thread)")
    time.sleep(3)           # CPU delay
    print(f"[Task {task_id}] Done")
    return f"result from task {task_id}"

async def another_coroutine_operation(task_id):
    print(f"[Task {task_id}] Start async task")
    await asyncio.sleep(3)  # IO delay
    print(f"[Task {task_id}] Done")
    return f"result from task {task_id}"

async def main():
    loop = asyncio.get_running_loop()
    start = time.perf_counter()

    # Create tasks
    cpu_task = loop.run_in_executor(None, blocking_cpu_operation, 1) # None uses default threadpool
    # cpu_task = loop.create_task(blocking_cpu_operation(1))
    io_task = loop.create_task(another_coroutine_operation(2))

    # Wait for all to complete
    results = await asyncio.gather(cpu_task, io_task)

    elapsed = time.perf_counter() - start
    print(f"\nAll tasks complete in {elapsed:.2f} seconds")
    print("Results:", results)


await main()
```

**Lessons:**
- CPU-bound or blocking functions freeze the event loop.
- Use `loop.run_in_executor(...)` to push blocking operations to a thread pool.
- Lets CPU tasks and async tasks run together cleanly.

---

## 🧠 Summary

| Topic            | Key Idea                            | When Used                        | Important API              |
| ---------------- | ----------------------------------- | -------------------------------- | -------------------------- |
| **Coroutines**   | Async functions that can pause      | Async tasks                      | `async def`, `await`       |
| **Event Loop**   | Scheduler for async tasks           | Always running during async code | `asyncio.get_event_loop()` |
| **Tasks**        | Wrapped coroutines executed by loop | Run multiple coroutines          | `asyncio.create_task()`    |
| **Gather**       | Run many coroutines concurrently    | Bulk async calls                 | `asyncio.gather()`         |
| **Timeouts**     | Limit task execution time           | Slow/dangling tasks              | `asyncio.wait_for()`       |
| **Cancellation** | Stop a task mid-execution           | Cleanup, shutdown                | `task.cancel()`            |
| **Futures**      | Represent results that come later   | Signaling, multi-wait            | `future.set_result()`      |
| **Locks**        | Protect shared resources            | Avoid race conditions            | `asyncio.Lock()`           |
| **Executor**     | Run blocking functions              | CPU-heavy or file ops            | `loop.run_in_executor()`   |
