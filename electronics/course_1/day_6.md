# 🤖 Day — Feedback, Amplification & Signal Control

---

## 🎯 Servo Motors

### What a Servo Is

A **closed-loop actuator** built from:

* DC motor
* Gear train
* **Feedback potentiometer**
* Control electronics (comparators + timers)

🧠 Feedback ensures **position accuracy**, not just motion.

---

### Control Behavior

* Controlled using **PWM**
* Pulse width encodes **target position**
* Internal circuit drives motor until feedback matches command

---

### Continuous Rotation Servos

* Modified to remove position feedback
* PWM controls:

  * **speed**
  * **direction**
* Used like geared DC motors

---

### Applications 🚀

* Robotics joints
* Steering systems
* Camera pan/tilt
* Wheels (continuous rotation)

---

## ⚡ Dual Power Supply

### What It Is

Provides **positive and negative voltages** relative to ground.

Example:
$[
+V, ; 0, ; -V
]$

🧠 Allows signals to swing **above and below ground**.

---

### Key Insight

* Does **not create AC by itself**
* Enables **AC signal processing** using DC sources

---

### Applications 🔌

* Op-amp circuits
* Audio amplifiers
* Signal conditioning
* Sensor interfaces

---

## 🔬 Transistor Amplifiers

### Purpose

Use a **small input signal** to control a **larger output signal**.

---

### Core Idea

* Input at **base/gate**
* Output at **collector/drain**
* Output is a scaled version of input

🧠 Amplification ≠ power creation
Power comes from the supply.

---

### Applications 📈

* Signal boosting
* Audio stages
* Sensor interfaces
* Switching circuits

---

## ⚙️ Operational Amplifiers (Op-Amps)

### What They Are

High-gain differential amplifiers.

* Amplify the **difference** between inputs
* Extremely high input impedance
* Very high open-loop gain

---

## 🔁 Op-Amp Modes

### ➕ Non-Inverting Mode

* Input applied to **+ terminal**
* Output is **in phase** with input

$[
A_v = 1 + \frac{R_f}{R_{in}}
]$

🧠 Gain controlled by resistor ratio.

---

### Applications 🎛️

* Sensor signal amplification
* Voltage followers
* Audio preamps
* ADC input conditioning

---

## 🧠 Big Picture

* Servos → feedback control
* Dual supplies → signal symmetry
* Transistors → discrete amplification
* Op-amps → precision analog control