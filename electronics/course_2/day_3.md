# ⏳ Delays

### 🎯 Purpose

Control time between events:

* LED blinking
* Debouncing
* Communication timing

---

## 1️⃣ Software Delay (Cycle-Based)

CPU executes empty loops.

```asm
movlw 0xFF
movwf count
loop:
decfsz count,f
goto loop
```

✔ Simple
✔ Quick testing
❌ Blocks CPU
❌ Timing depends on clock frequency

Used for: basic timing, small systems.

---

## 2️⃣ Hardware Delay (Timer-Based)

Uses internal timer peripheral.

Process:

1. Configure prescaler
2. Load timer value
3. Wait for overflow flag
4. Clear flag

Example (conceptual):

```asm
banksel TMR0
movlw 0x00
movwf TMR0
wait:
btfss INTCON,T0IF
goto wait
bcf INTCON,T0IF
```

✔ Accurate
✔ Scalable
✔ Works with interrupts

Used for: PWM, periodic tasks, scheduling.

---

# 🧠 Crystal Oscillator (Clock Source)

A crystal oscillator is essentially a **stable square-wave generator**.

Built from:

* Quartz crystal
* Capacitors
* Internal amplifier

Purpose:

* Provides stable frequency reference
* Defines instruction execution speed

If clock changes → all delays and timings change.

---

# 🧠 PIC Assembly – Core Control Instructions

---

## 🔎 Logical Operations

`andwf` → Mask bits
`iorwf` → Set bits
`xorwf` → Toggle bits

Example:

```asm
movlw 0x01
xorwf LATC,f   ; Toggle RC0
```

Used for:

* Bit manipulation
* Port control

---

## 🔁 Compare / Skip Logic

`decfsz` → Loop until zero
`cpfseq` → Skip if equal

Example:

```asm
movlw 10
movwf counter
loop:
decfsz counter,f
goto loop
```

Used for:

* Counters
* State transitions

---

## 🔄 Rotate / Shift

`rlf` / `rrf`

Example:

```asm
rlf LATC,f   ; Shift LED pattern
```

Used for:

* LED patterns
* Serial communication
* Bit-level operations

---

# 🖥 LCD (Human Interface)

Common: 16x2 (HD44780 controller)

Modes:

* 8-bit
* 4-bit (efficient pin usage)

Basic Flow:

1. Initialize
2. Send command
3. Send character
4. Respect execution delay

LCD requires timing gaps between commands.

Used for:

* Status display
* Measurements
* Simple UI

---

# 📊 ADC (Analog → Digital)

Purpose: Convert voltage → numeric value.

Internal blocks:

* Sample & Hold
* Comparator
* SAR logic

Process:

1. Select channel
2. Set reference voltage
3. Start conversion
4. Wait for completion
5. Read result

10-bit resolution:

```
Digital = (Vin / Vref) × (2^n − 1)
```

Used for:

* Sensors
* Feedback systems
* Control loops

---

# 🎚 DAC (Digital → Analog)

Purpose: Generate analog voltage.

### Methods

1️⃣ True DAC peripheral
2️⃣ PWM + RC filter (average voltage)

Used for:

* Motor speed control
* Audio
* Analog control signals

---

# ⚙ PIC Configuration (Critical Layer)

Configuration bits define hardware behavior before program runs.

### 🐶 Watchdog Timer (WDT)

* Resets MCU if stuck.
* Improves reliability.

### 🕒 Oscillator Selection

* Internal / external clock
* Defines instruction cycle time

Instruction cycle (PIC):

```
T_instruction = 4 / Fosc
```

Clock affects:

* Delays
* Timers
* Communication baud rate

---

# 🟢 Arduino Perspective (Abstraction Layer)

Built on AVR MCUs.

## 🔹 Bootloader

Small program that:

* Waits for serial upload
* Programs flash memory

## 🔹 IDE

Compiles C/C++ → machine code → uploads via serial.

## 🔹 Digital IO

Write:

```cpp
digitalWrite(13, HIGH);
```

Read:

```cpp
digitalRead(2);
```

Behind the scenes:

* Configures DDR register
* Writes to PORT register

Abstraction hides hardware registers.

---

# 🔁 Execution Model (Universal)

All embedded systems follow:

1️⃣ Configure hardware registers
2️⃣ Trigger peripheral
3️⃣ Wait for flag / event
4️⃣ Read or write data

Machine code executes:
Fetch → Decode → Execute → Repeat

Digital instructions → Physical effect on pins.

---

# 🧩 Day 3 Core Theme

⏱ Time control
🔄 Signal conversion
🖥 Human interface
⚙ Hardware configuration
🧭 Clock defines system reality