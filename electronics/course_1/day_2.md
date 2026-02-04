# 🧩 Electronic Components (Continuation)

---

## 🎚️ Variable Resistors (Potentiometers)

* Adjustable resistors with **3 pins**
* **Middle pin** → output (wiper)
* Outer pins → **VCC** and **GND**
* Rotating the shaft moves the wiper, changing output voltage

[
V_{out} \in [0, V_{CC}]
]

🧠 Used for:

* volume control
* brightness control
* tuning thresholds

---

## ⚡ Capacitors

### What They Are

* Two conductive plates separated by a **dielectric**

* Store **electric charge**, not current

* Block **DC**, allow **AC** (frequency-dependent)

* Measured in **Farads (F)**

* Ideal capacitor has **infinite DC resistance**

---

### Types

* **Non-polarized** → can be connected either way
* **Polarized (electrolytic)** ⚠️ → must respect polarity

---

### Capacitor Coding

* First digits → value
* Last digit → multiplier (10^x)

---

### Capacitor Combinations

**Parallel**:
[
C_t = C_1 + C_2 + \dots + C_n
]

**Series**:
[
\frac{1}{C_t} = \frac{1}{C_1} + \frac{1}{C_2} + \dots + \frac{1}{C_n}
]

---

### ⏱️ Capacitors as Timers (Key Insight)

Capacitors **charge and discharge over time** through resistors.

Basic RC time constant:
[
\tau = R \times C
]

* Larger **R** → slower charge
* Larger **C** → slower charge
* This is the **core of timing circuits** (555 timer 👀)

---

## 🔁 Diodes

### What They Are

* Made from **PN junctions**
* **Depletion region** acts as a controllable barrier

---

### Biasing

* **Forward bias** ✅

  * Anode (+), Cathode (–)
  * Depletion region shrinks
  * Current flows

* **Reverse bias** ❌

  * Depletion region widens
  * Almost infinite resistance

---

### Voltage Drop

* Silicon diode ≈ **0.7 V**
* Schottky diode ≈ **0.3 V**

⚠️ Connecting a diode directly across a supply can destroy it → **use a resistor** to limit current

---

## 💡 LEDs (Light Emitting Diodes)

* Special diodes that emit **light** when forward biased
* Light produced when electrons recombine and release energy as photons

🧠 Key rule:

> LEDs are **current-driven**, not voltage-driven

---

### LED Protection (You nailed this already 🔥)

[
R = \frac{V_{supply} - V_{LED}}{I_{LED}}
]

* Prevents overheating
* Based on **datasheet current**

---

## 🧪 Breadboards

### Internal Structure

* **Power rails**:

  * Red → VCC
  * Blue → GND

* **Terminal strips**:

  * Holes connected **vertically**
  * Middle gap separates left/right sides

⚠️ Power rails are often **split** — check continuity

🧠 Rule of thumb:

> Orient the board so **positive rail is on top** (visual consistency)

---

## 🧠 Microchips (ICs)

* Integrated Circuits pack many components at microscopic scale
* Identified by:

  * **Dot / notch** → Pin 1
  * Pin numbering goes **counter-clockwise**

---

## ⏱️ 555 Timer (Core Component)

A highly popular **timer / pulse generator IC**

---

### 555 Pins (Important 🔥)

| Pin | Name      | Function                      |
| --- | --------- | ----------------------------- |
| 1   | GND       | Ground                        |
| 2   | Trigger   | Starts timing (below 1/3 VCC) |
| 3   | Output    | HIGH or LOW                   |
| 4   | Reset     | Forces output LOW             |
| 5   | Control   | Adjusts threshold             |
| 6   | Threshold | Stops timing (above 2/3 VCC)  |
| 7   | Discharge | Discharges capacitor          |
| 8   | VCC       | Power supply                  |

---

### How the 555 *Thinks*

* Uses **capacitor voltage** as input
* Output switches between **GND and VCC**
* Controlled by **charge / discharge cycles**

---

### 🔄 Modes

#### Astable Mode 🔁

* Free-running oscillator
* Output toggles HIGH / LOW continuously
* Used for:

  * tone generators
  * clocks
  * blinking LEDs

#### Monostable Mode ⏱️

* One-shot pulse
* Triggered externally
* Used for:

  * delays
  * timers
  * debounce circuits

---

## 🧯 Troubleshooting Circuits

Always follow this order:

1. 🔌 Is power present?
2. 📍 Are pins correctly connected?
3. 📐 Does the schematic match the build?
4. 🔍 Check orientation (diodes, ICs, caps)
5. 🔁 Replace suspect components

---