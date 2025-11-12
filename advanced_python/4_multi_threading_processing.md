# Multithreading and Multiprocessing

# Global Interpreter Lock
- CPU-bound programs: 
- IO-bound programs: 
- Reference Counter 

**CPU-bound:** programs that push CPU to the limit

**IO-bound:** programs that spend time waiting for user, file, DB, network, etc

**Reference Counter:** counts number of references that point to the object `sys.getrefcount(var)`

e problem is that the reference count variable needs to be protected from race conditions (two threads increase/decrease simulaneously). One potential solution would be to add locks (mutex) to all data structures that are share accross threads, but this is prone to deadlocks and performance degradation (repeated acquision/release of locks).

It was then decided to implement the GIL - a single lock on the interpreter itself. This effectly makes the program single-threaded for CPU-bound Python programs, but doesn't introduce much performance overhead.

**How GIL Works?:** In this diagram, you can see how the GIL allows Thread 1 to execute while Thread 2 remains inactive. The GIL will periodically switch control between threads, allowing them to take turns executing Python code. This works well for IO-bound programs, but not for CPU-bound programs.

# Multithreading
A thread is a separate flow of execution, meaning a program can have two things happening at once. For Python, the different threads do not actually execute at the same time, they merely appear to.

**Creating and starting a thread:** Using the `thread.Thread` module and using `.start` method. 
```py
import threading

thread = threading.Thread(target=<your_func>, args=<your_func_args>)
thread.start() # start executing thread
```

**Waiting for thread to finish**: Tell the GIL to wait until thread finish before moving foward with execuitoipm.
```py
thread.join()
```
**EX 1:** Write a function to decrement a variable from an initial value and time how long it takes to execute the function.

```py
import time

COUNT = 50000000

def countdown(n):
    while n > 0:
        n -= 1

start = time.time()
countdown(COUNT)
end = time.time()

print('Time taken in seconds -', end - start)
```

**EX 2:**  Write a second program, now using two threads to perform the same task as in exercise 1, and time how long it takes to complete. What did you expect, and what did you actually get? Why do you think this is happening?
```py
import time
from threading import Thread

COUNT = 50000000

def countdown(n):
    while n > 0:
        n -= 1

t1 = Thread(target=countdown, args=(COUNT // 2,))
t2 = Thread(target=countdown, args=(COUNT // 2,))

start = time.time()
t1.start()
t2.start()
t1.join()
t2.join()
end = time.time()

print('Time taken in seconds -', end - start)
```

**EX 3:** Now write a program to download webpages, sequentially and concurrently using threads and measure the time for each method.
```py
import threading
import time
import requests

# Function to download data from a URL
def download_data(url):
    response = requests.get(url)

# List of URLs to download data from
urls = [
    "https://www.example.com",
    "https://www.python.org",
    "https://www.github.com"
]

start = time.time()
for url in urls:
    download_data(url)
end = time.time()
print('Sequential downloads: Time taken in seconds -', end - start)

# Create a list to hold the thread objects
threads = []

# Create and start a thread for each URL
start = time.time()
for url in urls:
    thread = threading.Thread(target=download_data, args=(url,))
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()
end = time.time()
print('Concurrent downloads: Time taken in seconds -', end - start)
```

**EX 4:** Exercise 4: Write a multi-threaded program to simulate a race condition accessing a variable. This can be done by creating an array of multiple threads, say 10, and incrementing a shared variable counter. You may need to add a small delay between fetching the shared variable value and incrementing it to force context switching (**Race COndition**).
```py
import time
import threading

# Shared variable
counter = 0

# Function to increment the counter with a forced delay
def increment_counter():
    global counter
    for _ in range(1000):
        local_counter = counter
        time.sleep(0.00001)  # Introduce a small delay to force context switching
        counter = local_counter + 1

# Create threads
threads = []
for _ in range(10):
    thread = threading.Thread(target=increment_counter)
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

# Print the final value of the counter
print(f"Final counter value: {counter}")
```

This can be overcome, by using a threading lock.

```py
lock = threading.Lock()

def increment_counter():
    global counter
    with lock:
        # code...
```

**EX 5:** Add a thread lock to your program in Exercise 4 and confirm the race condition has been addressed.
```py
import time
import threading

# Shared variable
counter = 0
lock = threading.Lock()

# Function to increment the counter with a forced delay
def increment_counter():
    global counter
    for _ in range(1000):
        with lock:
            local_counter = counter
            time.sleep(0.00001)  # Introduce a small delay to force context switching
            counter = local_counter + 1

# Create threads
threads = []
for _ in range(10):
    thread = threading.Thread(target=increment_counter)
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

# Print the final value of the counter
print(f"Final counter value: {counter}")
```

**EX 6:** Write a two-threaded program, using thread locks, to simulate a deadlock condition(**Deadlock**).
```py
import threading
import time

# Create two locks
lock1 = threading.Lock()
lock2 = threading.Lock()

def thread1_routine():
    with lock1:
        print("Thread 1 acquired lock1")
        time.sleep(1)
        with lock2:
            print("Thread 1 acquired lock2")

def thread2_routine():
    with lock2:
        print("Thread 2 acquired lock2")
        time.sleep(1)
        with lock1:
            print("Thread 2 acquired lock1")

# Create threads
t1 = threading.Thread(target=thread1_routine)
t2 = threading.Thread(target=thread2_routine)

# Start threads
t1.start()
t2.start()

# Wait for threads to complete
t1.join()
t2.join()
```


