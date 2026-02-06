# ⚡ Day 5 — Control, Power & Actuation

---

## ⏱️ Pulse Width Modulation (PWM)

### What It Is

Digital method to control **analog power**.

[
\text{Duty Cycle} = \frac{T_{on}}{T}
]

* Higher duty cycle → higher **average voltage**
* Load responds to **average energy**, not switching

🧠 PWM is **efficient** (no power wasted as heat).

### Applications 🚀

* LED brightness control
* Motor speed control
* Power regulation
* Audio / tone generation

---

## 🎚️ Variable Resistors

Adjustable resistors used to **control voltage or current**.

* Middle pin = output
* Acts as a **voltage divider**

### Applications 🎛️

* Volume knobs
* Speed controls
* Threshold tuning
* Sensor calibration

---

## 🌞 Sensors as Resistors

### 📸 LDR (CdS – Light Dependent Resistor)

* Low light → **high resistance**
* Bright light → **low resistance**

**Used for**:

* automatic lights
* brightness sensing
* day/night detection

---

### 🌡️ Thermistor

* Temperature-dependent resistor

**NTC (common)**:

* Low temperature → high resistance
* High temperature → low resistance

**Used for**:

* temperature sensing
* thermal protection
* battery monitoring

---

## 🔄 H-Bridge

### Purpose

Controls **motor direction** by reversing polarity.

🧠 Forward = normal polarity
🧠 Reverse = flipped polarity

---

### Implementation

* Mechanical switches (simple)
* Electronic switching:

  * MOSFETs
  * BJTs

---

### Protection & Stability ⚠️

* **Flyback diodes** → absorb reverse voltage
* **Capacitors** → smooth switching noise
* Prevents transistor damage from inductive loads

---

### Applications 🔁

* DC motor direction control
* Robotics
* Motor drivers
* Actuators

---

## 🔥 High-Power Switching with MOSFETs

### Why MOSFETs

* Voltage-controlled
* High efficiency
* Fast switching
* Low heat loss

---

### Cascading MOSFETs

* One MOSFET drives another
* Enables:

  * higher current
  * logic-level control of large loads

🧠 Used when microcontrollers can’t drive loads directly.

---

### Applications ⚡

* Motor drivers
* Power supplies
* LED arrays
* Battery management systems

---

## 🤖 Servo Motors

### What They Are

Closed-loop motors with:

* DC motor
* Gearbox
* Potentiometer (feedback)
* Control electronics

---

### Control

* Controlled using **PWM**
* Signal encodes **position**, not speed

🧠 Internally built from:

* timers
* comparators
* potentiometers

---

### Applications 🎯

* Robotics joints
* Camera gimbals
* RC vehicles
* Precise positioning systems

---

## 🧠 Big Picture

* PWM → controls **power**
* Resistors → tune behavior
* Sensors → convert environment → signals
* MOSFETs → move real energy
* H-Bridge → direction
* Servos → position with feedback