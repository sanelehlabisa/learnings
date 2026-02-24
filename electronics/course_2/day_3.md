# Day 3

---

# Delays

### Purpose

Create time spacing between events (blinking LED, debounce, timing control).

### Types

### 1️⃣ Software Delay

Loop-based delay using instruction cycles.

Example:

```
movlw 0xFF
movwf count
loop:
decfsz count,f
goto loop
```

Used for:

* Simple timing
* Small embedded systems

Limitation:

* CPU blocked
* Not precise for long timing

---

### 2️⃣ Hardware Delay (Timer-Based)

Uses internal timer peripheral.

Process:

1. Configure timer prescaler
2. Load start value
3. Wait for overflow flag
4. Clear flag

Used for:

* Accurate timing
* PWM
* Interrupt scheduling

Better than software delays for real systems.

---

# More Assembly Instructions (PIC Focused)

### Logical

`andwf f,d`
Bitwise AND

`iorwf f,d`
Bitwise OR

`xorwf f,d`
Bitwise XOR

Used for:

* Masking bits
* Flag checking

---

### Compare / Skip

`cpfseq f`
Compare f with W, skip if equal

`decfsz f,d`
Decrement and skip if zero

Used for:

* Loops
* Counters

---

### Rotate / Shift

`rlf f,d`
Rotate left through carry

`rrf f,d`
Rotate right through carry

Used for:

* Bit shifting
* LED patterns
* Serial bit manipulation

---

# LCD (Liquid Crystal Display)

### Purpose

Human-readable output.

### Common Type

16x2 Character LCD (HD44780 controller).

### Interface Modes

* 8-bit mode
* 4-bit mode (fewer pins)

### Basic Process

1. Initialize LCD
2. Send command
3. Send data (character)
4. Control RS, RW, EN pins

Why delay matters:
LCD requires execution time between commands.

Applications:

* Status display
* Sensor readout
* Menus

---

# ADC (Analog to Digital Converter)

### Purpose

Convert analog voltage → digital number.

Inside MCU:

* Sample & Hold
* Comparator
* Conversion logic

### Process

1. Select channel
2. Configure reference voltage
3. Start conversion
4. Wait for completion
5. Read result (ADRESH:ADRESL)

Use Cases:

* Temperature sensor
* Potentiometer
* Light sensor

Resolution example:
10-bit ADC → 0–1023 values

Digital value:

```
Digital = (Vin / Vref) × (2^n − 1)
```

---

# DAC (Digital to Analog Converter)

### Purpose

Convert digital value → analog voltage.

Not all MCUs have true DAC.

Methods:

### 1️⃣ True DAC Peripheral

Direct voltage output.

### 2️⃣ PWM + RC Filter

Fake analog using duty cycle.

Applications:

* Audio output
* Analog control signals
* Motor speed control

---

# Execution Perspective (Day 3 Context)

When using:

* Delay → CPU cycles consumed
* LCD → GPIO + timing coordination
* ADC → Hardware peripheral + register reading
* DAC → Digital output shaping analog behavior

Everything reduces to:

* Configure register
* Trigger operation
* Wait or handle flag
* Read/write result

---

# Day 3 Summary

You covered:

* Software vs hardware delays
* Bitwise and rotation instructions
* LCD control fundamentals
* ADC working principle
* DAC generation methods