**Multiprocessing:**

**Definition:**
Python's multiprocessing module allows you to create processes that can run concurrently, bypassing the limitations imposed by the GIL. This is particularly useful for CPU-bound tasks, where you want to take advantage of multiple CPU cores to improve performance.

**Difference between Processes vs Threads**
Process: An independent program with its own memory space. Processes do not share memory, making them safer for concurrent execution but with higher memory overhead.

Thread: A lightweight, smaller unit of process that shares memory space with other threads. Threads are more memory-efficient but can suffer from GIL-related issues in Python.

**Creating a process:** they run seperately and has their own memory space
```py
from multiprocessing import Process

def print_numbers(n):
    for i in range(n):
        print(i)

process1 = Process(target=print_numbers, args=(5,))
process1.start()
process1.join()
```

**EX 7:** Modify your program in Exercise 2 to use processes rather than threads and time how long it takes to complete. Did it improve?

```py
import time
from multiprocessing import Process

COUNT = 50000000

def countdown(n):
    while n > 0:
        n -= 1

t1 = Process(target=countdown, args=(COUNT // 2,))
t2 = Process(target=countdown, args=(COUNT // 2,))

start = time.time()
t1.start()
t2.start()
t1.join()
t2.join()
end = time.time()

print('Time taken in seconds -', end - start)
```

**Interprocess Communication:** Processes can communicate with each other using pipes, queues, or shared memory.

```python
from multiprocessing import Process, Queue, Pipe, Value, Lock
```
- Pipe
Creates a two-way communication channel between two specific processes. Each Connection has send(), recv(), and close() methods.

- Queue
FIFO data structure for use between between multiple processes. Methods include put() to add items and get() to retrieve them.

- Value
Shared memory object that allows a single, simple data type to be shared and modified by multiple processes. Requires explicit synchronization, using a Lock().

**EX 8:** Using a pipe, create a simple program to send and receive a list of messages. If the message is "END", close the pipe and terminate the processes.

```py
import time
import multiprocessing

def sender(connection, msgs):
	for msg in msgs:
		#time.sleep(0.001)
		connection.send(msg)
		print("Sent the message: {}".format(msg))
	connection.close()

def receiver(connection):
	while True:
		msg = connection.recv()
		if msg == "END":
			connection.close()
			break
		print("Received the message: {}".format(msg))
	print("Connection terminated")


# messages to be sent
msgs = ["hello", "hey", "hru?", "END"]

# creating a pipe
sender_connection, receiver_connection = multiprocessing.Pipe()

# creating new processes
process1 = multiprocessing.Process(target=sender, args=(sender_connection, msgs,))
process2 = multiprocessing.Process(target=receiver, args=(receiver_connection,))

# running processes
process1.start()
process2.start()

# wait until processes finish
process1.join()
process2.join()
```

**Synchronization:** Process synchronization is a mechanism that ensures multiple processes can access shared resources without causing conflicts or data corruption.

**EX 9:** Create two processes to execute two functions, one to increment and one to equally decrement the value in shared memory.

```py
from multiprocessing import Process, Value

def inc(count):
    for _ in range(10000):
        count.value = count.value + 1

def dec(count):
    for _ in range(10000):
        count.value = count.value - 1

for _ in range(10):
    # initial count (in shared memory)
    count = Value('i', 0)

    # creating new processes
    process1 = Process(target=inc, args=(count, ))
    process2 = Process(target=dec, args=(count,))

    # starting processes
    process1.start()
    process2.start()

    # wait until processes are finished
    process1.join()
    process2.join()

    # print final count
    print(f"Final count = {count.value}")
```

If you run this multiple times, you will notice that the race condition is again apparent.

**EX 10:** Modify your program in Execise 9 to add a lock.
```py
from multiprocessing import Process, Value, Lock

def inc(count, lock):
    for _ in range(10000):
        with lock:
            count.value = count.value + 1

def dec(count, lock):
    for _ in range(10000):
        with lock:
            count.value = count.value - 1

for _ in range(10):
    # initial count (in shared memory)
    count = Value('i', 0)

    # creating a lock object
    lock = Lock()

    # creating new processes
    process1 = Process(target=inc, args=(count, lock, ))
    process2 = Process(target=dec, args=(count, lock,))

    # starting processes
    process1.start()
    process2.start()

    # wait until processes are finished
    process1.join()
    process2.join()

    # print final count
    print(f"Final count = {count.value}")
```

**Pooling:** The `multiprocessing.Pool` class in Python provides a convenient way to parallelize the execution of functions across multiple input values, distributing the input data across multiple processes. The pool of worker processes can execute tasks concurrently, taking advantage of multiple CPU cores.

```py
from multiprocessing import Pool

# Function to compute the square of a number
def square(x):
    return x * x

# Create a pool of 4 worker processes
with Pool(4) as pool:
    # Define a list of numbers to compute squares for
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    # Use pool.map() to apply the square function to each number in parallel
    results = pool.map(square, numbers)

# Print the results
print(f"Squared numbers: {results}")

```
