# Concurrency in Python: From Computer Architecture to Expert-Level Mastery

> A self-contained guide that takes you from how a CPU works to writing production-grade concurrent Python. Abstract, direct, and flows nicely — with code.

---

## Table of Contents

1. [Computer Architecture: The Foundation](#1-computer-architecture-the-foundation)
2. [How Programs Live in Memory](#2-how-programs-live-in-memory)
3. [What is Concurrency vs Parallelism?](#3-what-is-concurrency-vs-parallelism)
4. [IO-Bound vs CPU-Bound Tasks](#4-io-bound-vs-cpu-bound-tasks)
5. [Processes and Threads: OS Perspective](#5-processes-and-threads-os-perspective)
6. [Thread-Based Concurrency in Python](#6-thread-based-concurrency-in-python)
7. [The Global Interpreter Lock (GIL)](#7-the-global-interpreter-lock-gil)
8. [Thread Synchronisation Primitives](#8-thread-synchronisation-primitives)
9. [Process-Based Concurrency in Python](#9-process-based-concurrency-in-python)
10. [Inter-Process Communication (IPC)](#10-inter-process-communication-ipc)
11. [Asynchronous Programming with asyncio](#11-asynchronous-programming-with-asyncio)
12. [Decision Guide: Threads vs Processes vs asyncio](#12-decision-guide-threads-vs-processes-vs-asyncio)
13. [Profiling: Identifying IO-Bound vs CPU-Bound Code](#13-profiling-identifying-io-bound-vs-cpu-bound-code)
14. [Your Questions Answered](#14-your-questions-answered)

---

## 1. Computer Architecture: The Foundation

To understand concurrency, you must first understand what a CPU actually does — and what it cannot do simultaneously.

### 1.1 The Basic Building Blocks

A modern computer has several key components that interact to execute your code:

**CPU (Central Processing Unit)**
The brain. It fetches instructions from memory, decodes them, executes them, and writes results back. It does this billions of times per second.

**ALU (Arithmetic Logic Unit)**
The part of the CPU that performs actual computation — addition, subtraction, comparison, bitwise operations. When you do `x = a + b`, the ALU is what runs. If your program exercises the ALU heavily, it is **CPU-bound**.

**Registers**
Tiny, ultra-fast storage inside the CPU itself. A register holds a single value (e.g., 64 bits). The CPU can only operate on values that are in registers — it cannot add two values sitting in RAM directly. Everything must pass through registers first. There are typically 16–32 general-purpose registers.

**Program Counter (PC)**
A special register that holds the address of the *next instruction to execute*. Each clock cycle, the CPU fetches the instruction at the address in the PC, executes it, and advances the PC. Threads each have their own PC — that is how the OS can pause one thread and resume another exactly where it left off.

**Cache (L1, L2, L3)**
RAM is slow relative to the CPU (hundreds of nanoseconds vs a few nanoseconds). The CPU has layers of on-chip cache to bridge this gap. L1 is the fastest and smallest (32–64 KB), L3 is the slowest and largest (several MB). Cache misses — needing data that is not in cache — are a major source of performance loss in CPU-bound programs.

**RAM (Random Access Memory)**
Main memory. Holds the code and data of all running programs. RAM is volatile — it loses its contents when power is cut. Modern machines have 8–64 GB of RAM.

**ROM (Read-Only Memory)**
Non-volatile memory that holds firmware — the code that runs before your OS boots (BIOS/UEFI). Not directly relevant to concurrency, but it is where the machine's boot sequence lives.

**Buses**
The wires that connect components. The *address bus* carries memory addresses; the *data bus* carries the actual data; the *control bus* carries signals like "read" or "write". Bus bandwidth limits how fast the CPU can talk to RAM.

### 1.2 Multi-Core CPUs

> **Your question: Does each core have its own ALU?**

**Yes.** Each physical core is a complete, independent execution unit. It has its own:

- ALU
- Registers (including its own Program Counter)
- L1 and L2 cache
- Execution pipeline

Think of it this way: a quad-core CPU is essentially four CPUs on the same chip, sharing the L3 cache and the connection to RAM.

```
┌──────────────────────────────────────────────────────┐
│                      CPU Package                     │
│                                                      │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  │
│  │ Core 0  │  │ Core 1  │  │ Core 2  │  │ Core 3  │  │
│  │  ALU    │  │  ALU    │  │  ALU    │  │  ALU    │  │
│  │  Regs   │  │  Regs   │  │  Regs   │  │  Regs   │  │
│  │  L1/L2  │  │  L1/L2  │  │  L1/L2  │  │  L1/L2  │  │ 
│  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘  │
│       └────────────┴────────────┴────────────┘       │
│                   Shared L3 Cache                    │
│                   Memory Controller                  │
└──────────────────────────┬───────────────────────────┘
                           │
                       ┌───┴───┐
                       │  RAM  │  ← Shared by ALL cores
                       └───────┘
```

**RAM is shared across all cores.** This is the root cause of most concurrency bugs — two cores can read and write the same memory location simultaneously, causing unpredictable results.

### 1.3 Hyper-Threading / SMT (Simultaneous Multi-Threading)

Each physical core can appear as two *logical cores* to the OS. How? The hardware duplicates the register file (including the Program Counter) so that two threads' register states can be saved simultaneously. While one thread stalls waiting for data from RAM, the other thread's instructions can use the ALU.

Hyper-threading does **not** double compute performance — both logical cores share the same ALU. It reduces idle time when threads stall on memory access.

---

## 2. How Programs Live in Memory

This is critical for understanding threads vs processes.

### 2.1 The Memory Layout of a Running Program (Process)

When a program runs, the OS gives it a virtual address space — a private, isolated view of memory. It is divided into regions:

```
High addresses
┌──────────────────────┐
│        Stack         │  ← Local variables, function call frames
│         ↓            │    Grows downward. Fixed max size (~8 MB by default)
├──────────────────────┤
│         ...          │  ← Unused space
├──────────────────────┤
│         ↑            │
│        Heap          │  ← Dynamically allocated memory (malloc, Python objects)
│                      │    Grows upward. Can be large.
├──────────────────────┤
│     BSS Segment      │  ← Uninitialised global/static variables
├──────────────────────┤
│     Data Segment     │  ← Initialised global/static variables
├──────────────────────┤
│     Text Segment     │  ← Your compiled code (read-only)
└──────────────────────┘
Low addresses
```

**Stack:** Each function call pushes a *stack frame* containing its local variables and return address. When the function returns, the frame is popped. The stack is fast (no allocation overhead) but small.

**Heap:** Objects that need to outlive a function call live here. Python's `int`, `list`, `dict` — all heap-allocated. The heap can grow large. The Python garbage collector manages this.

**Text/Code segment:** Your compiled bytecode. Read-only. Shared.

### 2.2 Threads and Memory

A process has one memory space. All threads inside that process **share** the heap and static data. Each thread gets its own **stack** (its own local variables, its own call chain).

```
Process Memory
┌───────────────────────────────────────────┐
│               Shared Heap                 │  ← All threads can read/write here
│   [Python objects, global variables]      │  ← DANGER: race conditions possible
├───────────────────────────────────────────┤
│  Thread 1 Stack  │  Thread 2 Stack  │ ... │  ← Each thread has its own stack
│  (own locals)    │  (own locals)    │     │  ← SAFE: local variables are private
└───────────────────────────────────────────┘
```

This is why threads can accidentally corrupt each other's data — they share the heap with no automatic protection.

### 2.3 Processes and Memory

Each process has its own complete, isolated memory space. The OS uses virtual memory so that two processes can both "think" they are at address `0x400000`, but they actually map to different physical RAM.

```
Process A                        Process B
┌────────────────────┐           ┌────────────────────┐
│   Stack            │           │   Stack            │
│   Heap             │           │   Heap             │
│   Code             │           │   Code             │
└────────────────────┘           └────────────────────┘
      │                                   │
      └────────────┬──────────────────────┘
                   │
            Physical RAM
```

Processes **cannot** accidentally touch each other's memory. If Process A writes garbage data, Process B is completely unaffected. This isolation is what makes multiprocessing safer — at the cost of needing explicit IPC to communicate.

### 2.4 ROM's Role

ROM (firmware/BIOS) is not involved in threads or processes at runtime. It runs during the boot sequence, initialises hardware, and hands control to the OS bootloader. After boot, it is irrelevant to your Python programs.

---

## 3. What is Concurrency vs Parallelism?

These two terms are frequently confused, even by experienced developers.

**Concurrency** means making progress on multiple tasks — but not necessarily at the exact same instant. Tasks are interleaved. The OS gives a bit of CPU time to task A, then task B, then back to A. On a single-core machine, this is the only option. The appearance of simultaneous execution is an illusion managed by the OS scheduler.

**Parallelism** means tasks are literally executing at the same instant — on different CPU cores. This requires multi-core hardware. Two processes running on two separate cores: that is true parallelism.

```
Concurrency (single core):
Core 0: [--Task A--][--Task B--][--Task A--][--Task B--]
         ↑ switch       ↑ switch

Parallelism (multi-core):
Core 0: [--Task A---------------------------]
Core 1: [--Task B---------------------------]
         ↑ truly running at the same time
```

The key insight: **concurrency is about structure; parallelism is about execution.** A concurrent program is *designed* to handle multiple tasks. A parallel program *physically* runs them simultaneously.

You can have concurrency without parallelism (threading on a single core, asyncio). You can have parallelism without concurrency (embarrassingly parallel batch jobs). In Python, true parallelism requires `multiprocessing`.

---

## 4. IO-Bound vs CPU-Bound Tasks

This classification determines which concurrency model you should use. Get this wrong and you will choose the wrong tool.

### 4.1 CPU-Bound Tasks

A task is CPU-bound when its performance is limited by how fast the CPU can execute instructions. The CPU is busy nearly 100% of the time. The ALU is constantly working.

Signs of CPU-bound work:
- Heavy numerical computation (simulations, signal processing, image processing)
- Sorting or searching large datasets
- Encryption/hashing
- Compression/decompression
- Machine learning inference without a GPU

```python
def cpu_task(iters: int) -> int:
    x = 0
    for i in range(iters):
        # This exercises the ALU on every iteration
        x = (x * 1664525 + 1013904223 + i) & 0xFFFFFFFF
    return x
```

The above loop hits the ALU constantly. The CPU never idles. Adding threads will not speed this up in Python (due to the GIL — explained later). You need processes.

### 4.2 IO-Bound Tasks

A task is IO-bound when performance is limited by waiting for external operations — the CPU is *idle*, waiting for something else to complete. The something else is a peripheral: disk, network card, database, another machine.

Signs of IO-bound work:
- HTTP requests (waiting for the server to respond)
- Reading/writing files (waiting for the disk)
- Database queries (waiting for the DB engine)
- Receiving data from a sensor or serial port

```python
import time

def io_task():
    # CPU does nothing during sleep — analogous to waiting for a network response
    time.sleep(0.2)
    return "data received"
```

While the program waits, the CPU is idle. Concurrency lets other work happen during that idle time.

### 4.3 The Intuition

> If the ALU is running flat out → CPU-bound. Use multiprocessing.
>
> If the CPU is waiting for a peripheral → IO-bound. Use threads or asyncio.

A rough heuristic: run `top` or `htop` while your program runs. If CPU usage is near 100% on one core, it is CPU-bound. If CPU is low but the program is slow, it is IO-bound.

---

## 5. Processes and Threads: OS Perspective

### 5.1 What is a Process?

A process is a program in execution. The OS creates a process when you run a program. It gives it:
- A virtual address space (heap, stack, code, data)
- A process ID (PID)
- File descriptors (open files, sockets)
- At least one thread (the main thread)

Processes are isolated. The OS uses hardware memory protection to enforce this.

### 5.2 What is a Thread?

A thread is the smallest unit of execution the OS can schedule. A process can have many threads. All threads in a process share the same heap; each thread has its own:

- **Stack** (local variables, function call frames)
- **Program Counter** (where in the code it currently is)
- **CPU Registers** (the state of computation at this instant)
- **Thread ID (TID)**

The OS scheduler decides which thread runs on which core and for how long. This is *preemptive scheduling* — the OS can forcibly pause any thread at any time, save its register state, and switch to another.

```python
import threading, os

def show_ids():
    print(f"PID={os.getpid()}, TID={threading.get_ident()}")

t = threading.Thread(target=show_ids)
t.start()
show_ids()  # main thread
t.join()
```

### 5.3 Context Switching

When the OS switches from one thread to another, it:
1. Saves all CPU registers of the current thread into its Thread Control Block (TCB)
2. Restores the CPU registers of the next thread from its TCB
3. Jumps to the next thread's program counter

This takes time (microseconds) and can invalidate CPU cache. Context switching overhead is real — thousands of threads thrashing the scheduler is slower than a handful doing real work.

---

## 6. Thread-Based Concurrency in Python

### 6.1 Creating Threads

```python
import threading
import time

def worker(name: str) -> None:
    print(f"[{name}] started")
    time.sleep(1)  # simulates IO wait
    print(f"[{name}] done")

t1 = threading.Thread(target=worker, args=("A",), name="worker-A")
t2 = threading.Thread(target=worker, args=("B",), name="worker-B")

t1.start()
t2.start()

t1.join()  # main thread waits for t1 to finish
t2.join()  # main thread waits for t2 to finish
```

`join()` is critical — without it, the main thread might exit before workers finish.

### 6.2 Daemon Threads

A thread can be set as a *daemon*. When the main thread exits, Python kills all daemon threads immediately. Use daemon threads for background tasks (logging, monitoring) that should not block program exit.

```python
t = threading.Thread(target=background_monitor, daemon=True)
t.start()
# When main exits, this thread is killed automatically
```

### 6.3 ThreadPoolExecutor — The Clean Way

Managing threads manually is error-prone. `ThreadPoolExecutor` is the modern, idiomatic approach:

```python
import time
import random
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_data(source_id):
    delay = random.uniform(0.1, 0.3)
    time.sleep(delay)
    if random.random() < 0.2:
        raise ValueError(f"Failed to fetch {source_id}")
    return f"data-from-{source_id} (took {delay:.2f}s)"

sources = range(20)

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = {executor.submit(fetch_data, s): s for s in sources}

    for future in as_completed(futures):
        source = futures[future]
        try:
            result = future.result()
            print(f"Success {source}: {result}")
        except Exception as e:
            print(f"Fail    {source}: {e}")
```

`as_completed` yields futures as they finish — not in submission order. This is ideal when you want to process results as soon as they are ready.

### 6.4 The Race Condition — A Classic Demonstration

The following code has a race condition. Both threads read, modify, and write a shared counter. The operations are not atomic, so they can interleave:

```python
import threading

N = 200_000
counter = 0

def worker() -> None:
    global counter
    for _ in range(N):
        counter += 1  # This is NOT atomic: it is READ, ADD, WRITE

t1 = threading.Thread(target=worker)
t2 = threading.Thread(target=worker)
t1.start(); t2.start()
t1.join(); t2.join()

print(f"expected={2 * N} actual={counter}")
# You will almost certainly see actual < 400000
```

`counter += 1` compiles to multiple bytecode instructions. The GIL can be released between them, allowing the other thread to read a stale value.

### 6.5 Observing Thread Context Switching

```python
import sys
import threading
from time import perf_counter

print(f"Switch interval = {sys.getswitchinterval() * 1000:.1f} ms")
# Default: 5ms — the GIL is released roughly every 5ms for CPU-bound threads
```

You can change this: `sys.setswitchinterval(0.001)` — but rarely should you.

### 6.6 Inspecting Threads at Runtime

```python
import sys, threading, traceback

def worker():
    import time
    while True:
        time.sleep(0.1)

t1 = threading.Thread(target=worker, name="worker-A", daemon=True)
t1.start()

threads_by_ident = {t.ident: t for t in threading.enumerate()}
frames = sys._current_frames()

for tid, frame in frames.items():
    t = threads_by_ident.get(tid)
    name = t.name if t else "<unknown>"
    print(f"{name}  {frame.f_code.co_filename}:{frame.f_lineno}")
    # traceback.print_stack(frame)  # uncomment for full stack trace
```

---

## 7. The Global Interpreter Lock (GIL)

### 7.1 What it Is

CPython (the standard Python interpreter) has a mutex called the **GIL — Global Interpreter Lock**. It ensures that only one thread executes Python bytecode at any instant. It is a lock on the *interpreter*, not on your code.

It is released:
- Every ~5 ms (allowing another thread to acquire it)
- Whenever a thread performs a blocking IO operation (file read, socket wait, `time.sleep`)

### 7.2 Why it Exists

Python uses *reference counting* for garbage collection. Every Python object has a count of how many references point to it. When that count hits zero, the object is freed. Reference counting is not thread-safe — two threads decrementing the same counter simultaneously can produce a wrong result and cause a use-after-free crash.

Rather than adding fine-grained locks to every object, Guido van Rossum chose a single global lock. Simple, fast for single-threaded code, safe. The trade-off: true parallelism for CPU-bound work is impossible with CPython threads.

```
Thread A               Thread B
  acquire GIL ──────►  waiting...
  execute Python         │
  bytecodes              │
  (5ms)                  │
  release GIL ──────────►▼
      waiting...       acquire GIL
          │            execute Python
          │            bytecodes
          │            (5ms)
          ▼            release GIL
```

### 7.3 What the GIL Does NOT Protect

The GIL protects the *interpreter's internal state*. It does **not** protect your Python variables against race conditions. Your data structures are not thread-safe just because the GIL exists — the race condition example above proves this.

### 7.4 GIL and IO-Bound Tasks

When a thread blocks on IO (e.g., waiting for a network response), it releases the GIL. This means another thread can run Python code while the first waits. That is why threads *do* help for IO-bound work: the waiting thread surrenders the GIL, and other threads make progress.

```
Thread A: [--execute--][   waiting on network   ][--execute--]
Thread B: [  waiting  ][------execute-----------][  waiting  ]
GIL:       A holds it   B holds it (A released)   A holds it
```

### 7.5 No-GIL Python

Python 3.13+ introduced an experimental build that can run without the GIL (`python3.13t`). It replaces global reference counting with per-object atomic operations. This is the future of CPython threading, but as of now it is experimental.

---

## 8. Thread Synchronisation Primitives

When threads share state, you need mechanisms to coordinate access. Python's `threading` module provides all the standard primitives.

### 8.1 Lock (Mutex)

Ensures only one thread can be in a critical section at a time:

```python
import threading

lock = threading.Lock()
counter = 0

def safe_worker():
    global counter
    for _ in range(100_000):
        with lock:          # acquire on enter, release on exit
            counter += 1   # protected: only one thread at a time
```

**Best practice:** minimise the scope inside the lock. Hold it for the smallest amount of time possible — every millisecond you hold the lock, other threads are blocked.

### 8.2 RLock (Re-entrant Lock)

A thread can acquire an `RLock` multiple times without deadlocking (it must release it the same number of times). Useful when a locked function calls another function that also tries to lock:

```python
rlock = threading.RLock()

def outer():
    with rlock:
        inner()  # safe — same thread can acquire again

def inner():
    with rlock:  # would deadlock with a normal Lock
        pass
```

### 8.3 Condition

Combines a lock with a signalling mechanism. One thread waits for a state change; another notifies it:

```python
import threading

cond = threading.Condition()
ready = False

def waiter():
    with cond:
        while not ready:        # always loop — guard against spurious wakeups
            cond.wait()         # releases lock and sleeps until notified
        print("Proceeding")

def notifier():
    import time; time.sleep(2)
    with cond:
        global ready
        ready = True
        cond.notify()           # wake one waiter (notify_all() wakes all)
```

### 8.4 Semaphore

A counter-based lock. Allows up to N threads to hold it simultaneously. Useful for resource limiting — e.g., cap concurrent DB connections:

```python
import threading, time

sem = threading.Semaphore(3)   # at most 3 threads at once

def worker(i):
    with sem:
        print(f"Worker {i} running")
        time.sleep(2)

for i in range(10):
    threading.Thread(target=worker, args=(i,)).start()
# Only 3 run at once; others wait
```

### 8.5 Event

One-to-many signalling. A flag that any thread can wait on. When `set()` is called, all waiting threads wake up:

```python
import threading, time

event = threading.Event()

def worker(i, interval):
    while not event.is_set():
        print(f"Thread {i} working")
        event.wait(timeout=interval)   # better than sleep — wakes instantly on set()

threading.Thread(target=worker, args=(1, 2)).start()
threading.Thread(target=worker, args=(2, 4)).start()

time.sleep(10)
event.set()   # all workers will see this and stop
```

### 8.6 Barrier

All threads wait at the barrier until every thread has arrived, then all proceed together. Useful for phase synchronisation — e.g., all workers must finish phase 1 before any starts phase 2:

```python
import threading, time

N = 5
barrier = threading.Barrier(N)

def worker(i):
    print(f"Thread {i} reached barrier after {i}s")
    time.sleep(i)
    barrier.wait()   # blocks until all N threads arrive
    print(f"Thread {i} crossed barrier")

for i in range(N):
    threading.Thread(target=worker, args=(i,)).start()
```

### 8.7 Queue — The Recommended Pattern

`queue.Queue` is thread-safe and the cleanest way to pass data between threads. Use a producer/consumer pattern:

```python
import threading
import queue
import time
import random

q = queue.Queue()
stop_event = threading.Event()

def producer(prod_id: int):
    while not stop_event.is_set():
        data = random.randint(1, 100)
        q.put((prod_id, data))
        stop_event.wait(random.uniform(0.1, 1.0))

def consumer():
    while not stop_event.is_set():
        try:
            item = q.get(timeout=0.1)
            print(f"Consumed: {item}")
        except queue.Empty:
            continue

for i in range(4):
    threading.Thread(target=producer, args=(i,)).start()

threading.Thread(target=consumer).start()
time.sleep(5)
stop_event.set()
```

### 8.8 Synchronisation Summary

| Primitive     | Purpose                                 |
|---------------|-----------------------------------------|
| `Lock`        | Mutual exclusion (one thread at a time) |
| `RLock`       | Re-entrant mutual exclusion             |
| `Condition`   | Wait for a state change                 |
| `Semaphore`   | Limit concurrency to N threads          |
| `Event`       | One-to-many signalling (flag)           |
| `Barrier`     | Synchronise phases across N threads     |
| `Queue`       | Thread-safe data passing                |

---

## 9. Process-Based Concurrency in Python

### 9.1 Why Processes?

Because of the GIL, Python threads cannot run CPU-bound code in parallel. The solution: spawn separate processes. Each process has:

- Its own Python interpreter (its own GIL)
- Its own memory space
- Its own CPU registers and stack

Two processes on a dual-core machine can truly execute Python code in parallel — simultaneously — on separate cores.

```python
import multiprocessing
import os
from time import perf_counter

ITERS = 30_000_000

def cpu_task(iters: int) -> int:
    x = 0
    for i in range(iters):
        x = (x * 1664525 + 1013904223 + i) & 0xFFFFFFFF
    return x

def worker(iters: int) -> int:
    print(f"Worker PID: {os.getpid()}")
    return cpu_task(iters)

if __name__ == "__main__":   # REQUIRED — prevents recursive spawning on Windows/macOS
    # Sequential
    t0 = perf_counter()
    cpu_task(ITERS)
    cpu_task(ITERS)
    t1 = perf_counter()
    print(f"Sequential: {t1 - t0:.3f}s")

    # Parallel processes
    p1 = multiprocessing.Process(target=worker, args=(ITERS,))
    p2 = multiprocessing.Process(target=worker, args=(ITERS,))

    t2 = perf_counter()
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    t3 = perf_counter()
    print(f"Parallel:   {t3 - t2:.3f}s")
    print(f"Speedup:    {(t1 - t0) / (t3 - t2):.2f}x")
```

On a multi-core machine, this will show roughly a 2x speedup.

### 9.2 ProcessPoolExecutor — The Clean Way

Just as `ThreadPoolExecutor` manages threads, `ProcessPoolExecutor` manages processes:

```python
from concurrent.futures import ProcessPoolExecutor

def square(x):
    return x * x

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(square, range(10)))
        print(results)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

        future = executor.submit(square, 20)
        print(future.result())  # 400
```

Prefer `ProcessPoolExecutor` over `multiprocessing.Process` directly — it handles worker lifecycle, exception propagation, and prevents zombie processes.

### 9.3 The `if __name__ == "__main__"` Guard

On Windows and macOS, new processes are created by *spawning* — starting a fresh interpreter and importing the script again. Without the guard, spawning a process would re-run your entire script, spawning another process, which would spawn another... infinite recursion.

On Linux, processes are *forked* (memory is copied), so the guard is not strictly required — but always include it for portability.

### 9.4 Process Start Methods

```python
multiprocessing.set_start_method("spawn")    # Windows default; macOS default since Python 3.8
multiprocessing.set_start_method("fork")     # Linux default; copies parent memory
multiprocessing.set_start_method("forkserver") # Fork a server, then fork from it
```

`spawn` is the safest and most cross-platform. `fork` is faster but can cause issues with threads and file descriptors.

---

## 10. Inter-Process Communication (IPC)

Processes cannot share memory directly. You need explicit communication channels.

### 10.1 Queue

The standard producer/consumer pattern across processes:

```python
import multiprocessing
import os

def sender(q):
    print(f"Sender PID: {os.getpid()}")
    q.put({"key": "value", "numbers": [1, 2, 3]})  # must be picklable

if __name__ == "__main__":
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=sender, args=(q,))
    p.start()
    data = q.get()   # blocks until data is available
    p.join()
    print(f"Received: {data}")
```

Objects sent through a Queue must be *picklable* — Python must be able to serialise them to bytes and reconstruct them in the other process. Lambdas, local functions, and open file handles are not picklable.

```python
import pickle

def is_picklable(obj):
    try:
        pickle.dumps(obj)
        return True
    except Exception as e:
        print(f"Not picklable: {e}")
        return False

# Local functions are NOT picklable
def outer():
    def inner(): return 42
    print(is_picklable(inner))  # False

outer()
```

### 10.2 Pipe

Bidirectional communication between exactly two processes:

```python
import multiprocessing

def child(conn):
    conn.send("Hello from child!")
    reply = conn.recv()
    print(f"Child got: {reply}")
    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = multiprocessing.Pipe()
    p = multiprocessing.Process(target=child, args=(child_conn,))
    p.start()
    msg = parent_conn.recv()
    print(f"Parent got: {msg}")
    parent_conn.send("Hello from parent!")
    p.join()
```

Pipes are faster than Queues for two-process communication but do not support multiple producers/consumers.

### 10.3 Shared Memory

For high-performance data sharing (avoiding pickle overhead):

```python
from multiprocessing import Process, Value, Array

def worker(counter, arr):
    for _ in range(1000):
        with counter.get_lock():   # must lock manually
            counter.value += 1
        with arr.get_lock():
            for i in range(len(arr)):
                arr[i] += 1

if __name__ == "__main__":
    counter = Value('i', 0)           # 'i' = C int
    arr = Array('d', [0.0] * 4)       # 'd' = C double

    processes = [Process(target=worker, args=(counter, arr)) for _ in range(5)]
    for p in processes: p.start()
    for p in processes: p.join()

    print(counter.value)   # should be 5000
    print(list(arr))       # each element should be 5000.0
```

Shared memory is fast but limited to C primitive types and fixed-size arrays.

### 10.4 Manager

For sharing arbitrary Python objects (dict, list, set) across processes via a proxy server:

```python
from multiprocessing import Process, Manager

def worker(d, l, s):
    d["key"] = "value"
    l.append(42)
    s.add("hello")

if __name__ == "__main__":
    with Manager() as manager:
        d = manager.dict()
        l = manager.list()
        s = manager.set()

        p = Process(target=worker, args=(d, l, s))
        p.start()
        p.join()

        print(d, l, s)
```

Managers are the most flexible but the slowest — every operation is a remote procedure call to the manager server process.

### 10.5 IPC Performance Hierarchy

| Method         | Speed     | Flexibility          | Notes                           |
|----------------|-----------|----------------------|---------------------------------|
| Shared Memory  | Fastest   | C primitives only    | Manual locking required         |
| Pipe           | Fast      | Any picklable object | Two endpoints only              |
| Queue          | Medium    | Any picklable object | Multiple producers/consumers    |
| Manager        | Slowest   | Any Python object    | Full dict/list/set support      |

---

## 11. Asynchronous Programming with asyncio

### 11.1 The Problem with Threads for IO

Suppose you need to make 10,000 simultaneous HTTP requests. With threads, you need 10,000 threads. Each thread has an OS-level overhead — stack memory (~8 MB each by default, though most is not used), kernel data structures, scheduler entries. At 10,000 threads, this becomes significant.

There is a better model: a single thread that never blocks on IO. Instead of *waiting* for IO, it registers interest with the OS and moves on to other work. When the OS says "your data is ready", the thread goes back to process it.

This is the **event loop** model.

### 11.2 The Event Loop

The event loop is a loop that:
1. Checks which tasks are ready to run
2. Runs them until they explicitly yield (hit an `await`)
3. Registers any pending IO with the OS
4. Waits for IO notifications if nothing is ready
5. Repeats

```
┌──────────────────────────────────────────────────┐
│                  Event Loop                      │
│                                                  │
│  Ready Queue: [Task A, Task C]                   │
│                                                  │
│  1. Run Task A → hits "await network.read()"     │
│     → suspend Task A                             │
│     → register fd with OS (epoll/kqueue/IOCP)    │
│                                                  │
│  2. Run Task C → hits "await file.write()"       │
│     → suspend Task C                             │
│     → register fd with OS                        │
│                                                  │
│  3. Nothing in ready queue → ask OS "any fd ready?"
│     OS: "yes, Task A's socket has data"          │
│     → move Task A back to ready queue            │
│                                                  │
│  4. Run Task A → processes received data         │
│     → task completes                             │
└──────────────────────────────────────────────────┘
```

The OS event notification APIs used under the hood:
- Linux: `epoll`
- macOS: `kqueue`
- Windows: `IOCP` (I/O Completion Ports)

### 11.3 Coroutines, Tasks, and Futures

**Coroutine:** A function defined with `async def`. It can be paused at `await` points and resumed later. It is *cooperative* — it decides when to yield, not the OS.

```python
async def fetch(url: str) -> str:
    # This pauses THIS coroutine and lets other coroutines run
    response = await http_client.get(url)
    return response.text
```

**Task:** A wrapper around a coroutine that schedules it on the event loop. The event loop tracks its state (pending, running, done, cancelled).

**Future:** A placeholder for a value that will exist later. A `Task` is a special `Future` — you can `await` it to get the coroutine's return value.

### 11.4 Writing asyncio Code

```python
import asyncio
import time

async def fetch(name: str, delay: float) -> str:
    print(f"[{name}] starting, will take {delay:.1f}s")
    await asyncio.sleep(delay)   # non-blocking wait; other tasks run during this
    print(f"[{name}] done")
    return f"result from {name}"

async def main():
    t0 = time.perf_counter()

    # Run all three concurrently
    results = await asyncio.gather(
        fetch("A", 1.0),
        fetch("B", 2.0),
        fetch("C", 1.5),
    )

    elapsed = time.perf_counter() - t0
    print(f"\nAll done in {elapsed:.2f}s")  # ~2s, not 4.5s
    print(results)

asyncio.run(main())
```

Without concurrency, this would take 4.5 seconds (1.0 + 2.0 + 1.5). With `asyncio.gather`, they all run concurrently in a single thread — completing in ~2 seconds (the duration of the longest task).

### 11.5 asyncio vs Threads for IO — A Direct Comparison

```python
import asyncio
import random
import time
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

N = 3000  # number of concurrent operations

async def async_io(delay_s: float) -> None:
    await asyncio.sleep(delay_s)

def threaded_io(delay_s: float) -> None:
    time.sleep(delay_s)

async def run_async(delays):
    t0 = perf_counter()
    await asyncio.gather(*[async_io(d) for d in delays])
    return perf_counter() - t0

def run_threads(delays):
    t0 = perf_counter()
    with ThreadPoolExecutor(max_workers=N) as ex:
        list(ex.map(threaded_io, delays))
    return perf_counter() - t0

async def async_main():
    random.seed(0)
    delays = [random.uniform(0.1, 0.2) for _ in range(N)]

    async_s = await run_async(delays)
    thread_s = run_threads(delays)

    print(f"asyncio:  {async_s:.3f}s")
    print(f"threads:  {thread_s:.3f}s")
    print(f"Ratio:    {thread_s / async_s:.2f}x faster with asyncio")

asyncio.run(async_main())
```

With 3,000 concurrent IO operations, asyncio is typically 2–5x faster than threads because it avoids kernel thread overhead, context switching, and the memory cost of thousands of stacks.

### 11.6 The Golden Rule of asyncio

**Never call a blocking function inside a coroutine.** Blocking means calling any function that blocks the *thread* — not just the coroutine. `time.sleep()`, `requests.get()`, `open()` and `read()` — all blocking.

```python
import asyncio
import time

async def bad():
    time.sleep(2)      # BLOCKS the entire event loop for 2 seconds
                       # No other task can run. asyncio is useless here.

async def good():
    await asyncio.sleep(2)   # yields control; other tasks run
```

If you must call a blocking function from async code, offload it to a thread pool:

```python
import asyncio

def blocking_computation():
    import time; time.sleep(1)
    return 42

async def main():
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, blocking_computation)
    print(result)

asyncio.run(main())
```

### 11.7 Cooperative vs Preemptive Scheduling

Threads use **preemptive scheduling**: the OS can interrupt any thread at any time (every ~5ms with the GIL, or more aggressively in C extensions). The developer has no control over when the switch happens.

asyncio uses **cooperative scheduling**: a task runs until it explicitly `await`s something. The event loop only switches when invited. This eliminates most race conditions — two coroutines cannot interleave in the middle of a data structure update unless there is an `await` between the reads and writes.

```python
# This is SAFE in asyncio — no await between read and write
counter = 0

async def increment():
    global counter
    value = counter       # read
    # no await here — this coroutine cannot be interrupted
    counter = value + 1   # write
```

But the moment you add an `await`, the event loop may run other tasks, and the same race condition logic applies.

---

## 12. Decision Guide: Threads vs Processes vs asyncio

### 12.1 The Decision Tree

```
Is the task IO-bound or CPU-bound?
│
├─► IO-bound (waiting on network, disk, DB)
│   │
│   ├─► Using async-native libraries (aiohttp, aiosqlite, asyncpg)?
│   │   └─► asyncio ✓ (best performance, least overhead)
│   │
│   ├─► Using blocking libraries (requests, psycopg2)?
│   │   ├─► Need to handle thousands of concurrent connections?
│   │   │   └─► asyncio with run_in_executor ✓
│   │   └─► Moderate concurrency (tens to hundreds)?
│   │       └─► ThreadPoolExecutor ✓ (simpler)
│   │
│   └─► Mixed IO + some CPU per task?
│       └─► ThreadPoolExecutor ✓ (threads release GIL on IO)
│
└─► CPU-bound (ALU-intensive: simulation, image processing, ML)
    │
    ├─► Tasks are independent (embarrassingly parallel)?
    │   └─► ProcessPoolExecutor ✓ (true parallelism)
    │
    ├─► Need shared state between workers?
    │   └─► multiprocessing with Queue/SharedMemory ✓
    │
    └─► NumPy/SciPy/PyTorch? (release GIL internally)
        └─► Threads may work — benchmark first ✓
```

### 12.2 Quick Reference

| Scenario                          | Use                    |
|-----------------------------------|------------------------|
| Thousands of HTTP requests        | `asyncio` + `aiohttp`  |
| Scraping 50 pages                 | `ThreadPoolExecutor`   |
| Heavy numerical simulation        | `ProcessPoolExecutor`  |
| Background log flusher            | Daemon thread          |
| Fast in-process pipeline          | `queue.Queue` + threads|
| CPU-intensive ML preprocessing    | `multiprocessing.Pool` |
| Mix of IO + CPU                   | Processes + asyncio per process |

### 12.3 Overhead Comparison

| Model         | Context switch cost | Memory per unit | Max practical units |
|---------------|---------------------|-----------------|---------------------|
| OS Thread     | ~1–10 µs            | ~8 MB stack     | ~1,000–10,000       |
| OS Process    | ~100 µs + IPC       | Full memory copy| ~100s–1,000s        |
| asyncio Task  | ~0.1–1 µs           | ~few KB         | 100,000s+           |

---

## 13. Profiling: Identifying IO-Bound vs CPU-Bound Code

This section directly answers your question: *how do I know if a function is IO-bound or CPU-bound, and how do I time each part?*

### 13.1 Simple Timing with `time.perf_counter`

```python
import time

def time_it(label: str, fn):
    t0 = time.perf_counter()
    result = fn()
    elapsed = time.perf_counter() - t0
    print(f"{label:30s} {elapsed*1000:.3f} ms")
    return result

time_it("fetch google", lambda: __import__('urllib.request').request.urlopen("https://google.com"))
```

### 13.2 cProfile — CPU Time Profiler

`cProfile` tells you which functions consumed the most CPU time:

```bash
python -m cProfile -s cumulative my_script.py
```

Or inline:

```python
import cProfile

def my_program():
    # ... your code ...
    pass

cProfile.run("my_program()", sort="cumulative")
```

Functions near the top with high `cumtime` are your CPU hotspots.

### 13.3 A Custom Task Classifier and Timer

This directly answers your question: track every operation, time it, and classify it as IO or CPU:

```python
import time
import threading
import functools
from typing import Callable, Any

_log = []
_log_lock = threading.Lock()

def track(label: str, kind: str = "auto"):
    """
    Decorator that times a function and classifies it as 'io' or 'cpu'.
    kind='auto' guesses based on elapsed time vs CPU time.
    """
    def decorator(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            cpu_start = time.process_time()
            wall_start = time.perf_counter()

            result = fn(*args, **kwargs)

            wall_elapsed = time.perf_counter() - wall_start
            cpu_elapsed = time.process_time() - cpu_start

            # If wall time >> CPU time, the function was mostly waiting → IO-bound
            if kind == "auto":
                if wall_elapsed > 0 and (cpu_elapsed / wall_elapsed) < 0.2:
                    classification = "IO-bound"
                else:
                    classification = "CPU-bound"
            else:
                classification = kind

            entry = {
                "label": label,
                "wall_ms": wall_elapsed * 1000,
                "cpu_ms": cpu_elapsed * 1000,
                "classification": classification,
            }
            with _log_lock:
                _log.append(entry)
            return result
        return wrapper
    return decorator


def print_report():
    print(f"\n{'Operation':<30} {'Wall (ms)':>12} {'CPU (ms)':>12} {'Type':<12}")
    print("-" * 70)
    for e in _log:
        print(f"{e['label']:<30} {e['wall_ms']:>12.3f} {e['cpu_ms']:>12.3f} {e['classification']:<12}")


# ── Example usage ────────────────────────────────────────────────────────────

@track("Compute hash")
def compute_hash():
    import hashlib
    data = b"x" * 10_000_000
    return hashlib.sha256(data).hexdigest()

@track("Sleep 200ms")
def fake_io():
    time.sleep(0.2)

@track("File write")
def write_file():
    with open("/tmp/test_track.txt", "w") as f:
        f.write("hello " * 100_000)

@track("Heavy loop")
def heavy_loop():
    x = 0
    for i in range(5_000_000):
        x = (x * 1664525 + i) & 0xFFFFFFFF
    return x


if __name__ == "__main__":
    compute_hash()
    fake_io()
    write_file()
    heavy_loop()
    print_report()
```

Example output:
```
Operation                         Wall (ms)     CPU (ms)  Type
----------------------------------------------------------------------
Compute hash                         45.231       44.892  CPU-bound
Sleep 200ms                         200.312        0.021  IO-bound
File write                           15.431        2.103  IO-bound
Heavy loop                          412.890      411.230  CPU-bound
```

The key insight: **if wall time is much larger than CPU time, the function was waiting — it is IO-bound.** If wall time ≈ CPU time, it was computing — it is CPU-bound.

### 13.4 Visualising Concurrency with a Timeline

For a clear visual of when tasks start and end:

```python
import asyncio
import time
import threading
from dataclasses import dataclass, field
from typing import List

@dataclass
class Event:
    name: str
    start: float
    end: float
    thread: str
    kind: str  # 'io' or 'cpu'

timeline: List[Event] = []
t0 = time.perf_counter()

def record(name: str, kind: str):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            start = time.perf_counter() - t0
            result = fn(*args, **kwargs)
            end = time.perf_counter() - t0
            timeline.append(Event(
                name=name,
                start=start,
                end=end,
                thread=threading.current_thread().name,
                kind=kind,
            ))
            return result
        return wrapper
    return decorator

def print_timeline():
    print(f"\n{'Task':<25} {'Thread':<15} {'Start':>8} {'End':>8} {'Dur':>8}  Type")
    print("-" * 75)
    for e in sorted(timeline, key=lambda x: x.start):
        dur = e.end - e.start
        bar_start = int(e.start * 20)
        bar_len = max(1, int(dur * 20))
        bar = " " * bar_start + "█" * bar_len
        print(f"{e.name:<25} {e.thread:<15} {e.start:>8.3f} {e.end:>8.3f} {dur:>8.3f}s  {e.kind}")
        print(f"  |{bar}")
```

---

## 14. Your Questions Answered

### Q1: Is asyncio using a thread under the hood?

Yes and no — mostly no.

asyncio runs in a **single thread**. Your coroutines are not OS threads. The event loop is a loop running in the main thread (or whichever thread you call `asyncio.run()` from).

However, the OS-level IO notifications (epoll/kqueue/IOCP) are kernel mechanisms, not user-space threads. When you `await asyncio.sleep(1)`, nothing is running in a thread waiting for 1 second — the OS is simply told "notify me in 1 second" and your thread is free to do other work.

So: **asyncio does not use a thread per coroutine.** Thousands of coroutines all run on the same thread, cooperatively. The "smartness" is that you only switch when you hit IO — not on a 5ms timer like threads. This eliminates unnecessary switching overhead.

When you use `loop.run_in_executor()`, *then* asyncio offloads work to a thread pool — but this is explicitly for calling blocking code, and those are real OS threads.

### Q2: Does asyncio reorder tasks to optimise execution?

asyncio does **not** automatically reorder your tasks. The order in which tasks are scheduled is determined by:

1. When you create them (via `asyncio.create_task()` or `asyncio.gather()`)
2. When the IO events they are waiting for become ready (determined by the OS)

The event loop picks from the *ready queue* — tasks whose awaited IO has completed. If Task A and Task B both have their IO ready simultaneously, the order they run is implementation-defined (roughly FIFO within the same event loop tick).

To optimise ordering, **you** restructure your code. The key insight: tasks that are independent should be run concurrently with `asyncio.gather()`. Tasks with dependencies must be sequenced explicitly. The developer controls the structure; asyncio handles the waiting.

```python
# Sequential — slow: total = sum of all durations
result_a = await fetch("A")
result_b = await fetch("B")

# Concurrent — fast: total = max of all durations
result_a, result_b = await asyncio.gather(fetch("A"), fetch("B"))
```

### Q3: Does each CPU core have its own ALU?

**Yes.** Each physical core is a complete, independent processing unit with its own ALU, register file, L1 cache, and L2 cache. Two cores can execute integer additions simultaneously on completely different data. This is true hardware parallelism.

Hyper-threading (logical cores) shares the *same* ALU between two logical threads. So two logical cores on the same physical core cannot truly run two ALU operations at the exact same clock cycle — they take turns using the physical ALU, with the scheduler hiding the latency.

### Q4: Is RAM shared across cores? What about ROM?

**RAM is shared across all cores.** All cores connect to the same RAM through the memory controller and memory bus. This is both a feature (threads can share data) and a source of bugs (threads can corrupt each other's data).

Each core has its own L1 and L2 cache. L3 is typically shared between cores. Cache coherence protocols (like MESI) ensure that if Core 0 writes to an address that Core 1 has cached, Core 1's cache is invalidated and it fetches the fresh value.

**ROM is irrelevant to threads and processes at runtime.** It holds the firmware that runs before the OS boots. Once the OS is running, your programs never interact with ROM.

### Q5: How is RAM used in threads and processes — stack, heap, etc.?

**In a process:**
- The entire virtual address space (text, data, heap) is allocated by the OS for that process.
- The heap holds all dynamically allocated objects (Python: every `int`, `list`, `dict`).
- There is one heap shared by all threads in the process.

**Per thread:**
- Each thread has its own **stack** allocated in the process's address space — typically 1–8 MB. This holds the thread's local variables and function call frames.
- Threads share the **heap** — this is why you can pass a list from one thread to another: they are both looking at the same memory address.

**In multiprocessing:**
- Each process gets its own complete virtual memory space — its own heap, its own stacks.
- On Linux with `fork`, the child process initially *shares* physical memory pages with the parent (copy-on-write). When either process modifies a page, the OS creates a private copy for that process. This is why `fork` is fast even for large programs.
- On Windows/macOS with `spawn`, a brand new Python interpreter starts and imports your module fresh — no shared memory with the parent.

**Summary table:**

| Resource         | Threads (same process) | Processes (separate) |
|------------------|------------------------|----------------------|
| Code (text seg)  | Shared                 | Separate copy        |
| Heap             | Shared ⚠️              | Isolated             |
| Global variables | Shared ⚠️              | Isolated (copies)    |
| Stack            | One per thread         | One per process      |
| File descriptors | Shared                 | Inherited at fork    |

---

## Summary: The Big Picture

```
┌─────────────────────────────────────────────────────┐
│              Concurrency in Python                  │
├────────────────┬────────────────┬───────────────────┤
│   Threads      │  Processes     │      asyncio      │
├────────────────┼────────────────┼───────────────────┤
│ Shared memory  │ Separate mem   │ Single thread     │
│ GIL limits     │ True parallel  │ Cooperative yield │
│ OS context     │ High overhead  │ Minimal overhead  │
│ switch         │ (spawn+IPC)    │ (no OS switch)    │
├────────────────┼────────────────┼───────────────────┤
│ IO-bound ✓     │ CPU-bound ✓    │ IO-bound ✓✓       │
│ CPU-bound ✗    │ IO-bound ✗     │ CPU-bound ✗       │
│ (GIL blocks)   │ (waste)        │ (blocks loop)     │
└────────────────┴────────────────┴───────────────────┘
```

The right mental model:
- **asyncio** is about *eliminating waiting time* — one thread, thousands of tasks, all waiting efficiently.
- **Threads** are about *not blocking the application* — let other work happen while one thread waits for IO.
- **Processes** are about *using all your cores* — bypass the GIL and run CPU work truly in parallel.

These models are not mutually exclusive. A production web server might use **multiple processes** (one per core) each running an **asyncio event loop** — combining true CPU parallelism with efficient IO concurrency.
