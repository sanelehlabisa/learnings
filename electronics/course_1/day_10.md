# 555 Timer

### Monostable Mode

* Produces a **single pulse** when triggered.
* Used for **timing events / delays**.
* Pulse width:

  [
  T = 1.1RC
  ]

---

### Astable Mode

* Produces a **continuous square wave** (oscillator).

* Used for **PWM, blinking LEDs, clocks**.

* Frequency:

  [
  f = \frac{1.44}{(R_1 + 2R_2)C}
  ]

* Duty cycle depends on (R_1) and (R_2).

**Effects:**

* ↑ (R_1) → increases charge time.
* ↓ (R_2) → decreases discharge time.
* Used to vary duty cycle in PWM.

---

# RC Circuit

### Capacitor Behavior

* At (t = 0): behaves like a **short circuit** (very low resistance).
* As it charges: effective resistance increases.
* Fully charged: behaves like **open circuit** (infinite resistance).

### Inductor Behavior

* At (t = 0): behaves like **open circuit** (high resistance).
* Over time: resistance decreases.
* Fully energized: behaves like **short circuit**.

### Resistor

* Resistance is **constant** (unless damaged or overheated).

---

### RC Charging Characteristics

* Time constant:

  [
  \tau = RC
  ]

* At (1\tau) → ~63–65% charged.

* At (5\tau) → ~99% charged.

* Charging time depends on **R and C values**.

* Larger R or C → slower charging.

---

# Capacitor vs Battery (Energy Storage)

### Capacitor

* Charges **very fast**.
* Discharges **very fast**.
* Voltage drops quickly under load.
* Used for: filtering, short bursts, smoothing.

### Battery

* Charges **slowly**.
* Discharges slowly.
* Voltage drops gradually over time.
* Used for: long-term energy supply.

---

# Comparator

* Compares two voltages.
* Outputs HIGH or LOW depending on which input is greater.
* Essentially performs **voltage subtraction + amplification**.
* Used in threshold detection.

---

# Hysteresis

* Uses **two thresholds** instead of one:

  * Upper threshold → turns ON.
  * Lower threshold → turns OFF.

* Prevents rapid switching (noise immunity).

* Common in:

  * Thermostats
  * Schmitt trigger circuits
  * Voltage monitoring systems