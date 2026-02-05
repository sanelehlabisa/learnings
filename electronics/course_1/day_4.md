# 🔘 Switches

---

## 🧷 Slide Switch

* Typically **3 pins**
* Middle pin = **common**
* Slider connects common to **one of two poles**

🧠 Used for:

* mode selection
* power routing

---

## 🔁 Push On / Push Off

* **Latching** behavior
* Press once → ON
* Press again → OFF

---

## ⏱️ Momentary Switch

* Contact is **normally open**
* Conducts **only while pressed**
* Returns to default state when released

🧠 Used for:

* reset buttons
* user input

---

## 🔀 Toggle Switch

* Mechanical, latching
* Multiple positions possible
* Visually indicates state

---

## 🧲 Relays

Electromechanical switches controlled by electricity.

---

### How a Relay Works

* A **coil** creates a magnetic field
* Magnetic field pulls a **mechanical switch**
* Allows **low-power control** of high-power circuits

---

### Common Pins

* **COM** (Common)
* **NO** (Normally Open)
* **NC** (Normally Closed)

🧠 Relay isolates **control side** from **load side**.

---

## 🔁 Relays vs Transistors

* Relay → mechanical, slow, isolated
* Transistor → solid-state, fast, compact

---

# 🔬 Transistors

---

## What They Are

* Name comes from **Transfer Resistor**
* Use a **small signal** to control a **larger one**
* Built from **N-type and P-type** semiconductors

---

### BJT (Bipolar Junction Transistor)

* Terminals:

  * **Base**
  * **Collector**
  * **Emitter**

* Base-emitter voltage ≈ **0.7 V** turns it ON

* **Current-controlled device**

🧠 Small base current → large collector current

---

### Common Types

* **BJT**
* **MOSFET**
* **JFET**

---

# ❄️ Heat Sinks

---

## Purpose

* Remove heat from components
* Prevent thermal damage and failure

---

## Heat Transfer

* Heat flows:

  * solid → paste → sink → air/liquid

🧠 Thermal paste improves **contact efficiency**.

---

## Cooling Types

* **Passive** (air)
* **Active** (fans)
* **Liquid cooling**

---

# ⚡ MOSFETs

---

## MOSFET Basics

**Metal–Oxide–Semiconductor Field-Effect Transistor**

* Voltage-controlled device
* Very high input impedance
* Gate draws **almost no current**

---

### Pins

* **Gate (G)** — control
* **Drain (D)** — load side
* **Source (S)** — reference
* **Body** — usually tied internally

🧠 Ideal for **power switching** and **PWM**.

---

# ⏱️ Pulse Width Modulation (PWM)

---

## Definition

Ratio of **ON time** to **total period**

[
\text{Duty Cycle} = \frac{T_{on}}{T}
]

---

### Key Insight

* Higher duty cycle → higher **average power**
* Load sees **average voltage**, not switching

🧠 Used for:

* motor speed control
* LED dimming
* power regulation

---

## Big Picture 🧠

* Switches → manual control
* Relays → electrical isolation
* Transistors → amplification & switching
* MOSFETs → efficient power control
* PWM → analog control using digital signals

---