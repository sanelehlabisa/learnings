# 🚀 Day 3

Timing + Signal Interface + Configuration

---

# ⏳ Delays

### 🎯 Purpose

Control time between events:

* Blink LED
* Debounce
* Protocol timing

---

## 1️⃣ Software Delay

Loop consumes CPU cycles.

```
movlw 0xFF
movwf count
loop:
decfsz count,f
goto loop
```

✔ Simple
✔ Fast to implement
❌ Blocks CPU
❌ Not precise

Used for: small tasks, quick testing.

---

## 2️⃣ Hardware Delay (Timer-Based)

Uses timer peripheral.

Process:

1. Set prescaler
2. Load timer
3. Wait for overflow flag
4. Clear flag

✔ Accurate
✔ Non-blocking (if interrupt used)
✔ Scalable

Used for: PWM, scheduling, periodic tasks.

---

# 🧠 PIC Assembly – Extra Instructions

---

## 🔎 Logical

`andwf` → Mask bits
`iorwf` → Set bits
`xorwf` → Toggle bits

Used for:

* Bit control
* Flag operations

---

## 🔁 Compare / Skip

`decfsz` → Loop counter
`cpfseq` → Compare & skip

Used for:

* Control flow
* State logic

---

## 🔄 Rotate / Shift

`rlf` / `rrf`

Used for:

* LED shifting
* Bit-level protocols
* Data packing

---

# 🖥 LCD (Human Interface)

Purpose: Display information.

Common: 16x2 (HD44780 type)

Modes:

* 8-bit
* 4-bit (efficient)

Basic Flow:

1. Initialize
2. Send command
3. Send data
4. Respect timing

⚠ LCD needs delays between commands.

Used for:

* Status
* Measurements
* Menu systems

---

# 📊 ADC (Analog → Digital)

Purpose: Read real-world voltage.

Inside MCU:

* Sample & Hold
* Comparator
* Conversion logic

Process:

1. Select channel
2. Set reference
3. Start conversion
4. Wait
5. Read result

10-bit example:

```
Digital = (Vin / Vref) × (2^n − 1)
```

Used for:

* Sensors
* Control systems
* Feedback loops

---

# 🎚 DAC (Digital → Analog)

Purpose: Generate analog signal.

Methods:

### 1️⃣ True DAC

Direct voltage output.

### 2️⃣ PWM + RC Filter

Duty cycle → averaged voltage.

Used for:

* Motor control
* Audio
* Analog output control

---

# ⚙ PIC Configuration (Critical)

Set once. Defines hardware behavior.

### 🐶 Watchdog Timer (WDT)

* Resets MCU if stuck.
* Safety feature.

### 🕒 Oscillator Frequency

* Defines instruction speed.
* Affects delays, UART, timers.

If clock wrong → entire system timing wrong.

---

# 🔁 Execution Perspective

Every feature reduces to:

1. Configure register
2. Trigger hardware
3. Wait for flag
4. Read / write result

Digital logic controlling physical world.

---

# 🧩 Day 3 Core Theme

⏱ Time control
🔄 Signal conversion
🖥 Human interface
⚙ Hardware configuration