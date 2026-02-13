# 📘 Day-1 — Digital Electronics Foundations

---

# 🔢 1. Number Systems & Digital Representation

---

## 🧮 Binary (Base-2)

* Digits: **0, 1**
* Represents two states:

  * LOW (0V)
  * HIGH (Vcc)

---

## 🧷 Bit

* Smallest unit of data
* Represents **1 binary state**

---

## 🧩 Nibble

* 4 bits

---

## 📦 Byte

* 8 bits
  [
  1 \text{ Byte} = 8 \text{ bits}
  ]

---

## 🧵 MSB & LSB

* **MSB** → Most Significant Bit (highest value)
* **LSB** → Least Significant Bit (lowest value)

Example (8-bit):
[
b_7 b_6 b_5 b_4 b_3 b_2 b_1 b_0
]

* (b_7) = MSB
* (b_0) = LSB

---

## 🔄 Hexadecimal (Base-16)

Digits:
0–9, A–F

[
1 \text{ hex digit} = 4 \text{ bits (1 nibble)}
]

Used because:

* Compact binary representation
* Easy debugging

---

## 🔁 Conversions

### Binary → Decimal

[
\sum (bit \times 2^{position})
]

### Binary → Hex

Group in 4-bit chunks.

### Hex → Decimal

[
\sum (digit \times 16^{position})
]

---

## 🔤 ASCII

* 7-bit character encoding
* Maps binary → characters
* Example:

  * 65 → 'A'

---

## 🌍 UTF-8

* Variable-length encoding
* Backward compatible with ASCII
* Supports global characters

---

# 🚌 2. Digital Communication

---

## 🧷 Parallel Communication (BUS)

* Multiple wires
* Transfers multiple bits simultaneously
* Faster, short distance
* Example:

  * Data Bus
  * Address Bus

---

## 🧵 Serial Communication

* Single data line
* Sends bits sequentially
* Requires clock (synchronous) or timing agreement (asynchronous)
* Examples:

  * UART
  * SPI
  * I2C

---

# 🚪 3. Logic Gates (Digital Building Blocks)

Digital logic is implemented using **transistors + pull-up / pull-down networks**.

---

## 🔁 NOT (Inverter)

[
Y = \overline{A}
]

---

## ➡️ Buffer

[
Y = A
]

---

## 🔵 AND

[
Y = A \cdot B
]
Output HIGH only if all inputs HIGH.

---

## 🟠 OR

[
Y = A + B
]
Output HIGH if any input HIGH.

---

## 🔴 NAND

[
Y = \overline{A \cdot B}
]

Universal gate.

---

## 🟣 NOR

[
Y = \overline{A + B}
]

Universal gate.

---

## ⚡ XOR

[
Y = A \oplus B
]
HIGH if inputs different.

---

## ⚖️ XNOR

[
Y = \overline{A \oplus B}
]
HIGH if inputs equal.

---

### 🧠 Universal Gates

* NAND
* NOR
  → Can build any digital circuit.

---

# 🧠 4. Sequential Logic — Memory Basics

Digital memory requires **feedback**.

---

## 🔄 Latch

Stores 1 bit using cross-coupled gates.

---

## 🔹 SR Latch

Inputs:

* S (Set)
* R (Reset)

Rules:

* S=1 → Q=1
* R=1 → Q=0
* S=R=1 → invalid (oscillation risk)

---

## ⏱️ Flip-Flop

Clock-controlled memory element.

---

## 🔄 Asynchronous

* Reacts immediately to input changes.

---

## 🕒 Synchronous

* Reacts only on clock edge.
* More stable.
* Used in CPUs.

---

## 🧱 Register

Group of flip-flops.

[
n \text{ flip-flops} = n \text{ bit register}
]

Used to store:

* Data
* Instructions
* Addresses

---

# 💾 5. Memory Types

---

## 🧠 RAM (Random Access Memory)

* Volatile
* Fast
* Used for temporary storage

---

## 📀 ROM

* Non-volatile
* Permanent program storage

---

## 🔥 PROM

* Programmable once
* Uses fuse links

---

## 🔄 EEPROM

* Electrically erasable
* Stores charge in floating gate

---

## ⚡ Flash Memory

* Block-erasable EEPROM
* Used in:

  * USB drives
  * SSDs
  * Microcontrollers

---

# 🔀 6. Addressing & Data Routing

---

## 🧭 Address Bus

* Selects memory location
* Determines max memory:
  [
  2^n \text{ locations}
  ]

---

## 📦 Data Bus

* Transfers actual data
* Width determines word size

---

## 🔀 Multiplexer (MUX)

* Many inputs → one output
* Controlled by select lines.

---

## 🔁 Demultiplexer (DEMUX)

* One input → many outputs
* Used for addressing.

---

# 🧮 7. Microprocessor Architecture

A microprocessor is a **programmable digital machine**.

---

## 🧠 CPU Contains

* ALU (Arithmetic Logic Unit)
* Registers
* Control Unit
* Clock system

---

## ⏱️ Clock

* Synchronizes execution.
* Each cycle → instruction phase.

---

## 🔢 Program Counter (PC)

* Holds address of next instruction.
* Auto-increments.

---

## 📀 Program Memory

* Stores instructions.
* Usually ROM/Flash.

---

## 🧮 ALU

Performs:

* Add
* Subtract
* AND
* OR
* Compare
* Shift

---

# 🔁 8. Stack & Subroutines

---

## 📦 Stack

* LIFO memory structure.
* Stores:

  * Return addresses
  * Local variables

---

## ⚠️ Stack Overflow

* Too many nested calls.
* Overwrites memory.

---

## 🔄 Routine

* Block of reusable code.

---

## 🔁 Subroutine

* Called function.
* Returns to caller.

---

# 🧠 MASTER DIGITAL INSIGHT

Analog → continuous voltage
Digital → discrete states

Digital electronics is built from:

Transistors → Gates → Flip-flops → Registers → CPU → System

Everything reduces to:
[
0 \text{ and } 1
]

But implemented using **analog transistor physics**.

---

# 🧪 Suggested Proteus Experiments

1. Build AND/OR/XOR using transistors.
2. Build SR latch and observe invalid state.
3. Build D flip-flop using clock.
4. Create 4-bit register.
5. Simulate RAM addressing with decoder.
6. Build simple ALU (adder + logic).
7. Use MUX to select between inputs.
8. Observe clock frequency effect on CPU model.

---

# 🎯 Self-Test (Day-1)

### Beginner

1. Convert 101101₂ to decimal.
2. Why is hex useful in debugging?
3. Difference between RAM and ROM?

---

### Intermediate

4. Why are NAND/NOR universal?
5. What happens if SR latch gets S=R=1?
6. If address bus is 16-bit, max memory?

---

### Advanced

7. Design 4-bit synchronous register.
8. Explain stack overflow at hardware level.
9. Build truth table for full adder.
10. Explain difference between combinational and sequential logic.
