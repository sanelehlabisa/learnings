# Day 2 – Microcontrollers Fundamentals + PIC Assembly

---

# 1️⃣ What Is a Microcontroller (MCU)?

A **microcontroller** is a small computer on a single chip.

Example: **PIC16F1455**

It contains:

* CPU
* RAM
* Program memory (Flash)
* Peripherals (timers, ADC, UART, etc.)
* GPIO (input/output pins)
* Clock system

Unlike a PC CPU, an MCU is built to control hardware directly.

---

# 2️⃣ Building Blocks of an MCU (Why They Exist)

### 1. CPU (Core)

* Executes instructions
* Performs arithmetic and logic
* Fetch → Decode → Execute cycle

Why?
To process your program instructions.

---

### 2. Program Memory (Flash / ROM)

* Stores your compiled machine code
* Non-volatile

Why?
So your program remains after power off.

---

### 3. RAM

* Temporary working memory
* Stores variables, stack, buffers

Why?
To hold runtime data.

---

### 4. GPIO (General Purpose I/O)

* Digital input/output pins

Why?
To interact with real-world signals (LEDs, buttons, sensors).

---

### 5. Timers

* Count clock ticks
* Generate delays, PWM, interrupts

Why?
To measure time and create periodic events.

---

### 6. ADC (Analog to Digital Converter)

* Converts analog voltage → digital value

Why?
To read sensors (temperature, light, etc.).

---

### 7. Communication Peripherals

* UART
* SPI
* I2C
* USB

Why?
To communicate with other devices.

---

# 3️⃣ Types of Microcontrollers

### 8-bit

* Example: PIC16, AVR
* Low cost, simple control tasks

### 16-bit

* More performance, industrial control

### 32-bit

* Example: ARM Cortex-M
* Advanced control, RTOS, IoT

Applications:

* Consumer electronics
* Automotive systems
* Industrial automation
* Medical devices

---

# 4️⃣ IDEs for Microcontrollers

IDE = Integrated Development Environment

Examples:

* **MPLAB X** – for PIC
* **Atmel Studio** – for AVR
* **STM32CubeIDE** – for STM32
* Keil µVision – ARM MCUs

An IDE provides:

* Code editor
* Compiler / Assembler
* Debugger
* Programmer interface

---

# 5️⃣ Languages Used for MCUs

* Assembly (lowest level, full control)
* C (most common)
* C++ (embedded systems)
* Rust (growing)
* MicroPython (higher abstraction, slower)

Assembly = direct hardware control
C = balance of control + productivity

---

# 6️⃣ From Code → Working System (Execution Flow)

1. Write source code (C or ASM)
2. Compile / Assemble → Machine code (HEX file)
3. Program MCU flash memory
4. On reset:

   * Program counter starts at address 0x0000
   * CPU fetches first instruction
   * Executes sequentially
   * Responds to interrupts

Execution cycle:

Fetch → Decode → Execute → Repeat

Machine code is binary instructions stored in Flash.

---

# 7️⃣ PIC Assembly – Core Concepts

PIC (8-bit) is:

* Harvard architecture (separate program & data memory)
* Banked RAM
* Uses W register (working register)
* Separate LAT and PORT registers

---

# 8️⃣ Common PIC Assembly Instructions

### Data Movement

`movlw k`
Move literal to W
Example:

```
movlw 0x55
```

`movwf f`
Move W → file register

```
movwf LATC
```

`movf f,w`
Move file → W

---

### Arithmetic

`incf f,d`
Increment file register
`d=1` → result stored in f

```
incf LATC,f
```

`decfsz f,d`
Decrement, skip next if zero
Used for delays

---

### Bit Instructions

`bsf f,b`
Set bit

```
bsf LATC,0
```

`bcf f,b`
Clear bit

`btfsc f,b`
Bit test, skip if clear

`btfss f,b`
Bit test, skip if set

---

### Program Flow

`goto label`
Unconditional jump

`call label`
Call subroutine

`return`
Return from subroutine

---

# 9️⃣ Variables in PIC Assembly

Use GPR (General Purpose Registers)

Example:

```
cblock 0x70
    counter
endc
```

Why?

* Safer than hardcoding addresses
* Avoids conflicts

---

# 🔟 Common PIC Pitfalls

### 1. Forgetting to Disable Analog

Pins default to analog.
Must clear ANSELx.

---

### 2. Bank Selection Errors

RAM is banked.
Use `banksel` before accessing registers.

---

### 3. PORT vs LAT Confusion

* Write to LAT
* Read from PORT

---

### 4. Debouncing Buttons

Mechanical switches bounce.
Solution:

* Delay + recheck
* Or timer-based filtering

---

### 5. Not Configuring Clock Properly

Wrong oscillator = simulation failure.

---

# 1️⃣1️⃣ Debouncing Concept (Abstract Process)

1. Detect button press
2. Wait fixed delay
3. Re-check input
4. Confirm stable state
5. Execute action
6. Wait for release

Process matters more than syntax.

---

# Summary – Day 2

You now understand:

* MCU building blocks
* Why each block exists
* Execution flow from code to machine
* IDE ecosystem
* Languages for embedded systems
* PIC assembly core instructions
* Common pitfalls (especially debouncing)

This is foundation-level knowledge.
