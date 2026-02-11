# ⚡ 1. ELECTRICITY — FUNDAMENTAL QUANTITIES

## Charge (Q)

* Unit: Coulomb (C)
* Electron charge:
  [
  e = 1.6 \times 10^{-19} C
  ]

---

## Voltage (V)

* Electrical potential difference
* Unit: Volts (V)
* Represents energy per charge:
  [
  V = \frac{W}{Q}
  ]

---

## Current (I)

* Flow of charge per second
* Unit: Amperes (A)
  [
  I = \frac{Q}{t}
  ]

---

## Resistance (R)

* Opposition to current
* Unit: Ohms (Ω)

---

## Ohm’s Law

[
V = IR
]

---

## Power (P)

[
P = VI = I^2R = \frac{V^2}{R}
]
Unit: Watts (W)

---

## Energy (E)

[
E = Pt
]
Unit: Joules (J)

---

# 🔋 2. SOURCES & SIGNAL TYPES

## DC

* Constant polarity
* Used in electronics

## AC

* Alternating polarity
* Frequency (Hz)
* RMS value:
  [
  V_{RMS} = \frac{V_{peak}}{\sqrt{2}}
  ]

---

# 🧱 3. PASSIVE COMPONENTS

---

## 🟫 Resistor

### Unit:

Ω

### Behavior:

* Limits current
* Dissipates heat

### Series:

[
R_T = R_1 + R_2 + ...
]

### Parallel:

[
\frac{1}{R_T} = \frac{1}{R_1} + ...
]

### Power rating must satisfy:

[
P_{rated} > I^2R
]

### Use When:

* Current limiting
* Voltage division
* Biasing transistors

---

## ⚡ Capacitor

### Unit:

Farads (F)

### Stores energy:

[
E = \frac{1}{2}CV^2
]

### Impedance:

[
X_C = \frac{1}{2\pi f C}
]

* Blocks DC
* Passes AC (frequency dependent)

### Time Constant:

[
\tau = RC
]

At:

* 1τ → 63%
* 5τ → ~99%

### Series:

[
\frac{1}{C_T} = ...
]

### Parallel:

[
C_T = C_1 + C_2
]

### Use When:

* Timing
* Filtering
* Decoupling
* Smoothing rectifiers

---

## 🧲 Inductor

### Unit:

Henry (H)

### Stores energy:

[
E = \frac{1}{2}LI^2
]

### Impedance:

[
X_L = 2\pi f L
]

* Opposes change in current
* Short circuit at DC steady state

### Use When:

* Filters
* Power supplies
* Motors
* Transformers

---

# 🔄 4. DIODES

---

## PN Diode

* Forward drop ≈ 0.7V (Si)
* One-direction current

Use:

* Rectifiers
* Protection
* Signal shaping

---

## Zener Diode

* Reverse breakdown regulation
* Holds constant voltage (Vz)

Use:

* Voltage reference
* Over-voltage clamp

---

## LED

* Light emitting diode
* Current controlled

Resistor:
[
R = \frac{V_s - V_{LED}}{I}
]

---

## Flyback Diode

* Protects against inductive kickback

---

# 🔬 5. TRANSISTORS

---

## BJT (Current Controlled)

Terminals:

* Base
* Collector
* Emitter

[
I_C = \beta I_B
]

Base-emitter ≈ 0.7V

Use:

* Amplification
* Switching

---

## MOSFET (Voltage Controlled)

Terminals:

* Gate
* Drain
* Source

Very high input impedance.

Use:

* Power switching
* PWM
* Motor control

---

# 📐 6. OP-AMP (Operational Amplifier)

High-gain differential amplifier.

[
V_{out} = A(V_+ - V_-)
]

---

## Non-Inverting

[
A_v = 1 + \frac{R_f}{R_{in}}
]

---

## Inverting

[
A_v = -\frac{R_f}{R_{in}}
]

---

## Comparator

* No feedback
* Outputs HIGH/LOW

---

## Hysteresis (Schmitt Trigger)

Two thresholds:

* Upper
* Lower

Prevents noise oscillation.

---

# ⏱️ 7. 555 TIMER

Internal thresholds:

* 1/3 Vcc
* 2/3 Vcc

---

## Monostable

[
T = 1.1RC
]

---

## Astable

[
f = \frac{1.44}{(R_1 + 2R_2)C}
]

Used for:

* PWM
* Oscillators
* Delays

---

# 🔁 8. PWM

[
Duty = \frac{T_{on}}{T}
]

Controls average power efficiently.

Used for:

* Motor speed
* LED brightness
* Servo control

---

# 🔌 9. POWER ELECTRONICS

---

## Rectifier

AC → DC

---

## Smoothing Capacitor

Reduces ripple.

---

## Voltage Regulator

Maintains constant output.

---

## Transformer

[
\frac{V_s}{V_p} = \frac{N_s}{N_p}
]

Transfers power magnetically.

---

# 🌈 10. OPTOELECTRONICS

---

## LDR

Light → resistance change.

---

## IR Sensor

Distance & data transmission.

---

## RGB LED

Color mixing via PWM.

---

## Opto-Coupler

Electrical isolation using light.

---

# 🤖 11. MOTION & CONTROL

---

## H-Bridge

Reverses motor polarity.

---

## Relay

Electromagnetic switch.

---

## Servo

Closed-loop position system.
Controlled by PWM.

---

# 🧠 12. ANALOG SIGNAL CONCEPTS

---

## Frequency

Hz

---

## Impedance

[
Z = R + jX
]

---

## Filter Types

* Low-pass
* High-pass
* Band-pass

---

## Differential Amplifier

Rejects common noise.

---

## Instrumentation Amplifier

Precision sensor amplification.

---

# 🛡️ 13. PROTECTION

* Fuse
* Circuit breaker
* Heat sink
* Current limiting resistor
* Isolation (opto-coupler)
* Proper grounding

---

# 🧠 MASTER INSIGHT

Resistor → controls current
Capacitor → controls voltage over time
Inductor → controls current over time
Diode → controls direction
Transistor → controls power
Op-amp → controls precision
PWM → controls energy efficiently

Everything is control of **energy and information**.

---

# 🧪 PROTEUS EXPERIMENTS (DO THESE)

1. Build RC charge curve and measure 63% at τ.
2. Build 555 astable and verify frequency formula.
3. Design a 5V regulator from 12V using Zener.
4. Build MOSFET motor driver with flyback diode.
5. Compare ripple with and without smoothing capacitor.
6. Build non-inverting op-amp with gain 10.
7. Build Schmitt trigger and measure two thresholds.
8. Create PWM dimming LED.
9. Simulate transformer step-down + rectifier.
10. Build differential amplifier and inject noise.

---

# 📚 EXAM QUESTIONS

### 🔹 Beginner

1. Define voltage, current, resistance.
2. State Ohm’s Law.
3. Why must an LED have a resistor?
4. What is RMS voltage?

---

### 🔹 Intermediate

5. Derive RC time constant.
6. Calculate frequency of 555 with given R and C.
7. Why does an inductor oppose current change?
8. Design voltage divider for 3V from 9V.

---

### 🔹 Advanced

9. Design 12V → 5V regulated supply (full stages).
10. Calculate ripple voltage for given load.
11. Design non-inverting amplifier with gain 25.
12. Explain why hysteresis prevents oscillation.
13. Compare BJT vs MOSFET switching losses.
14. Design H-bridge with protection.
15. Explain why high-voltage transmission reduces losses.