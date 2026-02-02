# ⚡ Day 1 — Introduction to Electricity & Basics

## 🌍 What is Electricity

Electricity is a form of **energy** resulting from the **existence and movement of charged particles**, primarily **electrons**, between atoms.

---

## 🧱 Materials & Conductivity

* **Conductors** 🟢
  Materials that allow electrons to flow easily
  *Low resistance*
  Examples: **Copper, Gold**

* **Semiconductors** 🟡
  Materials with **controllable conductivity**
  Examples: **Silicon**, (impure) **Water**

* **Insulators** 🔴
  Materials that strongly resist electron flow
  *High resistance*
  Examples: **Plastic, Rubber**

---

## ⚡ Electrical Quantities

* **Voltage (V)** 🔋
  Electrical **potential energy** per charge
  Measured in **Volts (V)**

* **Current (I)** 🌊
  Rate of flow of electric charge
  Measured in **Amperes (A)**

* **Resistance (R)** 🧱
  Opposition to current flow
  Measured in **Ohms (Ω)**

---

## 🔋 Batteries & Electron Flow

* Batteries provide **voltage** and can supply **current**
* Cells can be:

  * stacked in **series** → increase **voltage**
  * stacked in **parallel** → increase **current capacity**
* **Electron flow**:
  **Negative → Positive** terminal (electron flow model)

---

## 🔁 DC vs AC

### DC — Direct Current 🔋

* Electrons flow in **one direction**
* Used in:

  * phones
  * radios
  * embedded systems

### AC — Alternating Current 🔄

* Electrons oscillate **back and forth**
* Frequency: **50–60 Hz**
* Used for:

  * household power
  * appliances (fridges, stoves)

> ⚠️ AC + DC can coexist → DC often acts as an **offset** on AC signals

---

## ⚠️ Electrical Safety

* Always assume circuits may be **live**
* **Never touch first** — test with tools
* Dangerous voltage ranges:

  * **200–600 V** ⚠️ → potentially lethal
  * **1000+ V** ☠️ → ionizes materials
  * **100 kV+** → electricity can conduct through **air**

---

## 📐 Ohm’s Law

[
I = \frac{V}{R}
]

Where:

* (I) = current (A)
* (V) = voltage (V)
* (R) = resistance (Ω)

---

## 🔥 Electrical Power

[
P = V \times I
]

* Power measured in **Watts (W)**
* Represents **energy consumed per second**

---

## 🧪 Using a Multimeter

A multimeter can measure:

* Voltage
* Current
* Resistance (and more)

**Best practices**:

* Voltage → measure **in parallel**
* Current → measure **in series**
* Start at **highest range**, then step down
  *(prevents meter damage)*

---

## 🧩 Electronic Components — Resistors

### 🟫 Resistors

* Limit current flow
* Identified by **color codes** (3–5 bands)

  * First bands → digits
  * Next → multiplier
  * Last → tolerance (gold/silver)

### 🔢 Resistance Combinations

**Series**:
[
R_t = R_1 + R_2 + \dots + R_n
]

**Parallel**:
[
\frac{1}{R_t} = \frac{1}{R_1} + \frac{1}{R_2} + \dots + \frac{1}{R_n}
]

---

## 🔌 Circuit States

* **Open Circuit** ❌
  No current flows

* **Short Circuit** ⚠️
  Very low resistance → excessive current
